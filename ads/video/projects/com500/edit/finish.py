"""Finish a build.py render: two-pass loudnorm to -15 LUFS / -1.5 dBTP -> out/COM500_<H>_final.mp4, 540p preview, asset/licence sheet.
    python edit/finish.py H1 [H2 H3]   (expects out/COM500_<H>_raw.mp4 and build/<H>_shots.json from build.py render)"""
import csv, json, re, subprocess, sys
from pathlib import Path
P = Path(__file__).resolve().parent.parent; OUT = P / "out"
def origin(src):
    if src.startswith("DOC:"): return "Base ad podiatrist (DISNEY4 kling avatar render of her) re-mouthed with Kie volcengine lip-sync", "owned (generated)"
    if src.startswith("ANIM:"): return "Base ad 2D animation (OCTWK4_VID4 source) + keyed podiatrist", "owned"
    if "SOURCE" in src: return "Base ad frame (OCTWK4_VID4 source, caption cropped out)", "owned"
    if src.startswith("tiktok/"): return "TikTok creator clip (see edit/tiktok_sources.tsv)", "creator content: licence needed before launch"
    if src.startswith("stock/"): return "Mixkit free stock (mixkit.co licence)", "free licence"
    if "colorways" in src: return "Live-site product photos (comfortorthowear.com, 2026-12-17)", "owned"
    return "ComfortWear Drive library", "owned"
def run(h):
    raw, fin = OUT / f"COM500_{h}_v2_raw.mp4", OUT / f"COM500_{h}_v2_final.mp4"
    m = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(raw), "-af", "loudnorm=I=-15:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
    L = json.loads(re.findall(r"\{[^{}]*\}", m)[-1])
    ln = f"loudnorm=I=-15:TP=-1.5:LRA=11:measured_I={L['input_i']}:measured_TP={L['input_tp']}:measured_LRA={L['input_lra']}:measured_thresh={L['input_thresh']}:offset={L['target_offset']}:linear=true"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-c:v", "copy", "-af", ln, "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(fin)], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(fin), "-vf", "scale=540:960", "-c:v", "libx264", "-crf", "24", "-preset", "veryfast", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(OUT / f"COM500_{h}_v2_preview540.mp4")], check=True)
    shots = json.load(open(P / "build" / f"{h}_shots.json"))
    with open(OUT / f"COM500_{h}_v2_asset_sources.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["#", "start_s", "dur_s", "cue", "file", "source_type", "rights"])
        for i, s in enumerate(shots, 1): w.writerow([i, s["t"], s["d"], s["anchor"], s["src"], *origin(s["src"])])
    raw.unlink(); print(h, "->", fin.name)
if __name__ == "__main__":
    for h in sys.argv[1:] or ["H1", "H2", "H3"]: run(h)
