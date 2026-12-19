"""v2 hook lip-sync jobs: hook take + the 0.4 s gap and 0.25 s tail the engine leaves before body A (PiP shows for the whole hook).
Source: COM483's green-screen H3 take (17.3 s, longer than every Spanish hook).  -> gen/doc2/es_D_H*.wav, gen/doc2/jobs.json"""
import json, numpy as np, soundfile as sf
from pathlib import Path
P = Path(__file__).resolve().parents[1]; D = P / "gen/doc2"; jobs = []
old = json.load(open(D / "jobs.json")) if (D / "jobs.json").exists() else []
for h in ("H1", "H2", "H3"):
    a, sr = sf.read(P / f"edit/vo_v2/{h}_final.wav"); seg = np.concatenate([a, np.zeros(int(0.65 * sr))])
    sf.write(D / f"es_D_{h}.wav", seg, sr); print(h, round(len(seg) / sr, 2), "s")
    jobs.append({"id": f"D_{h}", "model": "volcengine/video-to-video-lip-sync", "ext": "mp4",
                 "input": {"mode": "lite", "video_url": f"file:{P}/gen/doc/src/D_H3.mp4", "audio_url": f"file:{D}/es_D_{h}.wav", "align_audio": True, "align_audio_reverse": True}})
ids = {j["id"] for j in jobs}; json.dump([j for j in old if j["id"] not in ids] + jobs, open(D / "jobs.json", "w"), indent=1)
