"""v2 plan (spanish-ads skill, steps 2, 4, 6): the picture keeps its timing; each Spanish sentence sits in its original span;
only sentences that still do not fit at a natural pace get their picture slowed. Spanish words are dealt onto the original caption elements.
    python edit/plan2.py H1 [H2 H3] -> build/plan2_<hook>.json, edit/rows.md (from H1)"""
import json, os, re, sys, unicodedata
sys.path.insert(0, os.path.dirname(__file__)); from rows import ROWS, HOOKS, TAKES
from make_vo_es_num import NUM
FPS = 30; SRC_END = 227.600; END_SRC = (227.600, 233.633)     # last caption leaves at frame 6827; the end card runs to the end of the file
MAX_WPM = 185.0; MAX_TEMPO = 1.10; LEAD, TAIL = 0.05, 0.10
norm = lambda x: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", x.lower()).encode("ascii", "ignore").decode())
EN0 = {r[0]: r[1] for r in ROWS}; ORDER = [r[0] for r in ROWS]; EN0["H1"] = 0.0
def en_end(k):
    i = ORDER.index(k); return ROWS[i + 1][1] if i + 1 < len(ROWS) else SRC_END
TAKE_OF = {k: t for t, ks in TAKES.items() for k in ks}
DISP = {"40 %": "40 %"}
def display_tokens(words):
    out = []; i = 0
    while i < len(words):
        hit = None
        for key, val in NUM.items():
            vt = val.split(); seg = words[i:i + len(vt)]
            if len(seg) == len(vt) and [norm(w["w"]) for w in seg] == [norm(v) for v in vt]:
                tail = re.search(r"[.,?!:;]+$", seg[-1]["w"]); parts = key.split()
                if len(parts) == 1: out.append({"w": key + (tail.group(0) if tail else ""), "s": seg[0]["s"], "e": seg[-1]["e"]})
                else:
                    out.append({"w": parts[0], "s": seg[0]["s"], "e": seg[-2]["e"]}); out.append({"w": parts[1] + (tail.group(0) if tail else ""), "s": seg[-1]["s"], "e": seg[-1]["e"]})
                hit = len(vt); break
        if hit: i += hit
        else: out.append(dict(words[i])); i += 1
    return out
def deal(tokens, els, s0, k, o0):
    """monotone split of the Spanish tokens over the caption elements: each token goes to the element on screen when it is spoken, kept within what the element's lines can hold"""
    n, m = len(tokens), len(els)
    if m == 0: return []
    if n < m:    # fewer words than elements: later elements repeat the last text (keeps every English label covered)
        g = [[i] for i in range(n)] + [[n - 1]] * (m - n); return g
    mid = [s0 + ((t["s"] + t["e"]) / 2 - o0) / k for t in tokens]           # token time in source seconds
    win = [(e["F0"] / FPS, e["F1"] / FPS) for e in els]; cap = [23 * len(e["lines"]) for e in els]
    pre = [0]
    for t in tokens: pre.append(pre[-1] + len(t["w"]) + 1)
    tot = sum(b - a for a, b in win); share = [pre[-1] * (b - a) / tot for a, b in win]      # characters each element would hold if text followed screen time
    def cost(j, a, b):   # tokens a..b-1 on element j
        c = sum(max(0, win[j][0] - mid[i], mid[i] - win[j][1]) for i in range(a, b))
        ch = pre[b] - pre[a] - 1; over = max(0, ch - cap[j]); c += 0.30 * over * over + 0.004 * (ch - share[j]) ** 2
        if b - a < len(els[j]["lines"]): c += 0.5
        c += 0.45 * sum(1 for i in range(a, b - 1) if tokens[i]["w"][-1] in ".?!")
        return c
    INF = 1e9; D = [[INF] * (n + 1) for _ in range(m + 1)]; B = [[0] * (n + 1) for _ in range(m + 1)]; D[0][0] = 0
    for j in range(1, m + 1):
        for b in range(j, n - (m - j) + 1):
            for a in range(j - 1, b):
                if D[j - 1][a] < INF:
                    c = D[j - 1][a] + cost(j - 1, a, b)
                    if c < D[j][b]: D[j][b] = c; B[j][b] = a
    g = []; b = n
    for j in range(m, 0, -1): a = B[j][b]; g.append(list(range(a, b))); b = a
    return g[::-1]
def assign_elements(E):
    """each caption element belongs to the English sentence (row) whose words it shows; captions lead the voice a little, so time alone misfiles the ones at a boundary"""
    import difflib
    W = json.load(open("build/ref/H1_words.json")); keys = ["H1"] + ORDER[1:]
    txt = {k: norm("".join(w["w"] for w in W if (0 if k == "H1" else EN0[k]) - 0.05 <= w["s"] < (EN0["B01"] if k == "H1" else en_end(k)) - 0.05)) for k in keys}
    def sc(e, k):
        n = norm(e["text"]); m = difflib.SequenceMatcher(None, n, txt[k], autojunk=False).find_longest_match(0, len(n), 0, len(txt[k])); return m.size / max(1, len(n))
    cur = 0; out = {k: [] for k in keys}
    for e in E:
        mid = (e["F0"] + e["F1"]) / 2 / FPS
        while cur + 1 < len(keys):
            nk = keys[cur + 1]; b = EN0[nk]            # boundary to the next row
            if mid < b - 1.2: break
            if mid > b + 1.2 or sc(e, nk) > sc(e, keys[cur]) + 0.05 or (abs(sc(e, nk) - sc(e, keys[cur])) <= 0.05 and mid >= b): cur += 1
            else: break
        out[keys[cur]].append(e)
    return out
def plan(hook):
    T = json.load(open("build/vo_t.json")); E = json.load(open("build/elements.json")); BY = assign_elements(E); RAW = 1.06   # vo_t times are after the v1 take tempo
    keys = [hook] + ORDER[1:]; rows = []; O = 0.0
    for k in keys:
        take = TAKE_OF[k]; ws = T[take]["rows"][k]; a0, a1 = ws[0]["s"] - 0.03, ws[-1]["e"] + 0.08; a0 = max(0, a0); d = a1 - a0
        if k in ("H2", "H3"): s0, s1 = None, None; L = d + LEAD + TAIL + 0.15          # new hook opening: its own length
        else:
            kk = "H1" if k == "H1" else k; i = (["H1"] + ORDER[1:]).index(kk); nxt = (["H1"] + ORDER[1:])[i + 1] if i + 1 < len(ORDER) else None
            s0 = BY[kk][0]["F0"] / FPS if i else 0.0; s1 = BY[nxt][0]["F0"] / FPS if nxt else SRC_END; L = s1 - s0
        d = d * RAW; wpm = len(ws) / d * 60; tempo = 1.0        # d = the row as recorded (pauses tightened, no tempo change)
        if d + LEAD + TAIL > L: tempo = max(1.0, min(1.12, MAX_WPM / wpm, (d + LEAD + TAIL) / L))
        d2 = d / tempo; kf = max(1.0, (d2 + LEAD + TAIL) / L)
        words = [{"w": w["w"], "s": round(O + LEAD + (w["s"] - a0) * RAW / tempo, 3), "e": round(O + LEAD + (w["e"] - a0) * RAW / tempo, 3)} for w in ws]
        r = {"row": k, "take": take, "a0": round(a0, 3), "a1": round(a1, 3), "tempo": round(tempo, 4), "wpm": round(len(ws) / d2 * 60), "src0": s0, "src1": s1, "k": round(kf, 4),
             "o0": round(O, 4), "o1": round(O + L * kf, 4), "words": words, "es": HOOKS[k] if k in HOOKS else next(x[2] for x in ROWS if x[0] == k)}
        if s0 is not None:
            els = BY["H1" if k == "H1" else k]; toks = display_tokens(words)
            grp = []                                   # a caption that stays up across a cut is ONE text element (same words, same box)
            for e in els:
                if grp and grp[-1][-1]["text"] == e["text"] and e["F0"] - grp[-1][-1]["F1"] <= 3 and abs(e["lines"][0]["box"][1] - grp[-1][-1]["lines"][0]["box"][1]) < 12: grp[-1].append(e)
                else: grp.append([e])
            virt = [{"F0": g[0]["F0"], "F1": g[-1]["F1"], "lines": g[0]["lines"]} for g in grp]; gi = deal(toks, virt, s0, kf, O)
            r["els"] = [{"id": e["id"], "en": e["text"], "es": re.sub(r"[.,;:]+$", "", " ".join(toks[i]["w"] for i in idx)), "nlines": len(e["lines"])} for g, idx in zip(grp, gi) for e in g]
        rows.append(r); O = r["o1"]
    return {"hook": hook, "rows": rows, "end_card": round(O, 4), "dur": round(O + END_SRC[1] - END_SRC[0], 4)}
if __name__ == "__main__":
    for h in sys.argv[1:] or ["H1"]:
        P = plan(h); json.dump(P, open(f"build/plan2_{h}.json", "w"), ensure_ascii=False, indent=1)
        st = [(r["row"], r["k"]) for r in P["rows"] if r["k"] > 1.001]; add = sum((r["o1"] - r["o0"]) * (1 - 1 / r["k"]) for r in P["rows"] if r["src0"] is not None)
        print(h, "duration", round(P["dur"], 2), "| stretched rows", len(st), "| added", round(add, 2), "s | max factor", max(r["k"] for r in P["rows"]))
        if h == "H1":
            for r in P["rows"]: print(f'{r["row"]:4s} span {r["src1"]-r["src0"]:5.2f}s k {r["k"]:.2f} tempo {r["tempo"]:.2f} {r["wpm"]}wpm |', " | ".join(f'{e["en"]} => {e["es"]}' for e in r["els"])[:230])
