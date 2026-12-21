"""COM556 v2 bed matched to Kyro369v2 (Demucs stem, 2026-12-21): sustained sub-bass notes (69 % of energy < 80 Hz), soft keys, chord change every ~2 s, light percussion, C major, -14.6 dB under the voice. Suno V4_5 via Kie."""
import os, time, json, requests
API = "https://api.kie.ai/api/v1"; H = {"Authorization": "Bearer " + os.environ["KIE_AI"]}
body = {"prompt": "", "style": "warm mellow lo-fi chill-hop instrumental, deep sustained sub-bass notes, soft Rhodes electric piano chords changing every bar, very light muted kick and soft hi-hat, smooth and calm, 92 BPM, C major, steady, no build-up, no lead melody, background bed under a voiceover",
        "title": "COM556 bed v2", "customMode": True, "instrumental": True, "model": "V4_5", "negativeTags": "vocals, acoustic guitar, ukulele, claps, bright, epic, drop, cinematic rise", "callBackUrl": "https://example.com/none"}
r = requests.post(f"{API}/generate", headers=H, json=body, timeout=60).json(); print(r, flush=True); tid = r["data"]["taskId"]
t0 = time.time()
while time.time() - t0 < 1200:
    time.sleep(10); d = requests.get(f"{API}/generate/record-info", params={"taskId": tid}, headers=H, timeout=60).json().get("data") or {}
    st = d.get("status")
    if st == "SUCCESS": break
    if st and ("FAIL" in st or "ERROR" in st): raise SystemExit(str(d)[:500])
os.makedirs("music2", exist_ok=True); out = []
for k, t in enumerate(d["response"]["sunoData"]):
    open(f"music2/bed_{k}.mp3", "wb").write(requests.get(t["audioUrl"], timeout=300).content); out.append({"k": k, "url": t["audioUrl"], "dur": t.get("duration")}); print(k, t.get("duration"))
json.dump({"task": tid, "style": body["style"], "tracks": out}, open("music2/_log.json", "w"), indent=1)
