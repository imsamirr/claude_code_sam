"""Lip-sync clips for Archie (model "a" rows of scenes486.py): the keyframe plus the exact stretch of the picked voice take that the shot covers -> Kie Kling AI Avatar.
A shot's audio runs from its first word (minus LEAD) to the next shot's first word, so the clip drops onto the timeline with its mouth in sync and no hold.
    python edit/sync486.py plan                 -> gen/sync_plan.json (shot windows per voice part) and prints seconds per shot
    python edit/sync486.py run <id> [<id>...] [--pro]   -> gen/V_<id>.mp4, credits in gen/_sync_log.json"""
import json, os, re, subprocess, sys, time, requests
from pathlib import Path
P = Path(__file__).resolve().parent.parent; G = P / "gen"; sys.path.insert(0, str(P / "edit"))
from scenes486 import S
K = os.environ["KIE_AI"]; H = {"Authorization": f"Bearer {K}"}; LEAD = 0.08; GAP = 0.3; TAIL = 0.45   # TAIL: extra real audio after the cut point so the clip never has to be slowed or held (the two style-test clips were made without it)
norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
PART = lambda sec: sec if sec.startswith("H") else ("A" if int(sec[1:]) <= 6 else "B")
def plan():
    out = {}; byp = {}
    for st, sid, line, refs, k, m, mdl in S:
        sec, txt = line.split(" ", 1); byp.setdefault(PART(sec), []).append((sid, sec, txt, mdl))
    for part, rows in byp.items():
        j = json.load(open(P / f"vo/{part}.json")); W = j["words"]; pos = 0; starts = []
        for sid, sec, txt, mdl in rows:
            toks = [norm(t) for t in txt.split()]
            i = next(k for k in range(pos, len(W)) if W[k]["sec"] == sec and [norm(w["w"]) for w in W[k:k + len(toks)]] == toks)
            starts.append(max(0.0, W[i]["s"] - LEAD) if i else 0.0); pos = i + len(toks)
        assert pos == len(W), (part, pos, len(W))                      # every word of the part belongs to exactly one shot
        ends = starts[1:] + [j["dur"] + GAP]
        for (sid, sec, txt, mdl), a, b in zip(rows, starts, ends): out[sid] = {"part": part, "s": round(a, 3), "e": round(b, 3), "model": mdl, "line": txt}
    json.dump(out, open(G / "sync_plan.json", "w"), indent=1); return out
def up(path):
    for a in range(4):
        try: return requests.post("https://kieai.redpandaai.co/api/file-stream-upload", headers=H, files={"file": open(path, "rb")}, data={"uploadPath": "comfortwear/com486", "fileName": os.path.basename(path)}, timeout=180).json()["data"]["downloadUrl"]
        except Exception as e: print("upload retry", e); time.sleep(5)
    raise SystemExit("upload failed")
def run(ids, model):
    pl = plan(); act = {s[1]: s[5] for s in S}; logf = G / "_sync_log.json"; log = json.load(open(logf)) if logf.exists() else {}; pend = {}
    for sid in ids:
        w = pl[sid]; d = w["e"] - w["s"] + TAIL; wav = G / f"A_{sid}.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{w['s']:.3f}", "-t", f"{d:.3f}", "-i", str(P / f"vo/{w['part']}.wav"), "-af", f"apad=whole_dur={d:.3f}", "-ar", "44100", "-ac", "1", str(wav)], check=True)
        jpg = G / f"K_{sid}.jpg"; subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(G / f"K_{sid}.png"), "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920", "-q:v", "2", str(jpg)], check=True)
        prompt = ("A knitted wool plush puppet mascot in a stop-motion style film talks to the camera, his felt mouth opening and closing clearly with every word. " + act[sid] +
                  " Natural blinking. The set, his outfit, his props and everything he holds stay exactly as in the image; nothing new appears. No subtitles, no captions, no text or letters anywhere on screen.")
        r = requests.post("https://api.kie.ai/api/v1/jobs/createTask", headers=H, json={"model": model, "input": {"image_url": up(jpg), "audio_url": up(wav), "prompt": prompt}}, timeout=60).json()
        print(sid, f"{d:.2f}s", model, r.get("code"), r.get("msg"), flush=True)
        if r.get("code") != 200: continue
        pend[sid] = r["data"]["taskId"]; log[sid] = {"task": pend[sid], "model": model, "dur": round(d, 3), "state": "submitted"}; json.dump(log, open(logf, "w"), indent=1)
    t0 = time.time()
    while pend and time.time() - t0 < 2400:
        time.sleep(15)
        for sid, tid in list(pend.items()):
            d = requests.get("https://api.kie.ai/api/v1/jobs/recordInfo", params={"taskId": tid}, headers=H, timeout=60).json().get("data") or {}
            if d.get("state") == "success":
                url = json.loads(d["resultJson"])["resultUrls"][0]; (G / f"V_{sid}.mp4").write_bytes(requests.get(url, timeout=300).content)
                log[sid].update(state="success", url=url, credits=d.get("creditsConsumed")); print("done", sid, d.get("creditsConsumed"), flush=True); pend.pop(sid)
            elif d.get("state") == "fail":
                log[sid].update(state="fail", err=str(d.get("failMsg"))); print("FAIL", sid, d.get("failMsg"), flush=True); pend.pop(sid)
            json.dump(log, open(logf, "w"), indent=1)
    print("still pending", list(pend))
if __name__ == "__main__":
    if sys.argv[1] == "plan":
        pl = plan(); tot = 0
        for sid, w in pl.items():
            if w["model"] == "a": tot += w["e"] - w["s"]; print(sid, w["part"], f"{w['e'] - w['s']:.2f}s")
        print("lip-sync seconds", round(tot, 1), "| all shots:", {sid: round(w["e"] - w["s"], 2) for sid, w in pl.items() if w["model"] != "a"})
    else:
        ids = [a for a in sys.argv[2:] if not a.startswith("--")]; run(ids, "kling/ai-avatar-pro" if "--pro" in sys.argv else "kling/ai-avatar-standard")
