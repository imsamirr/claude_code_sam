"""Spanish SRT per hook = the captions as drawn (hook line from the take's words, body from render.body_caps)."""
import sys, json; sys.path.insert(0, "edit")
import render as R; from lines import HOOKS, SEG
NAME = "COM581_COM494 H3 Spanish_Ortho_Disney_Ever green_AI+ExistingFootage_Iteration_Disney_Claude_Mica"
def ts(t): h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60; return f"{h:02d}:{m:02d}:{int(s):02d},{int(round((s - int(s)) * 1000)):03d}"
caps = R.body_caps()
for h in ("H1", "H2", "H3"):
    hp = R.P[h]; rows = []; segs = [SEG[0], SEG[1]] if h == "H1" else HOOKS[h]; st = hp["seg_t"] + [hp["n"] / 30]
    for i, tx in enumerate(segs): rows.append((max(0, st[i] - 0.04), st[i + 1] - 0.04, tx))
    off = hp["n"] / 30
    for c in caps: rows.append((off + c["n0"] / 30, off + c["n1"] / 30, c["text"]))
    open(f"out/{NAME}_{h}.srt", "w", encoding="utf-8").write("".join(f"{i + 1}\n{ts(a)} --> {ts(b)}\n{t}\n\n" for i, (a, b, t) in enumerate(rows)))
    print(h, len(rows), "rows")
