"""Lip-sync jobs: a clean clip of the base ad's podiatrist (DISNEY4 avatar renders, gen/docsrc) from src_ss, audio length + 0.4 s,
+ our VO segment -> Kie volcengine video-to-video lip-sync (lite).  python gen/mk_lip.py"""
import json, subprocess, sys
sys.path.insert(0, "edit"); import edl500 as EDL
seg = json.load(open("gen/doc/segments.json")); jobs = []
for k, m in seg.items():
    d = EDL.DOC[k]; src = f"gen/doc/src_{k}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(d["src_ss"]), "-i", d["src"], "-t", f"{m['dur'] + 0.4:.2f}", "-an", "-vf", "scale=1080:1920,fps=30",
                    "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", src], check=True)
    jobs.append({"id": k, "model": "volcengine/video-to-video-lip-sync", "input": {"mode": "lite", "video_url": "file:" + src, "audio_url": f"file:gen/doc/{k}.wav", "align_audio": True, "align_audio_reverse": True}, "ext": "mp4"})
json.dump(jobs, open("gen/doc/jobs.json", "w"), indent=1); print(len(jobs), "jobs")
