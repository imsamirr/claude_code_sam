"""Shared EDL builder for the Pixar pilots (COM471-473). Each ad's edl47x.py gives:
  HOOKS = {"H1": [(anchor phrase, src, ss, extra), ...], ...}   BODY = {"P1": [(anchor phrase, src, ss, extra), ...], ...}
  SUPERS = {(sec, anchor phrase): (lines,)}  (text picked verbatim from StefanBrain's production table)
Sources: "gen/<id>.mp4" (Kie clips, symlinked from pixar3/gen), "S:<id>" = a still keyframe (pixar3/gen/<id>.png, moved by the engine zoom),
or a library path under sciatica_v1/assets. ss = in-point inside the source (8 s Veo clips are cut into 2-3 shots each)."""
import json, re, os, subprocess
from pathlib import Path
norm = lambda x: re.sub(r"[^a-z0-9']", "", x.lower())
GEN = Path(__file__).resolve().parent / "gen"
MIN_GAP = 1.3

def load_words(E):
    W = {}
    for take in ("H1", "H2", "H3", "bodyA", "bodyB"):
        for sec, ws in json.load(open(E / "vo3" / f"{take}_final.json"))["sections"].items(): W[sec] = ws
    return W

def still_clip(P, sid):
    """turn a still keyframe into an 8 s clip once (the engine's zoom moves it)"""
    out = P / "gen" / f"{sid}_still.mp4"
    if not out.exists():
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", str(GEN / f"{sid}.png"), "-t", "8", "-r", "30",
                        "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,format=yuv420p", "-c:v", "libx264", "-crf", "16", str(out)], check=True)
    return f"gen/{sid}_still.mp4"

def link_gen(P):
    for f in GEN.glob("*.mp4"):
        d = P / "gen" / f.name
        if not d.exists(): os.symlink(os.path.relpath(f, d.parent), d)

def make(P, WORDS, HOOKS, BODY, SUPERS, HOOK_TEXT, END_CARD):
    link_gen(P)
    def anchor(sec, phrase, cur):
        ws = WORDS[sec]; toks = [t for t in (norm(t) for t in phrase.split()) if t][:3]
        for i in range(cur, len(ws) - len(toks) + 1):
            if [norm(w["w"]) for w in ws[i:i + len(toks)]] == toks:
                n = sum(1 for k in range(i) if [norm(w["w"]) for w in ws[k:k + len(toks)]] == toks) + 1
                return i, (" ".join(w["w"] for w in ws[i:i + len(toks)]) + (f"#{n}" if n > 1 else ""))
        raise KeyError(f"{sec}: {phrase!r} after word {cur}")
    def shot(sec, ph, src, ss, ex, cur):
        i, w = anchor(sec, ph, cur)
        if src.startswith("S:"): src = still_clip(P, src[2:]); ex = {"zoom": (1.0, 1.12), **ex}
        lib = not src.startswith("gen/")
        s = {"sec": sec, "w": 0 if i == 0 else w, "src": src if not lib else "assets/" + src, "ss": ss,
             "fx": {"zoom": ex.get("zoom", (1.02, 1.07)), **{k: v for k, v in ex.items() if k in ("fx", "crop", "speed")}}}
        if ex.get("keep_text"): s["keep_text"] = True
        if ex.get("keep"): s["keep"] = True
        if (sec, ph) in SUPERS: s["super"] = SUPERS[(sec, ph)]
        return i + 1, s
    def build_shots(hook):
        out = []
        for sec, lst in [(hook, HOOKS[hook])] + list(BODY.items()):
            cur, sec_shots = 0, []
            for ph, src, ss, ex in lst:
                i0 = anchor(sec, ph, cur)[0]; cur, s = shot(sec, ph, src, ss, ex, cur); s["_t"] = WORDS[sec][i0]["s"]; sec_shots.append(s)
            # prune: every shot >= MIN_GAP s (the engine would drop shorter ones and stretch the previous shot)
            end = WORDS[sec][-1]["e"] + (0.9 if sec.startswith("H") else 0.5); kept = []
            for s in sec_shots:                              # keep earlier anchors; skip one that comes < MIN_GAP after the last kept
                if kept and s["_t"] - kept[-1]["_t"] < MIN_GAP and not s.get("keep"): continue
                kept.append(s)
            if len(kept) > 1 and end - kept[-1]["_t"] < MIN_GAP and not kept[-1].get("keep"): kept.pop()
            for k, s in enumerate(kept):                    # gen clips are 8 s: pull the in-point back so the shot ends inside the clip
                d = (kept[k + 1]["_t"] if k + 1 < len(kept) else end) - s["_t"] + 0.1
                if s["src"].startswith("gen/V") and s["ss"] + d > 7.9: s["ss"] = round(max(0.0, 7.9 - d), 2)
                out.append(s)
        for s in out:
            if s["sec"] == hook: s.update(hook=HOOK_TEXT[hook], nocap=True)
        out[-1].update(hook=END_CARD, hook_y=900, nocap=True, stickers=[{"img": "ARROW", "x": 540, "y": 1330, "t0": 0.4, "sc": 1.0}])
        return out
    def sections():
        sup = [s for s in build_shots("H1") if s.get("super") and s["sec"].startswith("P")]
        return [(a["sec"], a["w"], (b["w"] if b and b["sec"] == a["sec"] else None), a["super"]) for a, b in zip(sup, sup[1:] + [None])]
    return build_shots, sections

def card(red, black, n=20):
    """SB's card lines -> hook_box lines in caps, split into k balanced lines of <= ~n chars (words unchanged)"""
    import math
    def wrap(t, n=n):
        ws = t.upper().split(); k = max(1, math.ceil(len(t) / n)); L = []
        while k > 1:
            tgt = len(" ".join(ws)) / k
            cut = min(range(1, len(ws)), key=lambda j: abs(len(" ".join(ws[:j])) - tgt)); L.append(" ".join(ws[:cut])); ws = ws[cut:]; k -= 1
        return tuple(L + [" ".join(ws)])
    return (wrap(red, 15), wrap(black))
