"""out/COM562_<H>_raw.mp4 -> out/COM562_<H>_final.mp4 (two-pass loudnorm -15 LUFS / -1.5 dBTP, video copied). python edit/deliver.py H1 H2 H3"""
import json, subprocess, sys, re
for h in sys.argv[1:]:
    src, dst = f"out/COM562_{h}_raw.mp4", f"out/COM562_{h}_final.mp4"
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", src, "-af", "loudnorm=I=-15:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
    m = json.loads(re.findall(r"\{[^{}]+\}", r)[-1])
    af = f"loudnorm=I=-15:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-c:v", "copy", "-af", af, "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", dst], check=True)
    print(h, "in", m["input_i"], "LUFS ->", dst, flush=True)
