"""COM486 music bed (tool from COM508): an instrumental made with Suno through Kie (no words, so nothing for StefanBrain to write).
    python edit/music.py   -> song/bed_{0,1}.mp3, then the chosen take is converted to build/music.wav"""
import json, os, subprocess, time, requests
from pathlib import Path
P = Path(__file__).resolve().parent.parent; S = P / "song"; S.mkdir(exist_ok=True)
H = {"Authorization": f"Bearer {os.environ['KIE_AI']}", "Content-Type": "application/json"}; API = "https://api.kie.ai/api/v1"
body = {"prompt": "", "style": "light cheerful instrumental background music for a stop-motion animated family ad, pizzicato strings, glockenspiel, soft sleigh bells, acoustic guitar and light hand percussion, cosy holiday workshop mood, steady 104 bpm, no vocals",
        "title": "Workshop Bed", "customMode": True, "instrumental": True, "model": "V4_5", "negativeTags": "vocals, singing, voice, heavy drums, edm", "callBackUrl": "https://example.com/none"}
r = requests.post(f"{API}/generate", headers=H, json=body, timeout=60).json(); print(r, flush=True); tid = r["data"]["taskId"]
for _ in range(90):
    time.sleep(10); d = requests.get(f"{API}/generate/record-info", params={"taskId": tid}, headers=H, timeout=60).json().get("data") or {}
    if d.get("status") == "SUCCESS": break
    if "FAIL" in str(d.get("status")) or "ERROR" in str(d.get("status")): raise SystemExit(d)
for k, t in enumerate(d["response"]["sunoData"]):
    f = S / f"bed_{k}.mp3"; f.write_bytes(requests.get(t["audioUrl"], timeout=300).content); print(f.name, t.get("duration"), flush=True)
(P / "build").mkdir(exist_ok=True)
subprocess.run(["ffmpeg", "-v", "quiet", "-y", "-i", str(S / "bed_0.mp3"), "-ac", "1", "-ar", "48000", str(P / "build" / "music.wav")], check=True)
