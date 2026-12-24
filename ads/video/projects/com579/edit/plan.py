"""Timing plan (spanish-ads step 4). Voice takes -> build/vo/<key>.wav (trimmed, tempo 1.10), then per version a list of pieces
(source frames -> output seconds), voice placements and Spanish captions on the original's caption states.
python edit/plan.py -> build/plan_H1.json, plan_H2.json, plan_H3.json, edit/rows.md"""
import json, os, subprocess, sys, re
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(__file__)); from lines import TXT, SPAN, ROWS, say
FPS = 30; TEMPO = 1.10; SR = 48000
picked = json.load(open("gen/vo/picked.json")); chk = json.load(open("gen/vo/check.json"))
ST = json.load(open("reference/states.json"))["states"]
os.makedirs("build/vo", exist_ok=True)
def vo(k):
    out = f"build/vo/{k}.wav"
    if not os.path.exists(out):
        c = chk[picked[k]]; a = max(0, c["t0"] - 0.02); b = c["t1"] + 0.05
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", picked[k], "-af", f"atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={TEMPO},afade=t=in:d=0.01", "-ar", str(SR), "-ac", "1", out], check=True)
    return sf.info(out).duration
D = {k: vo(k) for k in TXT}
# ---- sentence -> states (body)
body = [r for r in ROWS if r[0][0] == "P"]
def sent_of(s):
    mid = (s["t0"] + s["t1"]) / 2; best = None
    for i, (k, a, b, _) in enumerate(body):
        nxt = body[i + 1][1] if i + 1 < len(body) else 999
        if a - 0.25 <= mid < nxt - 0.25: best = i
    return best
groups = {}
for s in ST:
    if s["id"] in (0, 1, 2, 3): continue
    groups.setdefault(sent_of(s), []).append(s)
FUNC = set("de la el los las y que en con por para a su tu mis un una unos no se me le lo más muy al del sus tus ni ya cada como".split())
def weight(w):
    t = w
    from lines import REP
    for a, b in REP: t = t.replace(a, b)
    return len(re.sub(r"[^a-záéíóúñü]", "", t.lower())) + 1
def chunks(text, spans):
    """split the sentence's words over the states by spoken position (letters as the clock); a chunk never ends on a function word"""
    words = text.split(); w = np.array([weight(x) for x in words], float); c = (np.cumsum(w) - w / 2) / w.sum()
    T0, T1 = spans[0][0], spans[-1][1]; out = [[] for _ in spans]
    for x, f in zip(words, c):
        t = T0 + f * (T1 - T0); j = max([i for i, (a, b) in enumerate(spans) if a <= t] or [0]); out[j].append(x)
    for i in range(len(out) - 1):
        while out[i] and re.sub(r"[^a-záéíóúñü]", "", out[i][-1].lower()) in FUNC: out[i + 1].insert(0, out[i].pop())
    return [" ".join(o) for o in out]
OVERRIDE = json.load(open("edit/chunks_auto.json")) if os.path.exists("edit/chunks_auto.json") else {}   # edit/render.py --alloc (least English left uncovered)
OVERRIDE.update(json.load(open("edit/chunks_override.json")) if os.path.exists("edit/chunks_override.json") else {})
CAP = {}   # state id -> Spanish text
for i, (k, a, b, text) in enumerate(body):
    sts = groups.get(i, [])
    if not sts: continue
    # the split follows the English captions' own lengths (letters), so each Spanish label is at least as long as the English one it covers
    acc = np.cumsum([0] + [len("".join(s["text"])) + 2 for s in sts]).astype(float)
    ch = OVERRIDE.get(k) or chunks(text.replace("Skechers", "Sk*chers"), list(zip(acc[:-1], acc[1:])))
    assert len(ch) == len(sts), (k, ch, len(sts))
    for s, c in zip(sts, ch): CAP[s["id"]] = c
# empty chunks continue the previous caption
last = ""
for s in ST:
    if s["id"] in CAP:
        if not CAP[s["id"]]: CAP[s["id"]] = last
        last = CAP[s["id"]]
# ---- body pieces
def body_plan():
    pieces, voice, caps = [], [], []; t = 0.0
    firsts = [groups[i][0]["first"] for i in range(len(body) - 1)]   # P7d has no states (end card)
    firsts[0] = 162
    for i in range(len(body) - 1):
        k = body[i][0]; a = firsts[i]; b = firsts[i + 1] if i + 1 < len(firsts) else 3538
        L = (b - a) / FPS; N = max(L, D[k] + 0.10)
        if k == "P7c":   # the original's "60% OFF" overlay sits on the rest of this shot: play the clean second (3506-3537) back and forth under the Spanish offer graphic
            N = D[k] + 0.25; pieces.append(dict(kind="pingpong", a=3506, b=3538, t0=t, t1=t + N, key=k))
        else: pieces.append(dict(kind="lin", a=a, b=b, t0=t, t1=t + N, key=k, f=round(N / L, 3)))
        voice.append((k, t + 0.02))
        for s in groups[i]:
            if k == "P7c": continue
            caps.append(dict(t0=t + (s["first"] - a) / FPS * N / L, t1=t + (s["last"] + 1 - a) / FPS * N / L, state=s["id"], text=CAP[s["id"]]))
        if k == "P7c":
            w = chk[picked[k]]["words"]; c0 = chk[picked[k]]["t0"] - 0.02; tw = lambda j: t + 0.02 + (w[j][0] - c0) / TEMPO
            # hasta(3) ... por(8) ... y(13): word indexes in the take's transcript
            idx = {x[2].lower().strip(",."): j for j, x in enumerate(w)}
            t_h, t_p, t_y = tw(idx.get("hasta", 3)), tw(idx.get("por", 8)), tw(max(j for j, x in enumerate(w) if x[2].lower().strip(",.") == "y"))
            for (x0, x1, txt) in ((t, t_h, "Ahora mismo tienen"), (t_h, t_p, "hasta 40% de descuento,"), (t_p, t_y, "por menos de $60"), (t_y, t + N, "y con envío gratis.")):
                caps.append(dict(t0=x0, t1=x1, state=91, cover=[91, 92], text=txt, pp=True))
            pieces[-1]["offer_at"] = t_h; pieces[-1]["ship_at"] = t_y
        t += N
    cardN = 0.15 + D["P7d"] + 3.4
    pieces.append(dict(kind="card", t0=t, t1=t + cardN)); voice.append(("P7d", t + 0.15)); t += cardN
    return pieces, voice, caps, t
def wt(k, word, occ=0):
    """output-time offset (s, from the take's start) at which a word of the take starts"""
    w = chk[picked[k]]["words"]; c0 = chk[picked[k]]["t0"] - 0.02
    js = [j for j, x in enumerate(w) if re.sub(r"[^a-záéíóúñü0-9]", "", x[2].lower()) == word]
    return (w[js[occ]][0] - c0) / TEMPO
TITLE = {"H1": ["SI ERES TALLA GRANDE,", "ESTO ES PARA TI"], "H2": ["¿PESAS MÁS DE 200 LB?", "NO AGUANTAN TU PESO"], "H3": ["¿NO AGUANTAS LOS PIES?", "SON TUS TENIS"]}
def hook(v):
    P, V, C = [], [], []
    if v == "H1":
        n1 = 0.03 + D["H1a"] + 0.10; n2 = D["H1b"] + 0.12
        P = [dict(a=0, b=65, n=n1, lip=True), dict(a=65, b=162, n=n2, lip=True)]
        V = [("H1a", 0.03), ("H1b", n1)]
        t1 = n1 + wt("H1b", "en"); t2 = n1 + wt("H1b", "no")
        f2 = n2 / (97 / FPS)
        C = [dict(t0=n1, t1=n1 + 39 / FPS * f2, state=1, text="Probamos tenis reales"), dict(t0=n1 + 39 / FPS * f2, t1=n1 + 70 / FPS * f2, state=2, text="en cuerpos reales,"), dict(t0=n1 + 70 / FPS * f2, t1=n1 + n2, state=3, text="no en corredoras.")]
        title = (0, n1)
    if v == "H2":   # Hoka walking indoors (2 shots) -> the Hoka Bondi unboxing -> sore feet -> presenter over the caliper shot
        a1 = 0.03 + wt("H2a", "esos"); a2 = 0.03 + wt("H2a", "no"); a3 = 0.03 + D["H2a"] + 0.10; a4 = a3 + D["H2b"] + 0.35
        P = [dict(a=393, b=463, n=a1), dict(a=162, b=207, n=a2 - a1), dict(a=1232, b=1232 + int((a3 - a2) * FPS + 0.5), n=a3 - a2), dict(a=65, b=104, n=a4 - a3, lip=True)]
        V = [("H2a", 0.03), ("H2b", a3 + 0.03)]
        C = [dict(t0=0, t1=a1, state=12, cover=[11, 12], text="Si pesas más de 200 libras,"), dict(t0=a1, t1=a2, state=5, cover=[4, 5], text="esos tenis de más de $150"), dict(t0=a2, t1=a3, state=31, text="no aguantan tu peso."), dict(t0=a3, t1=a4, state=1, text="Y lo comprobamos.")]
        title = (0, a3)
    if v == "H3":   # sore feet (one shot, original speed) -> presenter over the caliper shot and the next shot of her take
        a1 = 0.03 + wt("H3a", "y"); a2 = 0.03 + D["H3a"] + 0.10; a3 = a2 + max(D["H3b"] + 0.15, 70 / FPS)
        P = [dict(a=1232, b=1232 + int(a2 * FPS + 0.5), n=a2), dict(a=65, b=135, n=a3 - a2, lip=True)]
        V = [("H3a", 0.03), ("H3b", a2)]
        fC = (a3 - a2) / (70 / FPS)
        C = [dict(t0=0, t1=a1, state=31, text="¿Eres mujer de talla grande"), dict(t0=a1, t1=a2, state=32, cover=[31, 32], text="y al final del día ya no aguantas los pies?"), dict(t0=a2, t1=a2 + 39 / FPS * fC, state=1, text="No eres tú,"), dict(t0=a2 + 39 / FPS * fC, t1=a3, state=2, text="son tus tenis.")]
        title = (0, a2)
    t = 0
    for p in P: p["t0"] = t; t += p["n"]; p["t1"] = t; p["f"] = round(p["n"] / ((p["b"] - p["a"]) / FPS), 3)
    return P, V, C, t, title
if __name__ == "__main__":
    bp, bv, bc, bt = body_plan()
    for v in ("H1", "H2", "H3"):
        P, V, C, ht, title = hook(v)
        json.dump(dict(version=v, hook=P, hook_len=ht, title=dict(t0=title[0], t1=title[1], lines=TITLE[v]), body=bp, body_len=bt, total=ht + bt,
                       voice=[(k, t) for k, t in V] + [(k, t + ht) for k, t in bv], caps=C + [dict(c, t0=c["t0"] + ht, t1=c["t1"] + ht) for c in bc]), open(f"build/plan_{v}.json", "w"), indent=1, ensure_ascii=False)
        print(v, "hook", round(ht, 2), [(p["a"], p["b"], round(p["n"], 2), p["f"]) for p in P], "total", round(ht + bt, 2))
    print("body", round(bt, 2)); fs = [(p["key"], p["f"]) for p in bp if p["kind"] == "lin"]; print("stretch >1.02:", [(k, f) for k, f in fs if f > 1.02])
    with open("edit/rows.md", "w") as o:
        o.write("# COM579 rows: original sentence -> the brief's Spanish -> captions on the original's caption states\n\n| key | English span (s) | Spanish (brief, word for word) | take s @1.10x | picture factor | captions: English state -> Spanish |\n|---|---|---|---|---|---|\n")
        for i, (k, a, b, text) in enumerate(body):
            f = next((p.get("f", "") for p in bp if p.get("key") == k), ""); cs = " / ".join(f"{' '.join(s['text'])} -> {CAP.get(s['id'], '')}" for s in groups.get(i, []))
            o.write(f"| {k} | {a:.2f}-{b:.2f} | {text} | {D[k]:.2f} | {f} | {cs} |\n")
    for i, (k, a, b, text) in enumerate(body):
        print(k, " | ".join(f"[{' '.join(s['text'])}] {CAP.get(s['id'], '')}" for s in groups.get(i, [])))
