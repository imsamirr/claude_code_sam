"""COM478 song (Suno via Kie): the lyric is StefanBrain's (edit/lyrics.json), sung by an AI voice in the style the brief sets.
    python edit/song.py gen H1 [tag]      -> song/<H>_<tag>_{0,1}.mp3 + Kie's word timings (+ log in song/_log.json)
    python edit/song.py align H1 <file>   -> song/H1.wav (48 k mono) + song/H1_words.json  {line id: [{w, s, e}]}  (our lyric words on the sung timings)
"""
import json, os, re, subprocess, sys, time, requests
from pathlib import Path
E = Path(__file__).resolve().parent; P = E.parent; S = P / "song"; S.mkdir(exist_ok=True)
K = os.environ["KIE_AI"]; H = {"Authorization": f"Bearer {K}", "Content-Type": "application/json"}; API = "https://api.kie.ai/api/v1"
L = json.load(open(E / "lyrics.json"))
norm = lambda x: re.sub(r"[^a-z0-9']", "", x.lower().replace("’", "'"))

def lines(hook):                       # [(id, text)] in sung order
    return [(f"{hook}{chr(97 + i)}", t) for i, t in enumerate(L["hooks"][hook])] + [(r["id"], r["text"]) for r in L["body"] if hook not in r.get("skip", [])]

def sung_text(hook):
    out, cur = [], None
    for i, t in lines(hook):
        sec = next((r.get("section") for r in L["body"] if r["id"] == i), "[Verse]" if i.endswith("a") and i.startswith("H") else None)
        if sec: out.append(("\n" if out else "") + sec)
        out.append(L.get("sing", {}).get(i, t))
    return "\n".join(out)

def bal(): return requests.get(f"{API}/chat/credit", headers=H, timeout=30).json()["data"]

def gen(hook, tag="a"):
    b0 = bal(); body = {"prompt": sung_text(hook), "style": L["style"], "title": L["title"], "customMode": True, "instrumental": False, "model": L.get("model", "V4_5"),
                        "negativeTags": L.get("negative", ""), "vocalGender": "f", "callBackUrl": "https://example.com/none"}
    r = requests.post(f"{API}/generate", headers=H, json=body, timeout=60).json(); print(r, flush=True); tid = r["data"]["taskId"]
    t0 = time.time()
    while time.time() - t0 < 900:
        time.sleep(10); d = requests.get(f"{API}/generate/record-info", params={"taskId": tid}, headers=H, timeout=60).json().get("data") or {}
        st = d.get("status"); print(st, flush=True)
        if st == "SUCCESS": break
        if st and ("FAIL" in st or "ERROR" in st): raise RuntimeError(d)
    logf = S / "_log.json"; log = json.load(open(logf)) if logf.exists() else []
    for k, t in enumerate(d["response"]["sunoData"]):
        f = S / f"{hook}_{tag}_{k}.mp3"; f.write_bytes(requests.get(t["audioUrl"], timeout=300).content)
        a = requests.post(f"{API}/generate/get-timestamped-lyrics", headers=H, json={"taskId": tid, "audioId": t["id"]}, timeout=120).json()
        json.dump(a.get("data") or a, open(S / f"{hook}_{tag}_{k}_kie.json", "w"))
        print(f.name, t.get("duration"), flush=True)
    b1 = bal(); log.append({"hook": hook, "tag": tag, "task": tid, "used": round(b0 - b1, 2), "at": time.strftime("%F %T")}); json.dump(log, open(logf, "w"), indent=1); print("credits", round(b0 - b1, 2))

LEAD = 0.45
def align(hook, f):
    """map our lyric words onto the sung word timings (Kie's alignment; faster-whisper as a cross-check is in check())."""
    kie = json.load(open(str(f).replace(".mp3", "_kie.json")))["alignedWords"]
    sung = []
    for a in kie:
        for w in re.sub(r"\[[^\]]*\]", " ", a["word"]).split():
            if norm(w): sung.append({"w": w, "s": a["startS"], "e": a["endS"]})
    want = [(i, w) for i, t in lines(hook) for w in t.split() if norm(w)]
    import difflib
    sm = difflib.SequenceMatcher(None, [norm(w) for _, w in want], [norm(x["w"]) for x in sung], autojunk=False)
    tm = [None] * len(want)
    for a, b, n in sm.get_matching_blocks():
        for k in range(n): tm[a + k] = (sung[b + k]["s"], sung[b + k]["e"])
    miss = [want[k][1] for k in range(len(want)) if tm[k] is None]
    for k in range(len(want)):                           # fill gaps by interpolation between matched neighbours
        if tm[k] is None:
            a = next((j for j in range(k - 1, -1, -1) if tm[j]), None); b = next((j for j in range(k + 1, len(want)) if tm[j] and tm[j] != "x"), None)
            s0 = tm[a][1] if a is not None else 0.0; s1 = tm[b][0] if b is not None else s0 + 0.4
            n = (b if b is not None else k + 1) - (a if a is not None else -1); step = (s1 - s0) / n
            tm[k] = (s0 + step * (k - (a if a is not None else -1) - 1), s0 + step * (k - (a if a is not None else -1)))
    off = max(0.0, min(s for s, e in tm) - LEAD)            # cut the instrumental intro: the voice starts at LEAD s, like the reference (0.3 s)
    tm = [(s - off, e - off) for s, e in tm]; W = {}
    for (i, w), (s, e) in zip(want, tm): W.setdefault(i, []).append({"w": w, "s": round(s, 3), "e": round(max(e, s + 0.05), 3)})
    json.dump(W, open(S / f"{hook}_words.json", "w"), indent=0)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{off:.3f}", "-i", str(f), "-af", "afade=t=in:d=0.08", "-ac", "1", "-ar", "48000", str(S / f"{hook}.wav")], check=True)
    print(hook, len(want), "words", "unmatched:", miss, "last word ends", max(w["e"] for ws in W.values() for w in ws))
    for i, ws in W.items(): print(f"  {ws[0]['s']:6.2f}-{ws[-1]['e']:6.2f} {i:5s} {' '.join(w['w'] for w in ws)}")

if __name__ == "__main__":
    c = sys.argv[1]
    if c == "gen": gen(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "a")
    elif c == "align": align(sys.argv[2], sys.argv[3])
    elif c == "text": print(sung_text(sys.argv[2]))
