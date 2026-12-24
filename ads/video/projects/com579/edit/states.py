"""English caption states of COM472 H1 from the OCR (every 3rd frame) -> reference/states.json
A caption line = OCR box with dark text on a white label, centred near x=360. Footage text is everything else (printed)."""
import json, cv2, numpy as np, re
ocr = {}
for p in range(3): ocr.update({int(k): v for k, v in json.load(open(f"build/ocr_{p}.json")).items()})
cap = cv2.VideoCapture("reference/COM472_H1_atria.mp4"); frames = {}
i = 0
while True:
    ok, f = cap.read()
    if not ok: break
    if i in ocr: frames[i] = f.min(axis=2)
    i += 1
N = i
def is_label(mn, b):
    x0, y0, x1, y1 = b; h = y1 - y0
    if h < 22 or x1 - x0 < 30: return False
    roi = mn[max(0, y0 - 4):y1 + 4, max(0, x0 - 6):x1 + 6]
    return (roi > 225).mean() > 0.55 and (roi < 100).mean() > 0.05
seq = []; other = {}
for i in sorted(ocr):
    lines = []
    for b, t, s in ocr[i]:
        cx = (b[0] + b[2]) / 2
        if abs(cx - 360) < 70 and is_label(frames[i], b) and s > 0.5: lines.append((b, t))
        else: other.setdefault(t, []).append(i)
    lines.sort(key=lambda l: l[0][1])
    seq.append((i, lines))
norm = lambda t: re.sub(r"[^a-z0-9%$*]", "", t.lower())
states = []
for i, lines in seq:
    key = "|".join(norm(t) for _, t in lines)
    if states and states[-1]["key"] == key: states[-1]["last"] = i; states[-1]["boxes"].append([b for b, _ in lines])
    else: states.append({"key": key, "first": i, "last": i, "text": [t for _, t in lines], "boxes": [[b for b, _ in lines]]})
for s in states:
    bs = np.array(s["boxes"]) if s["text"] else None
    s["box"] = np.median(bs, axis=0).astype(int).tolist() if bs is not None else []
    del s["boxes"]
json.dump({"n": N, "states": states}, open("reference/states_raw.json", "w"), indent=0)
for s in states: print(s["first"], s["last"], round(s["first"] / 30, 2), s["text"], s["box"])
print("--- footage / other text:")
for t, fr in sorted(other.items(), key=lambda kv: kv[1][0]):
    if len(fr) >= 3: print(round(fr[0] / 30, 1), round(fr[-1] / 30, 1), len(fr), t)
