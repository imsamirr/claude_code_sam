"""The original's captions as events, redrawn at 1080 on top of the doctor -> <k>/build/caps.json + <k>/out/<code>.srt
Events (which words, on which frames) come from the OCR track of the original's caption band (ocr_ref.py, every 2nd frame), so the
breaks and timing are the winning ad's own. OCR runs the italic words together ("whospendthe"), so each event is matched to the
voice transcript (words.py) character by character and claims the spoken words its letters match; the words drawn are the
transcript's, written the way the original writes them (5:00, 3.8, $140, 60%). The original's deliberate misspellings of rival
brands (Br00ks Gh0st, H0kas, OnCl0ud, N*w B*lance) come out spelled right (house_style Precedence 2: correct names).
Karaoke (VID1): each word lights at its spoken time.   python caps.py <k>"""
import sys, json, glob, re, difflib, os
k = sys.argv[1]; FPS = 30
CODE = {"vid1": "DECWK2-VID1-DOC", "vid2": "DECWK2-VID2-DOC"}[k]
BAND = {"vid1": (950, 1012), "vid2": (945, 1045)}[k]          # caption line centres at 720x1280 (VID1 pills sit at ~912, above)
o = {}
for p in glob.glob(f"{k}/build/ocr_*.json"): o.update({int(f): v for f, v in json.load(open(p)).items()})
W = json.load(open(f"{k}/build/words.json"))
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower().replace("0", "o"))     # 0/o folded: the original writes H0kas, Br00ks
def frame_lines(L):
    bx = [b for b in L if BAND[0] <= (b[1] + b[3]) / 2 <= BAND[1] and b[5] >= 0.6 and (b[2] - b[0]) > 12]
    bx.sort(key=lambda b: (b[1] + b[3]) / 2); rows = []
    for b in bx:
        if rows and abs((b[1] + b[3]) / 2 - rows[-1][0]) < 14: rows[-1][1].append(b)
        else: rows.append([(b[1] + b[3]) / 2, [b]])
    return [" ".join(x[4] for x in sorted(r[1], key=lambda b: b[0])).strip() for r in rows]
# ---- events: runs of OCR frames showing the same caption ----
ev = []
for f in sorted(o):
    lines = frame_lines(o[f]); key = norm(" ".join(lines))
    if len(key) < 2: continue
    if ev and f - ev[-1]["last"] <= 4 and difflib.SequenceMatcher(None, ev[-1]["key"], key).ratio() >= 0.8:
        e = ev[-1]; e["last"] = f; e["seen"].append(lines)
        if len(key) > len(e["key"]): e["key"] = key; e["lines"] = lines
    else: ev.append({"first": f, "last": f, "key": key, "seen": [lines], "lines": lines})
# ---- character alignment of all events against the transcript ----
E, Ei = [], []
for i, e in enumerate(ev): E += list(e["key"]); Ei += [i] * len(e["key"])
T, Ti = [], []
SPOKEN = [norm(w[2]) for w in W]
for j in range(len(W)):                         # spoken numbers as the original writes them: "five o'clock" -> 5:00, "eight" -> 8
    if SPOKEN[j] == "five" and j + 2 < len(W) and SPOKEN[j + 1] == "o" and SPOKEN[j + 2] == "clock": SPOKEN[j], SPOKEN[j + 1], SPOKEN[j + 2] = "5oo", "", ""
    elif SPOKEN[j] == "eight": SPOKEN[j] = "8"
for j, s_ in enumerate(SPOKEN): T += list(s_); Ti += [j] * len(s_)
owner = {}
for a, b, n in difflib.SequenceMatcher(None, E, T, autojunk=False).get_matching_blocks():
    for q in range(n): owner.setdefault(Ti[b + q], []).append(Ei[a + q])
wev = [None] * len(W)
for j in range(len(W)):                         # a word belongs to the event that matched most of its letters (at least half)
    if j in owner and len(owner[j]) >= 0.5 * len(SPOKEN[j]): wev[j] = max(set(owner[j]), key=owner[j].count)
for j in range(len(W)):                         # "o'clock" rides with its "five"; any other unmatched word was not captioned in the
    if wev[j] is None and SPOKEN[j] == "" and j and wev[j - 1] is not None: wev[j] = wev[j - 1]    # original (number cards, a few skipped words)
for j in range(1, len(W)):                      # "N*w B*lance": the misspelt "New" shares too few letters with "new" to match alone
    if SPOKEN[j] == "balance" and SPOKEN[j - 1] == "new" and wev[j] is not None: wev[j - 1] = wev[j]
    if SPOKEN[j].startswith("cloud") and SPOKEN[j - 1] == "on" and wev[j] is None: wev[j] = wev[j - 1]     # "OnCl Oud"
last = -1
for j in range(len(W)):                         # keep the reading order
    if wev[j] is None: continue
    if wev[j] < last: wev[j] = None; continue
    last = wev[j]
# ---- the words as the original writes them ----
NAMES = {"comfortwear": "ComfortWear", "orthostretch": "OrthoStretch", "hoka": "Hoka", "hokas": "Hokas",
         "bondi": "Bondi", "brooks": "Brooks", "ghost": "Ghost", "new": "new", "balance": "Balance", "cloud": "Cloud", "clouds": "Clouds"}
OVR = {}
for j in range(len(W)):                         # the product name: "OrthoStretch Cushion Shoe"
    if j >= 1 and SPOKEN[j - 1] == "orthostretch": OVR[j] = "Cushion"
    if j >= 2 and SPOKEN[j - 2] == "orthostretch" and SPOKEN[j] == "shoe": OVR[j] = "Shoe"
IDX = {id(w): j for j, w in enumerate(W)}
def fmt(ws):
    """ws: transcript words of one caption -> display tokens with their start times"""
    toks = []
    for w in ws:
        t = OVR.get(IDX[id(w)], w[2])
        if toks and (re.match(r"^[.%,'-]", t) or t.startswith("-")): toks[-1][0] += t; continue
        toks.append([t, w[0]])
    out = []
    for i, (t, s) in enumerate(toks):
        t = t.strip()
        t = re.sub(r"[.,?!]+$", "", t) if not re.match(r"^\$?\d", t) else re.sub(r"[,?!]+$|\.$", "", t)
        low = t.lower()
        if low == "o'clock" and out and out[-1][0].lower() == "five": out[-1][0] = "5:00"; continue
        if low == "eight": t = "8"
        if low in NAMES: t = NAMES[low]
        if low == "on" and i + 1 < len(toks) and toks[i + 1][0].lower().startswith("cloud"): t = "On"
        if low == "new" and i + 1 < len(toks) and toks[i + 1][0].lower().startswith("balance"): t = "New"
        if k == "vid1" and low not in NAMES and t not in ("On", "New", "I", "Cushion", "Shoe"): t = t[:1].lower() + t[1:] if (len(t) == 1 or not t[:2].isupper()) else t
        out.append([t, s])
    if out and out[-1][0] == "it" and len(out) > 1 and out[-2][0] == "breaking": out[-1][0] = "in"   # the original says "breaking in" (ASR misheard)
    return out
CH = []
for i, e in enumerate(ev):
    ws = [W[j] for j in range(len(W)) if wev[j] == i]
    if not ws: continue
    toks = fmt(ws); f0, f1 = e["first"] - 1, e["last"] + 1
    if k == "vid2":
        tc = lambda t: "-".join(p[:1].upper() + p[1:] for p in t.split("-"))
        disp = [tc(t) for t, _ in toks]; lines = [" ".join(disp)]
        if len(e["lines"]) >= 2 and len(" ".join(disp)) > 22:                 # the original's line break, by its share of letters
            share = len(norm(e["lines"][0])) / max(1, len(norm(" ".join(e["lines"])))); acc, cut = 0, len(disp)
            tot = sum(len(norm(x)) for x in disp)
            for q, x in enumerate(disp):
                acc += len(norm(x))
                if acc / max(1, tot) >= share - 0.02: cut = q + 1; break
            if 0 < cut < len(disp): lines = [" ".join(disp[:cut]), " ".join(disp[cut:])]
        CH.append({"f0": f0, "f1": f1, "words": [{"w": tc(t), "s": round(s, 3)} for t, s in toks], "lines": lines})
    else:
        CH.append({"f0": f0, "f1": f1, "words": [{"w": t, "s": round(s, 3)} for t, s in toks]})
for a, b in zip(CH, CH[1:]):
    if a["f1"] >= b["f0"]: a["f1"] = b["f0"] - 1
    elif b["f0"] - a["f1"] <= 6: a["f1"] = b["f0"] - 1          # the original keeps a caption up until the next one
json.dump(CH, open(f"{k}/build/caps.json", "w"), indent=0)
print(k, "OCR events", len(ev), "caption events", len(CH), "words", len(W), "words placed", sum(1 for x in wev if x is not None))
print("   not captioned:", " ".join(W[j][2] for j in range(len(W)) if wev[j] is None))
# ---- SRT from the transcript's sentences ----
def ts_(t): h, r = divmod(t, 3600); m, s = divmod(r, 60); ms = int(round((s % 1) * 1000)); return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{min(ms, 999):03d}"
sents, cur = [], []
for w in W:
    cur.append(w)
    if re.search(r"[.?!]$", w[2]) or (re.search(r",$", w[2]) and w[1] - cur[0][0] > 4): sents.append(cur); cur = []
if cur: sents.append(cur)
os.makedirs(f"{k}/out", exist_ok=True)
with open(f"{k}/out/{CODE}.srt", "w") as fh:
    for i, s in enumerate(sents):
        toks = fmt(s); txt = " ".join(t for t, _ in toks)
        txt = txt[:1].upper() + txt[1:]
        fh.write(f"{i + 1}\n{ts_(s[0][0])} --> {ts_(s[-1][1] + 0.2)}\n{txt}\n\n")
