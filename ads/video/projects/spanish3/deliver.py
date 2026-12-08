"""Master + SRT: picture.mp4 (render.py) + mix.wav (mix.py) -> <k>/out/<NAME>_ES_final.mp4 and <k>/out/<NAME>_ES.srt
The SRT holds the Spanish captions exactly as burned in (one cue per caption element, its own first and last frame)."""
import json, subprocess, sys
k = sys.argv[1]; FPS = 30
NAME = {"com454_ho3": "COM454_HO3", "seniors": "Seniors", "traveling": "Traveling"}[k]
out = f"{k}/out/SPANISH3_{NAME}_ES_final.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{k}/build/picture.mp4", "-i", f"{k}/build/mix.wav", "-map", "0:v", "-map", "1:a",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart", out], check=True)
els = json.load(open(f"{k}/build/es_elements.json"))
ts = lambda f: f"{int(f / FPS // 3600):02d}:{int(f / FPS % 3600 // 60):02d}:{int(f / FPS % 60):02d},{int(round(f / FPS * 1000)) % 1000:03d}"
cues = [e for e in sorted(els, key=lambda e: e["f0"]) if e.get("es_text")]
srt = "\n".join(f"{i + 1}\n{ts(e['f0'])} --> {ts(e['f1'])}\n" + "\n".join(e["es_lines"]) + "\n" for i, e in enumerate(cues))
open(f"{k}/out/SPANISH3_{NAME}_ES.srt", "w").write(srt)
d = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_name,width,height", "-of", "json", out], capture_output=True, text=True).stdout
print(out, json.loads(d)["format"]["duration"], len(cues), "cues")
