"""Master a rendered COM473V2 cut: two-pass loudnorm to -15 LUFS / -1.5 dBTP, 540p preview, asset sheet.   python edit/finish.py H1 [H2 H3]"""
import csv, json, re, subprocess, sys, os
from pathlib import Path
P = Path(__file__).resolve().parents[1]; os.chdir(P); sys.path.insert(0, "edit")
import build as Bd
for h in sys.argv[1:]:
    raw = f"out/COM473V2_{h}.mp4"; fin = f"out/COM473V2_{h}_final.mp4"
    m = subprocess.run(["ffmpeg", "-hide_banner", "-i", raw, "-af", "loudnorm=I=-15:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
    L = json.loads(re.findall(r"\{[^{}]*\}", m)[-1])
    af = f"loudnorm=I=-15:TP=-1.5:LRA=11:measured_I={L['input_i']}:measured_TP={L['input_tp']}:measured_LRA={L['input_lra']}:measured_thresh={L['input_thresh']}:offset={L['target_offset']}:linear=true"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-c:v", "copy", "-af", af, "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", fin], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", fin, "-vf", "scale=540:960", "-c:v", "libx264", "-crf", "24", "-preset", "medium", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", f"out/COM473V2_{h}_preview540.mp4"], check=True)
    tl = Bd.timeline(h); sh = Bd.shots(h, tl)
    with open(f"out/COM473V2_{h}_asset_sources.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["shot", "start", "dur", "source", "origin", "licence"])
        for k, t, d, spec, vo in Bd.table(h, tl, sh):
            org = "engine title card" if spec[0] == "card" else ("AI generated (Kie: Veo 3.1 Lite / Wan 2.6 Flash from a Nano Banana 2 keyframe)" if spec[0] == "v" else "AI generated still (Kie Nano Banana 2)")
            w.writerow([k, f"{t:.2f}", f"{d:.2f}", spec[1] if spec[0] != "card" else f"Step {spec[1]}", org, "owned"])
        w.writerow(["audio", "0.00", f"{tl['total']:.2f}", f"{tl['hook_file']} + {tl['body_file']}", "AI generated song (Kie Suno V6), lyrics = the brief's script", "owned"])
    os.remove(raw); print("mastered", fin)
