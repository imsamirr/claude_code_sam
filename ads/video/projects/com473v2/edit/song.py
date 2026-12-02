"""Suno (via Kie market API) for the COM473V2 song.  Run from the project folder.
    python edit/song.py gen <name> <lyrics.txt> [persona_id]     -> song/<name>_0.mp3, _1.mp3 + song/<name>.json (task, ids, credits)
    python edit/song.py persona <name> <track_index> <start> <end> -> prints persona id, saved in song/persona.json
Docs: https://docs.kie.ai/suno-api/generate-music (model ai-music-api/generate, input.model V6, custom_mode, lyrics, style)."""
import json, os, sys, time, requests
K = os.environ["KIE_AI"]; H = {"Authorization": f"Bearer {K}"}; API = "https://api.kie.ai/api/v1"
STYLE = ("1930s novelty cartoon swing, vintage ragtime jazz, theatrical vaudeville show tune, 108 bpm bouncy 4/4 swing shuffle, upright walking bass, bouncy stride piano, "
         "banjo and acoustic rhythm guitar on the offbeats, muted trumpet and brass stabs, playful clarinet fills, snare brushes, woodblock clacks, "
         "energetic charming 1930s vintage female vocal, crisp Broadway diction, bright retro tone, rhythmic talk-singing in swing time, playful vibrato on held notes, fast clear enunciation, old gramophone warmth")
def bal(): return requests.get(f"{API}/chat/credit", headers=H, timeout=30).json()["data"]
def task(model, inp):
    r = requests.post(f"{API}/jobs/createTask", headers=H, json={"model": model, "input": inp}, timeout=60).json()
    if r.get("code") != 200: raise SystemExit(r)
    return r["data"]["taskId"]
def wait(tid, tmax=900):
    t0 = time.time()
    while time.time() - t0 < tmax:
        d = requests.get(f"{API}/jobs/recordInfo", params={"taskId": tid}, headers=H, timeout=60).json().get("data") or {}
        if d.get("state") in ("success", "fail"): return d
        time.sleep(10)
    raise SystemExit("timeout " + tid)
c = sys.argv[1]
if c == "gen":
    name, lf = sys.argv[2:4]; pid = sys.argv[4] if len(sys.argv) > 4 else None
    inp = {"custom_mode": True, "instrumental": False, "model": "V6", "title": "Why Nurses Never Wore Foam", "style": STYLE, "lyrics": open(lf).read(),
           "vocal_gender": "f", "negative_tags": "modern pop, electronic, autotune, male vocal, rap, rock drums"}
    if pid: inp.update(persona_id=pid, persona_model="voice_persona")
    b0 = bal(); tid = task("ai-music-api/generate", inp); print("task", tid, flush=True)
    d = wait(tid); json.dump(d, open(f"song/{name}.json", "w"), indent=1)
    if d["state"] != "success": raise SystemExit(d.get("failMsg"))
    rj = json.loads(d["resultJson"]) if d.get("resultJson") else {}
    tracks = (d.get("response") or {}).get("data") or rj.get("data") or (rj.get("response") or {}).get("data") or rj.get("sunoData") or []
    for i, t in enumerate(tracks):
        u = t.get("audio_url") or t.get("audioUrl"); open(f"song/{name}_{i}.mp3", "wb").write(requests.get(u, timeout=300).content)
        print(i, t.get("id"), t.get("duration"), u, flush=True)
    print("credits", d.get("creditsConsumed"), "balance used", round(b0 - bal(), 2))
elif c == "persona":
    name, idx, a, b = sys.argv[2], int(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
    d = json.load(open(f"song/{name}.json")); rj = json.loads(d["resultJson"]) if d.get("resultJson") else {}
    tracks = (d.get("response") or {}).get("data") or rj.get("data") or (rj.get("response") or {}).get("data") or rj.get("sunoData")
    tid = task("ai-music-api/generate-persona", {"task_id": d["taskId"], "audio_id": tracks[idx]["id"], "name": "Clara swing singer",
               "description": "Bright 1930s vaudeville swing female vocalist, crisp Broadway diction, talk-singing over ragtime piano and walking bass", "vocal_start": a, "vocal_end": b})
    r = wait(tid); json.dump(r, open("song/persona.json", "w"), indent=1); print(r.get("state"), r.get("resultJson"), r.get("creditsConsumed"))
