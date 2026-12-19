"""v2 body lip-sync jobs (round 1): the five doctor lines with new words, on COM483's own renders of the same beat.
Audio = the final v2 take from the shot's start for its length + 0.3 s. Also writes gen/doc2/doctor_lines.json (hooks, reused v1 clips, new clips)."""
import json, numpy as np, soundfile as sf
from pathlib import Path
P = Path(__file__).resolve().parents[1]; D = P / "gen/doc2"; V = P / "edit/vo_v2"
sp = json.load(open(D / "es_spans.json")); reuse = json.load(open(D / "reuse.json"))
SRC = {"D_P1": "D_P1", "D_P5": "D_P4", "D_P7": "D_P5", "D_P9": "D_P6", "D_P14": "D_P9"}   # COM483 render of the same beat (Hoka intro, Skechers intro, holding our shoe)
lines = {f"D_{h}": {"take": h, "s0": 0.0} for h in ("H1", "H2", "H3")}; lines.update(reuse)
jobs = [j for j in json.load(open(D / "jobs.json")) if j["id"].startswith("D_H")]; billed = 0
for k, src in SRC.items():
    v = sp[k]; take = v["take"]; s0 = v["t0"]; dur = v["dur"] + 0.3
    a, sr = sf.read(V / f"{take}_final.wav"); lead = np.zeros(int(max(0, -s0) * sr))
    seg = np.concatenate([lead, a[int(max(0, s0) * sr):int((s0 + dur) * sr)]]); seg = np.concatenate([seg, np.zeros(max(0, int(dur * sr) - len(seg)))])
    sf.write(D / f"es_{k}.wav", seg, sr); lines[k] = {"take": take, "s0": round(s0, 3), "s1": round(s0 + dur, 3)}
    jobs.append({"id": k, "model": "volcengine/video-to-video-lip-sync", "ext": "mp4",
                 "input": {"mode": "lite", "video_url": f"file:{P}/gen/doc/src/{src}.mp4", "audio_url": f"file:{D}/es_{k}.wav", "align_audio": True, "align_audio_reverse": True}})
    billed += int(dur) * 8; print(k, take, f"s0 {s0:.2f} dur {dur:.2f} src {src}")
json.dump(lines, open(D / "doctor_lines.json", "w"), indent=1); json.dump(jobs, open(D / "jobs.json", "w"), indent=1)
print("body quote ~", billed, "credits")
