"""Caption track of the original for crisp redraw: OCR events (every 3rd frame), texts corrected by eye against the frames,
boundaries refined per frame by matching each event's box crop. -> edit/cap_track.json {frame: [[text, cx, top], ...]} (720 coords)"""
import json, re, subprocess, numpy as np, cv2
O = json.load(open("reference/ocr_full.json")); W, H = 720, 1280   # COM552 OCR of the same source (band from y=400)
FIX = {'"work approved"': '\u201cwork approved\u201d', "CrOcs Classic": "Cr0cs Classic", "Sketch3rs": "Sketch3rs", "BroOks": "Bro0ks", "HOkas": "H0kas", "Hokas": "H0kas", "Hkas": "H0kas"}
REPL = {"Plus we give you 45": "Plus we give you 30", "panic at 30": "won't take them worn"}   # COM553 copy (StefanBrain)
def lines(k):
    L = [b for b in O.get(str(k), []) if b[5] > 0.55 and abs((b[0] + b[2]) / 2 - 360) < 110 and len(b[4]) > 1 and b[1] > 400 and not b[4].upper().startswith("ORD") and not b[4].lower().startswith("appo")]
    return sorted(L, key=lambda b: b[1])
ev = []
for k in sorted(map(int, O)):
    if k >= 2928: break
    L = lines(k); key = " | ".join(b[4] for b in L)
    if ev and ev[-1]["key"] == key: ev[-1]["f1"] = k; ev[-1]["bx"].append([b[:4] for b in L])
    else: ev.append({"key": key, "f0": k, "f1": k, "bx": [[b[:4] for b in L]]})
ev = [e for e in ev if e["key"]]
# the slip-resistant caption: OCR read only its second line
for e in ev:
    if e["key"] == "tread": e["key"] = "And the slip-resistant | tread"; e["bx"] = [[[94, 450, 626, 486]] + b for b in e["bx"]]
src = subprocess.Popen(["ffmpeg", "-v", "error", "-i", "src/original.mp4", "-frames:v", "2928", "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE)
frames = np.frombuffer(src.stdout.read(), np.uint8).reshape(-1, H, W)
for e in ev:
    B = np.median(np.array([sum(b, []) for b in e["bx"] if len(b) == len(e["bx"][0])]), 0).reshape(-1, 4)
    e["lines"] = []
    for (x0, y0, x1, y1), t in zip(B, e["key"].split(" | ")):
        t = FIX.get(t, t); t = REPL.get(t, t); e["lines"].append([t, float((x0 + x1) / 2), float(y0 - 16)])
    X0, Y0, X1, Y1 = int(B[:, 0].min()), int(B[:, 1].min()), int(B[:, 2].max()), int(B[:, 3].max())
    e["roi"] = [X0, Y0, X1, Y1]; e["tpl"] = frames[(e["f0"] + e["f1"]) // 2, Y0:Y1, X0:X1].astype(np.float32)
out = {}
for f in range(2926):
    best = None
    for i, e in enumerate(ev):
        if e["f0"] - 3 <= f <= e["f1"] + 3:
            X0, Y0, X1, Y1 = e["roi"]; d = float(np.abs(frames[f, Y0:Y1, X0:X1] - e["tpl"]).mean())
            if d < 18 and (best is None or d < best[0]): best = (d, i)
    if best: out[f] = ev[best[1]]["lines"]
# short dropouts (moving b-roll inside the union box at a cut): hold the previous caption up to 12 frames
for f in range(1, 2926):
    if f not in out and f - 1 in out:
        nxt = next((g for g in range(f, min(2926, f + 13)) if g in out), None)
        if nxt is not None: out[f] = out[f - 1]
json.dump(out, open("edit/cap_track.json", "w"))
prev = None
for f in range(2926):
    k = " / ".join(l[0] for l in out.get(f, [])) 
    if k != prev: print(f, k)
    prev = k
