"""Two-pass loudnorm to -15 LUFS / -1.5 dBTP on a rendered cut, video stream copied: out/COM556_<H>.mp4 -> out/COM556_<H>_final.mp4.
    python edit/finish.py H1 [H2 H3]"""
import json, re, subprocess, sys
from pathlib import Path
P = Path(__file__).resolve().parent.parent
for h in sys.argv[1:]:
    src, dst = P / "out" / f"COM556_{h}.mp4", P / "out" / f"COM556_{h}_final.mp4"
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(src), "-af", "loudnorm=I=-15:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
    m = json.loads(re.findall(r"\{[^{}]*\}", r)[-1])
    af = (f"loudnorm=I=-15:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
          f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample=48000")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-c:v", "copy", "-af", af, "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(dst)], check=True)
    r = subprocess.run(["ffmpeg", "-nostats", "-i", str(dst), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    print(h, re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1], "LUFS", re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r)[-1], "dBTP")
