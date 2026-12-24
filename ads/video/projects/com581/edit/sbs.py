"""Reference-match gate (usage_budget.md): COM494 H3 (top row) beside COM581 H1 (bottom row), beat-matched: one column per 2 s of the
original, our frame taken where the same source frame plays in the Spanish cut. -> qa/sbs_<n>_<section>.jpg"""
import sys, json, cv2, numpy as np
sys.path.insert(0, "edit"); import render as R
NAME = "out/COM581_COM494 H3 Spanish_Ortho_Disney_Ever green_AI+ExistingFootage_Iteration_Disney_Claude_Mica_H1.mp4"
P = R.P; hn = P["H1"]["n"]; segs = [dict(s) for s in P["H1"]["segs"]] + [dict(s, n0=s["n0"] + hn, n1=s["n1"] + hn) for s in P["body"]["segs"]]
def out_of(f):
    if f >= 5698: return segs[-1]["n0"] + (f - 5698)
    s = next(s for s in segs if "f0" in s and s["f0"] <= f < s["f1"]); return min(s["n1"] - 1, s["n0"] + int(round((f - s["f0"]) * (s["n1"] - s["n0"]) / (s["f1"] - s["f0"]))))
a = cv2.VideoCapture("reference/COM494_H3_final.mp4"); b = cv2.VideoCapture(NAME)
def grab(c, i): c.set(cv2.CAP_PROP_POS_FRAMES, i); ok, f = c.read(); return cv2.resize(f, (162, 288))
SEC = [("hook_setup_nike", 0, 38), ("oncloud_hoka", 38, 85), ("brooks_skechers", 85, 124), ("reveal_features_result", 124, 169), ("offer_end", 169, 195)]
for i, (nm, t0, t1) in enumerate(SEC):
    fs = [int(t * 30) + 15 for t in range(t0, t1, 2)]; top = np.hstack([grab(a, f) for f in fs]); bot = np.hstack([grab(b, out_of(f)) for f in fs])
    cv2.imwrite(f"qa/sbs_{i + 1}_{nm}.jpg", np.vstack([top, bot]), [cv2.IMWRITE_JPEG_QUALITY, 85]); print(nm, len(fs), "columns")
