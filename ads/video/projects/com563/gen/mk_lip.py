"""Spanish lip-sync jobs (spanish-ads step 5): COM483's own doctor renders (gen/doc/src, the kling avatar clips of the English ad)
re-mouthed to the final Spanish VO with Kie volcengine/video-to-video-lip-sync (lite): video + audio in, same video out, mouth only.
Each span's audio is cut from the final take so the clip starts exactly where its shot starts (ss = 0 in the engine).
Writes gen/doc/doctor_lines.json (engine timing), gen/doc/es_<id>.wav, gen/doc/jobs.json.   python gen/mk_lip.py"""
import json, subprocess
from pathlib import Path
import numpy as np, soundfile as sf
P = Path(__file__).resolve().parents[1]; D = P / "gen" / "doc"; VO = P / "edit" / "vo_es"
sp = json.load(open(D / "es_spans.json")); TT = sp["_take_t_H1"]
TAKE = {"D_P1": "bodyA", "D_P3": "bodyA", "D_P4": "bodyA", "D_P5": "bodyA", "D_P6": "bodyB", "D_P9": "bodyC", "D_P10": "bodyC"}
SRC = {"D_H1": "D_H2", "D_H2": "D_H3", "D_H3": "D_H3"}       # source render per span: green-screen hook takes must be at least as long as the audio
lines, jobs, secs = {}, [], 0
for k, v in sp.items():
    if k.startswith("_"): continue
    if v.get("hook"):
        h = k[2:]; take = h; s0 = 0.0; dur = sp["_take_t_" + h]["bodyA"] - sp["_take_t_" + h][h] + 0.25
    else:
        take = v["take"]; s0 = v["t0"]; dur = v["dur"] + 0.3
    a, sr = sf.read(VO / f"{take}_final.wav"); lead = np.zeros(int(max(0, -s0) * sr)); seg = np.concatenate([lead, a[int(max(0, s0) * sr):int((s0 + dur) * sr)]])
    seg = np.concatenate([seg, np.zeros(max(0, int(dur * sr) - len(seg)))])
    sf.write(D / f"es_{k}.wav", seg, sr)
    lines[k] = {"take": take, "s0": round(s0, 3), "s1": round(s0 + dur, 3)}
    src = D / "src" / f"{SRC.get(k, k)}.mp4"
    jobs.append({"id": k, "model": "volcengine/video-to-video-lip-sync", "ext": "mp4",
                 "input": {"mode": "lite", "video_url": f"file:{src}", "audio_url": f"file:{D}/es_{k}.wav", "align_audio": True, "align_audio_reverse": True}})
    secs += int(np.ceil(dur)); print(k, take, f"s0 {s0:.2f} dur {dur:.2f} src {src.name}")
json.dump(lines, open(D / "doctor_lines.json", "w"), indent=1); json.dump(jobs, open(D / "jobs.json", "w"), indent=1)
print(len(jobs), "jobs,", secs, "billed seconds (est.)")
