"""Pick one take per sentence (exact words first, then pitch nearest the body median, spanish-ads step 3), cap inner pauses at 0.28 s,
tempo per line toward 172 wpm within 1.00-1.10 (the brief: "trim pauses or speed it up to 1.1x"), and time every script word.
python edit/vo.py [KEY=seed ...]  -> vo/<key>.wav (48 kHz mono), vo/vo.json {key: {take, f0, st, tempo, dur, tok: [[start, end, word, state]]}}"""
import sys, os, json, re, difflib, subprocess, numpy as np, librosa, soundfile as sf
sys.path.insert(0, "edit"); from lines import TAKES, HOOKS, SEG, ORDER, text, norm, spell
S = json.load(open("gen/vo/scores.json")); force = dict(a.split("=") for a in sys.argv[1:]); os.makedirs("vo", exist_ok=True); SR = 48000
D = {"130": "ciento treinta", "180": "ciento ochenta", "165": "ciento sesenta y cinco", "140": "ciento cuarenta", "90": "noventa", "60": "sesenta", "12": "doce", "45": "cuarenta y cinco",
     "20000": "veinte mil", "2": "dos", "40": "cuarenta", "30": "treinta", "5": "cinco", "7": "siete", "10": "diez", "11": "once"}
FIX = {"oncloud": "on cloud", "joka": "hóhka", "hoka": "hóhka", "jocas": "hóhka", "joca": "hóhka", "hoca": "hóhka", "oca": "hóhka", "comfortware": "comfortwear", "comfort": "comfortwear", "nike": "nike", "sketchers": "skechers", "squetchers": "skechers", "eskechers": "skechers"}
def htok(words):
    """whisper words -> [(token, start, end)] with digits, $ and % spelled like the script"""
    ws = []; i = 0
    while i < len(words):                                              # join "20" ",000" / "20" ".000"
        a, b, w = words[i]
        if i + 1 < len(words) and re.fullmatch(r"[.,]?000\.?,?", words[i + 1][2]) and re.sub(r"\D", "", w): w = re.sub(r"\D", "", w) + "000"; b = words[i + 1][1]; i += 1
        ws.append((a, b, w)); i += 1
    out = []
    for a, b, w in ws:
        w = w.lower().replace("%", " por ciento ").replace("hsa", "hache ese a").replace("fsa", "efe ese a"); parts = []
        for p in w.split():
            d = re.sub(r"[^0-9]", "", p) if re.search(r"\d", p) else None
            if d: parts += D.get(d, d).split() + (["dólares"] if "$" in p else [])
            else:
                q = re.sub(r"[^a-z0-9áéíóúñü]", "", p); parts += FIX.get(q, q).split()
        parts = [p for p in parts if p]
        for j, p in enumerate(parts): out.append((p, a + (b - a) * j / len(parts), a + (b - a) * (j + 1) / len(parts)))
    return out
def match(k, hyp_tok):
    a = norm(text(k)); b = [t[0] for t in hyp_tok]; return difflib.SequenceMatcher(a=a, b=b, autojunk=False).ratio()
cand = {}
for f, v in S.items(): cand.setdefault(v["key"], []).append((f, v, htok(v["words"])))
body = float(np.median([v["f0"] for f, v in S.items()])); pick = {}
for k in ORDER + list(HOOKS):
    best = None
    for f, v, ht in cand[k]:
        seed = f.split("_")[-1][:3]; m = match(k, ht); st = 12 * np.log2(v["f0"] / body)
        sc = (seed == force.get(k), m >= 0.999, -abs(st) if abs(st) > 1.5 else 0, -max(0, v['wpm'] - 195) - max(0, 115 - v['wpm']), m, -abs(st))   # natural pace: raw read between 115 and 195 wpm
        if best is None or sc > best[0]: best = (sc, f, v, ht, m, st)
    pick[k] = best
out = {}
for k, (sc, f, v, ht, m, st) in pick.items():
    y, _ = librosa.load(f, sr=SR)
    # token times for the script words
    scr = []
    if k in HOOKS:
        for i, seg in enumerate(HOOKS[k]): scr += [(w, i) for w in norm(seg)]
    else:
        for s in TAKES[k]: scr += [(w, s) for w in norm(SEG[s])]
    sm = difflib.SequenceMatcher(a=[w for w, _ in scr], b=[t[0] for t in ht], autojunk=False); tm = [None] * len(scr)
    for i, j, n in sm.get_matching_blocks():
        for q in range(n): tm[i + q] = (ht[j + q][1], ht[j + q][2])
    t0 = ht[0][1]; t1 = ht[-1][2]
    for i in range(len(tm)):                                           # fill unmatched words between their neighbours
        if tm[i] is None:
            p = next((tm[q][1] for q in range(i - 1, -1, -1) if tm[q]), t0); j = next((q for q in range(i + 1, len(tm)) if tm[q]), None); n = tm[j][0] if j is not None else t1
            cnt = (j if j is not None else len(tm)) - i; tm[i] = (p, p + (n - p) / cnt)
    # cut list: trim head/tail silence, cap inner pauses
    iv = librosa.effects.split(y, top_db=36, frame_length=1024, hop_length=256); segs = []; a0 = max(0, iv[0][0] - int(.03 * SR)); cur = a0
    for (s0, e0), (s1, e1) in zip(iv[:-1], iv[1:]):
        gap = (s1 - e0) / SR
        if gap > 0.30: keep = int(0.28 * SR); c0 = e0 + keep // 2; c1 = s1 - keep // 2; segs.append((cur, c0)); cur = c1
    segs.append((cur, min(len(y), iv[-1][1] + int(.06 * SR))))
    def warp(t):
        n = t * SR; acc = 0
        for s, e in segs:
            if n < s: return acc / SR
            if n <= e: return (acc + n - s) / SR
            acc += e - s
        return acc / SR
    yy = np.concatenate([y[s:e] for s, e in segs]); d0 = len(yy) / SR; nw = len(scr); wpm = nw / d0 * 60
    tempo = float(np.clip(172 / wpm, 1.0, 1.10)); sf.write("vo/_t.wav", yy, SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "vo/_t.wav", "-af", f"atempo={tempo:.4f}", "-ar", str(SR), "-ac", "1", f"vo/{k}.wav"], check=True)
    dur = sf.info(f"vo/{k}.wav").duration
    out[k] = dict(take=os.path.basename(f), match=round(m, 3), f0=v["f0"], st=round(float(st), 2), tempo=round(tempo, 3), dur=round(dur, 3), wpm=round(nw / dur * 60),
                  tok=[[round(warp(a) / tempo, 3), round(warp(b) / tempo, 3), w, s] for (a, b), (w, s) in zip(tm, scr)], hyp=v["hyp"])
    flag = ("" if m >= 0.999 else " WORDS") + ("" if abs(st) <= 1.5 else " PITCH")
    print(k, os.path.basename(f), f"m={m:.3f} f0={v['f0']} st={st:+.1f} tempo={tempo:.2f} dur={dur:.2f} wpm={out[k]['wpm']}{flag}", "" if m >= 0.999 else "| " + v["hyp"])
json.dump(out, open("vo/vo.json", "w"), ensure_ascii=False, indent=0)
print("body median", round(body, 1), "total", round(sum(o["dur"] for k, o in out.items() if k not in ("H2", "H3")), 1), "s for H1+body")
