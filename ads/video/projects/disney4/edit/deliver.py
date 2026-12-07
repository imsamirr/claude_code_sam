"""Master the render: two-pass loudnorm to -15 LUFS / -1.5 dBTP, AAC 192k, SRT from the caption track, 540p preview.
    python edit/deliver.py -> out/DISNEY4_remake_v1_final.mp4, out/DISNEY4_remake_v1.srt, out/DISNEY4_remake_v1_preview540.mp4"""
import json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__)); import build as B
NAME = "COM505_" + B.TL.HOOK + "_v1" if B.TL.HOOK else "DISNEY4_remake_v1"; os.makedirs("out", exist_ok=True)
p = subprocess.run(["ffmpeg", "-hide_banner", "-i", B.TL.AUDIO, "-af", "loudnorm=I=-15:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
m = json.loads(re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", p, re.S).group(0))
af = f"loudnorm=I=-15:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"build/video{B.TAG}.mp4", "-i", B.TL.AUDIO, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", af, "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", f"out/{NAME}_final.mp4"], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"out/{NAME}_final.mp4", "-vf", "scale=540:960", "-c:v", "libx264", "-crf", "24", "-preset", "fast", "-c:a", "aac", "-b:a", "128k", f"out/{NAME}_preview540.mp4"], check=True)
def ts(t): h = int(t // 3600); mm = int(t % 3600 // 60); s = t % 60; return f"{h:02d}:{mm:02d}:{int(s):02d},{int(round((s - int(s)) * 1000)) % 1000:03d}"
with open(f"out/{NAME}.srt", "w") as f:
    for i, c in enumerate(B.captions(), 1): f.write(f"{i}\n{ts(c['t0'])} --> {ts(c['t1'])}\n{' '.join(c['lines'])}\n\n")
q = subprocess.run(["ffmpeg", "-hide_banner", "-i", f"out/{NAME}_final.mp4", "-af", "loudnorm=print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
print("LUFS", json.loads(re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", q, re.S).group(0))["input_i"]); print("wrote", NAME)
