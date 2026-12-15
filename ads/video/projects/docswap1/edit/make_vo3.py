"""v3 voice (user 2026-12-15: tone changed on the brand names): one consistent ElevenLabs read, Matilda, eleven_multilingual_v2,
one take per sentence with the neighbouring sentences as context (previous_text/next_text), speed chosen so each sentence fits its
original span; tempo nudged (<=1.12) only if needed. -> edit/vo3/sNN.wav + edit/vo3/vo3.json"""
import os, json, subprocess, requests, numpy as np
V = "XrExE9yKIg1WjnnlVkGX"; K = os.environ["ElevenLabKey"]; S = json.load(open("edit/vo3/script.json")); out = {}
def trim(src, dst):
    subprocess.run(["ffmpeg","-v","quiet","-y","-i",src,"-af","silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse","-ac","1","-ar","44100",dst],check=True)
    return float(subprocess.run(["ffprobe","-v","quiet","-show_entries","format=duration","-of","csv=p=0",dst],capture_output=True,text=True).stdout)
for i, (s, e, txt) in enumerate(S):
    room = e - s; best = None
    for spd in [1.0, 1.08, 1.16, 1.2]:
        mp3 = f"edit/vo3/s{i:02d}_{spd}.mp3"
        if not os.path.exists(mp3):
            body = {"text": txt, "model_id": "eleven_multilingual_v2", "seed": 7, "voice_settings": {"stability": 0.6, "similarity_boost": 0.8, "style": 0.0, "speed": spd},
                    "previous_text": S[i-1][2] if i else "", "next_text": S[i+1][2] if i + 1 < len(S) else ""}
            r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{V}", headers={"xi-api-key": K}, json=body, timeout=300)
            if r.status_code != 200: raise SystemExit(f"{i} {r.status_code} {r.text[:200]}")
            open(mp3, "wb").write(r.content)
        d = trim(mp3, f"edit/vo3/s{i:02d}_{spd}.wav")
        if d <= room + 0.06: best = (spd, d); break
        best = (spd, d)
    spd, d = best; tempo = max(1.0, d / (room + 0.06))
    src = f"edit/vo3/s{i:02d}_{spd}.wav"; dst = f"edit/vo3/s{i:02d}.wav"
    if tempo > 1.0: subprocess.run(["ffmpeg","-v","quiet","-y","-i",src,"-af",f"atempo={tempo:.4f}",dst],check=True)
    else: subprocess.run(["cp", src, dst])
    out[i] = {"s": s, "e": e, "text": txt, "speed": spd, "dur": round(d / tempo, 2), "tempo": round(tempo, 3), "room": round(room, 2)}
    print(i, out[i], flush=True)
json.dump(out, open("edit/vo3/vo3.json", "w"), ensure_ascii=False, indent=1)
