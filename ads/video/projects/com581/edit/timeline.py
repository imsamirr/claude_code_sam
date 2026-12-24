"""Timeline (spanish-ads step 4): the picture keeps its shots, cuts and order; each shot is stretched uniformly so its cut lands on the
same words as in the original, with the stretch of neighbouring shots evened out inside 0.85-1.45x where the words allow it.
The body is planned once in its own frame count (shared by the three hooks); each hook is planned in front of it.
python edit/timeline.py -> build/plan.json {body: {...}, H1: {...}, H2: {...}, H3: {...}}"""
import sys, json, numpy as np
sys.path.insert(0, "edit"); from lines import HOOKS, ORDER
FPS = 30; GAP = 0.16; LEAD = 0.04; LO, HI = 0.85, 1.45
DOC = [(338, 413), (3721, 3898), (5059, 5116), (5220, 5284)]            # Dr. Brown full screen (lip-synced)
# new hooks (brief): picture = spans of COM494 H3's own b-roll, top-cropped x1.5 so the burned English caption is out of frame
HOOK_SHOTS = {
 "H2": [("seg", 0, [(5002, 5031), (5031, 5059)], "top-blend"),      # fireworks (Part 8): "Recibir el Año Nuevo en Disney es mágico,"
        ("seg", 1, [(1506, 1587)], "top"),                    # packed standby crowd: "hasta que a las once de la noche ya no aguantas estar parada."
        ("seg", 2, [(719, 785)], "full")],                    # white running shoes on park concrete: "Y los tenis para correr no están hechos para eso."
 "H3": [("third", 0, [(1740, 1776)], "top"), ("third", 1, [(1233, 1266)], "top"), ("third", 2, [(540, 584)], "top"),   # Hoka, On Cloud, Nike: rapid cuts
        ("seg", 1, [(2044, 2117)], "top")],                   # low-angle walk on the park's cobblestones (Disney walkway): "para Disney en Año Nuevo? Error caro."
}
def relax(kf, kt, fixed):
    kt = list(kt)
    for _ in range(400):
        ch = False
        for i in range(1, len(kf) - 1):
            if i in fixed: continue
            sL, sR = kf[i] - kf[i - 1], kf[i + 1] - kf[i]; dL, dR = kt[i] - kt[i - 1], kt[i + 1] - kt[i]; fL, fR = dL * FPS / sL, dR * FPS / sR
            com = (dL + dR) * FPS / (sL + sR); tgt = None
            if fL > HI and fR < fL: tgt = max(HI, com)
            elif fL < LO and fR > fL: tgt = min(LO, com)
            elif fR > HI and fL < fR: tgt = (dL + dR) * FPS / sL - max(HI, com) * sR / sL
            elif fR < LO and fL > fR: tgt = (dL + dR) * FPS / sL - min(LO, com) * sR / sL
            if tgt is not None and abs(tgt - fL) > 1e-3: kt[i] = kt[i - 1] + tgt * sL / FPS; ch = True
        if not ch: break
    return kt
def plan():
    V = json.load(open("vo/vo.json")); S = json.load(open("reference/states.json")); cuts = S["cuts"]; st = S["states"]
    # ---- body, local time 0 = the cut into the body
    t = LEAD; audio = []; tok = []; state_t = {}
    for k in [k for k in ORDER if k != "H1"]:
        audio.append([k, round(t, 3)])
        for a, b, w, s in V[k]["tok"]:
            tok.append([round(t + a, 3), round(t + b, 3), w, s]); state_t.setdefault(s, t + a)
        t += V[k]["dur"] + GAP
    end_t = t - GAP + 0.30
    kn = [(136, 0.0)] + [(st[k]["f0"], state_t[k] - LEAD) for k in range(3, 130)] + [(5698, end_t)]
    T = lambda f: float(np.interp(f, [a for a, _ in kn], [b for _, b in kn]))
    bc = [136] + [c for c in cuts if 136 < c < 5698] + [5698]; bt = [T(c) for c in bc]
    bt = relax(bc, bt, set())
    n = [round(x * FPS) for x in bt]; segs = []
    for i in range(len(bc) - 1):
        segs.append(dict(kind="doc" if (bc[i], bc[i + 1]) in DOC else "ref", f0=bc[i], f1=bc[i + 1], n0=n[i], n1=n[i + 1], factor=round((n[i + 1] - n[i]) / (bc[i + 1] - bc[i]), 3)))
    segs.append(dict(kind="card", n0=n[-1], n1=n[-1] + 150))
    P = dict(body=dict(audio=audio, tok=tok, segs=segs, n=n[-1] + 150, state_t={k: round(v, 3) for k, v in state_t.items()}))
    # ---- hooks
    for h in ("H1", "H2", "H3"):
        toks = V[h]["tok"]; NH = round((V[h]["dur"] + GAP - LEAD + 0.02) * FPS); hs = []
        if h == "H1":
            n1 = round((next(a for a, b, w, s in toks if s == 1) - LEAD) * FPS)
            hs = [dict(kind="pip_ref", f0=0, f1=81, n0=0, n1=n1), dict(kind="ref", f0=81, f1=136, n0=n1, n1=NH)]
        else:
            first_seg1 = next(a for a, b, w, s in toks if s == 1) - LEAD; marks = []
            for kind, key, spans, crop in HOOK_SHOTS[h]:
                marks.append(first_seg1 * key / 3 if kind == "third" else (0.0 if not marks else next(a for a, b, w, s in toks if s == key) - LEAD))
            marks = [round(m * FPS) for m in marks] + [NH]
            for (kind, key, spans, crop), a, b in zip(HOOK_SHOTS[h], marks[:-1], marks[1:]):
                tot = sum(y - x for x, y in spans); nn = a
                for j, (x, y) in enumerate(spans):
                    m = b if j == len(spans) - 1 else nn + round((b - a) * (y - x) / tot)
                    y2 = min(y, x + (m - nn)) if (m - nn) <= (y - x) else y            # shorter than the source span: play at 1x and trim
                    hs.append(dict(kind="ref", f0=x, f1=y2, n0=nn, n1=m, crop=crop, hook=True)); nn = m
        for s in hs: s["factor"] = round((s["n1"] - s["n0"]) / (s["f1"] - s["f0"]), 3)
        P[h] = dict(n=NH, segs=hs, tok=[[a, b, w, s] for a, b, w, s in toks], seg_t=[next(a for a, b, w, s in toks if s == i) for i in sorted({s for *_, s in toks})])
    json.dump(P, open("build/plan.json", "w")); return P
if __name__ == "__main__":
    P = plan(); fs = [s["factor"] for s in P["body"]["segs"] if "factor" in s]
    print("body", P["body"]["n"], "frames", round(P["body"]["n"] / FPS, 2), "s; shots", len(fs), "factor median", np.median(fs), "min", min(fs), "max", max(fs), "outside:", sum(1 for f in fs if f < LO - .01 or f > HI + .01))
    for s in P["body"]["segs"]:
        if s["kind"] == "doc" or s.get("factor", 1) > HI + .01 or s.get("factor", 1) < LO - .01: print(" ", s)
    for h in ("H1", "H2", "H3"):
        print(h, P[h]["n"], "frames", "total", round((P[h]["n"] + P["body"]["n"]) / FPS, 2), "s"); [print("  ", s) for s in P[h]["segs"]]
