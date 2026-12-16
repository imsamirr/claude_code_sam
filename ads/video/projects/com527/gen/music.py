"""Music bed matched to the reference (COM527 OrthoFit founder confession: soft warm acoustic bed under the voice): mono mix, a quiet continuous bed under the voice (never under -45 dB in 0.25 s), profile with voice ~80 BPM, A minor. Suno via Kie, instrumental."""
import os, time, json, requests
API = "https://api.kie.ai/api/v1"; H = {"Authorization": "Bearer " + os.environ["KIE_AI"]}
body = {"prompt": "", "style": "soft warm acoustic guitar fingerpicking with light felt piano, gentle and hopeful, 90 BPM, C major, steady and minimal, no drums, no build-up, no lead melody, quiet background bed for a spoken voiceover",
        "title": "COM527 bed", "customMode": True, "instrumental": True, "model": "V4_5", "negativeTags": "vocals, drums, build, drop, epic, cinematic rise", "callBackUrl": "https://example.com/none"}
r = requests.post(f"{API}/generate", headers=H, json=body, timeout=60).json(); print(r, flush=True); tid = r["data"]["taskId"]
t0 = time.time()
while time.time() - t0 < 1200:
    time.sleep(10); d = requests.get(f"{API}/generate/record-info", params={"taskId": tid}, headers=H, timeout=60).json().get("data") or {}
    st = d.get("status")
    if st == "SUCCESS": break
    if st and ("FAIL" in st or "ERROR" in st): raise SystemExit(str(d)[:500])
os.makedirs("music", exist_ok=True); out = []
for k, t in enumerate(d["response"]["sunoData"]):
    open(f"music/bed_{k}.mp3", "wb").write(requests.get(t["audioUrl"], timeout=300).content); out.append({"k": k, "url": t["audioUrl"], "dur": t.get("duration")}); print(k, t.get("duration"))
json.dump({"task": tid, "style": body["style"], "tracks": out}, open("music/_log.json", "w"), indent=1)
