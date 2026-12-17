"""Finish a build.py render: two-pass loudnorm to -15 LUFS / -1.5 dBTP -> out/COM527_<H>_final.mp4, 540p preview, asset/licence sheet.
    python edit/finish.py H1 [H2 H3]   (expects out/COM527_<H>_raw.mp4 and build/<H>_shots.json from build.py render)"""
import csv, json, re, subprocess, sys
from pathlib import Path
P = Path(__file__).resolve().parent.parent; OUT = P / "out"
def origin(src):
    if src.startswith("DOC:"): return "Actor take (Drive New Content/2025/Female Actor #6, Debra) re-mouthed with Kie volcengine lip-sync", "owned actor footage"
    if src == "END": return "User's end card CW_Endcard_2.mp4", "owned"
    if src == "STICK": return "Offer sticker over blurred library shot", "owned"
    if "s_run" in src or "run" in src or "hosp" in src: return "Kie nano-banana-2 still", "owned (generated)"
    if "home_sale" in src or "product_hsa" in src: return "Live site capture 2026-12-16 (comfortorthowear.com)", "owned"
    if "calendar" in src: return "Drawn calendar graphic", "owned"
    return "ComfortWear Drive library", "owned"
def run(h):
    raw, fin = OUT / f"COM527_{h}_raw.mp4", OUT / f"COM527_{h}_final.mp4"
    m = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(raw), "-af", "loudnorm=I=-15:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
    L = json.loads(re.findall(r"\{[^{}]*\}", m)[-1])
    ln = f"loudnorm=I=-15:TP=-1.5:LRA=11:measured_I={L['input_i']}:measured_TP={L['input_tp']}:measured_LRA={L['input_lra']}:measured_thresh={L['input_thresh']}:offset={L['target_offset']}:linear=true"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-c:v", "copy", "-af", ln, "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(fin)], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(fin), "-vf", "scale=540:960", "-c:v", "libx264", "-crf", "24", "-preset", "veryfast", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(OUT / f"COM527_{h}_preview540.mp4")], check=True)
    shots = json.load(open(P / "build" / f"{h}_shots.json"))
    with open(OUT / f"COM527_{h}_asset_sources.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["#", "start_s", "dur_s", "cue", "file", "source_type", "rights"])
        for i, s in enumerate(shots, 1): w.writerow([i, s["t"], s["d"], s["anchor"], s["src"], *origin(s["src"])])
    raw.unlink(); print(h, "->", fin.name)
if __name__ == "__main__":
    for h in sys.argv[1:] or ["H1", "H2", "H3"]: run(h)
