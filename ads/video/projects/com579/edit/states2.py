"""Exact English caption states: merge OCR flicker, find the exact first/last frame, measure each label's mask.
python edit/states2.py -> reference/states.json + build/pillmasks.npz (one bool mask 1280x720 per state) + build/sheets/states_*.jpg"""
import json, cv2, numpy as np, difflib
raw = json.load(open("reference/states_raw.json")); N = raw["n"]; S = [s for s in raw["states"]]
Y0, Y1 = 250, 1060
cap = cv2.VideoCapture("reference/COM472_H1_atria.mp4"); MN = np.zeros((N, Y1 - Y0, 720), np.uint8); i = 0
while True:
    ok, f = cap.read()
    if not ok: break
    MN[i] = f.min(axis=2)[Y0:Y1]; i += 1
# manual patches: second lines the OCR label test missed
for s in S:
    if s["text"] == ["not 250 pounds"]: s["text"] = ["not 250 pounds", "women"]; s["box"] = [[150, 914, 554, 962], [264, 973, 456, 1011]]; s["key"] = "not250pounds|women"
    if s["text"] == ["are not made for"]: s["text"] = ["are not made for", "women"]; s["box"] = [[135, 912, 570, 960], [265, 973, 456, 1011]]; s["key"] = "arenotmadefor|women"
# merge flicker
M = []
for s in S:
    if M and s["text"] and M[-1]["text"] and difflib.SequenceMatcher(a=M[-1]["key"], b=s["key"]).ratio() > 0.85:
        M[-1]["last"] = s["last"]
        if len(s["key"]) > len(M[-1]["key"]): M[-1].update(text=s["text"], box=s["box"], key=s["key"])
    else: M.append(dict(s))
M = [m for m in M if m["text"]]
def band(m, pad=14):
    xs = [b[0] for b in m["box"]] + [b[2] for b in m["box"]]; ys = [b[1] for b in m["box"]] + [b[3] for b in m["box"]]
    return max(0, min(xs) - 40), max(Y0, min(ys) - 30), min(720, max(xs) + 40), min(Y1, max(ys) + 30)
def sig(fr, bd):
    x0, y0, x1, y1 = bd; r = MN[fr, y0 - Y0:y1 - Y0, x0:x1]; return (r < 110)
# exact boundaries: a frame belongs to a state when its dark-text pattern in the state's band matches the state's sampled frame
def match(fr, m):
    bd = band(m); a = sig(m["mid"], bd); b = sig(fr, bd); w = MN[fr, bd[1] - Y0:bd[3] - Y0, bd[0]:bd[2]]
    inter = (a & b).sum(); return inter / max(1, a.sum()), ((w > 225) | (w < 110)).mean()
for m in M: m["mid"] = (m["first"] + m["last"]) // 2 // 3 * 3 if m["last"] > m["first"] else m["first"]
for k, m in enumerate(M):
    lo = M[k - 1]["last"] + 1 if k else 0; hi = M[k + 1]["first"] - 1 if k + 1 < len(M) else N - 1
    f = m["first"]
    while f - 1 >= lo and match(f - 1, m)[0] > 0.8: f -= 1
    l = m["last"]
    while l + 1 <= hi and match(l + 1, m)[0] > 0.8: l += 1
    m["first"], m["last"] = f, l
# frames between two sampled states: the earlier state keeps them while it still matches, the rest go to the later one if it matches
for k in range(len(M) - 1):
    a, b = M[k], M[k + 1]
    while b["first"] - 1 > a["last"] and match(b["first"] - 1, b)[0] > 0.8: b["first"] -= 1
masks = {}
for k, m in enumerate(M):
    fr = np.arange(m["first"], m["last"] + 1); st = MN[fr]
    x0, y0, x1, y1 = band(m); W = (st > 232).mean(axis=0) >= 0.9; T = ((st < 120).mean(axis=0) >= 0.9)
    model = np.zeros((Y1 - Y0, 720), np.uint8)
    for b in m["box"]:
        yc = (b[1] + b[3]) / 2; cv2.rectangle(model, (b[0] - 26, int(yc - 44) - Y0), (b[2] + 26, int(yc + 44) - Y0), 1, -1)
    cand = (W & (model > 0)).astype(np.uint8)
    cand = cv2.morphologyEx(cand, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    n, lab, stt, _ = cv2.connectedComponentsWithStats(cand, 8); keep = np.zeros_like(cand)
    for c in range(1, n):
        if stt[c][4] > 800: keep |= (lab == c).astype(np.uint8)
    # fill holes
    ff = keep.copy(); h, w = ff.shape; pad = cv2.copyMakeBorder(ff, 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=0); msk = np.zeros((h + 4, w + 4), np.uint8); cv2.floodFill(pad, msk, (0, 0), 1)
    keep = keep | (1 - pad[1:-1, 1:-1])
    full = np.zeros((1280, 720), bool); full[Y0:Y1] = keep > 0; masks[str(k)] = full
    ys, xs = np.where(full); m["pill"] = [int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1] if len(xs) else []
    m["id"] = k; m["t0"] = round(m["first"] / 30, 3); m["t1"] = round((m["last"] + 1) / 30, 3); m["lines"] = len(m["text"])
np.savez_compressed("build/pillmasks.npz", **masks)
json.dump({"n": N, "states": M}, open("reference/states.json", "w"), indent=0)
prev = 0
for m in M:
    gap = m["first"] - prev
    print(m["id"], m["first"], m["last"], f"gap{gap}" if gap else "", m["text"], m["pill"])
    prev = m["last"] + 1
