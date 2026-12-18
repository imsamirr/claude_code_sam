"""Finish a rendered COM563 cut: loudnorm to -15 LUFS, 540p review copy, SRT, per-shot asset/licence sheet.
    python edit/deliver.py H1 [H2 H3]       (expects out/COM369_<h>.mp4 from engine4.py)"""
import csv, subprocess, sys
from pathlib import Path
import engine4 as E, edl4

OUT = E.P / "out"
SRC = {}
for tsv in (E.P / "tiktok" / "sources.tsv", *(E.P.parent / p / "tiktok" / "sources.tsv" for p in ("com458", "com459", "com429", "com369"))):
    if not tsv.exists(): continue
    for row in csv.reader(open(tsv), delimiter="\t"):
        if len(row) >= 6: SRC.setdefault(f"{row[1]}_{row[2]}", (row[1], row[5]))

for r in csv.DictReader(open(E.P / "reference" / "COM483_H2_asset_sources.csv")):      # COM563: creators/urls from COM483's sheet
    if "tiktok/" in r["file"]: SRC.setdefault(Path(r["file"]).stem, (r["creator"].lstrip("@"), r["url"]))

def ts(t):
    h, r = divmod(t, 3600); m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{s:06.3f}".replace(".", ",")

def origin(src):
    if "tiktok/" in src:
        stem = Path(src).stem; c, u = SRC.get(stem, ("?", "?"))
        note = " | real doctor: faceless use only" if "doc_olga" in src or "flamingo_foot" in src else ""
        return "TikTok UGC", "@" + c, u, "NEEDS CREATOR LICENCE before launch" + note
    if src.startswith("gen/doc"): return "AI avatar (COM483 kling render) re-mouthed in Spanish (Kie volcengine lip-sync)", "", "", "owned"
    if src.startswith("gen/"): return "AI generated scene (Kie nano-banana-pro keyframe + Veo 3.1 Lite)", "", "", "owned"
    if "Youtube/Tiktok Content/generated_video" in src or "Tiktok Content/hf_" in src: return "AI generated scene from the Drive library (earlier Disney ads)", "", "", "owned"
    if "Youtube/Tiktok Content" in src: return "Creator content saved in the Drive library (TikTok)", "", "tiktok video id " + "".join(c for c in Path(src).stem if c.isdigit())[:19], "NEEDS CREATOR LICENCE before launch"
    if src.startswith("stock/"): return "Mixkit stock (free licence)", "", "https://mixkit.co/free-stock-video/" + Path(src).stem + "/", "Mixkit Stock Video Free License"
    return "ComfortWear Drive library", "", "", "owned"

def run(h):
    raw = OUT / f"{E.CODE}_{h}.mp4"; fin = OUT / f"{E.CODE}_{h}_final.mp4"
    import json as _j, re as _re   # two-pass loudnorm so it actually lands on -15 LUFS
    m = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(raw), "-af", "loudnorm=I=-15:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
    L = _j.loads(_re.findall(r"\{[^{}]*\}", m)[-1])
    ln = f"loudnorm=I=-15:TP=-1.5:LRA=11:measured_I={L['input_i']}:measured_TP={L['input_tp']}:measured_LRA={L['input_lra']}:measured_thresh={L['input_thresh']}:offset={L['target_offset']}:linear=true"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-c:v", "copy", "-af", ln, "-ar", "48000",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(fin)], check=True)
    raw.unlink()                                  # disk is tight: keep only the loudness-normalised master
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(fin), "-vf", "scale=540:960", "-c:v", "libx264", "-crf", "24", "-preset", "veryfast",
                    "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(OUT / f"{E.CODE}_{h}_preview540.mp4")], check=True)
    audio, words, off, total = E.timeline_audio(h)
    secs = [h] + E.BODY_SECS
    with open(OUT / f"{E.CODE}_{h}.srt", "w") as f:
        for i, c in enumerate(E.caption_chunks(words, secs), 1): f.write(f"{i}\n{ts(c['s'])} --> {ts(c['e'])}\n{c['text']}\n\n")
    shots = E.build([dict(x) for x in edl4.HOOKS[h] + edl4.BODY], words, total)
    with open(OUT / f"{E.CODE}_{h}_asset_sources.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["#", "start_s", "dur_s", "section", "vo_cue", "source_type", "file", "in_s", "creator", "url", "rights"])
        for s in shots:
            typ, cr, url, rights = origin(s["src"])
            w.writerow([s["i"] + 1, f"{s['t0']:.2f}", f"{s['n'] / E.FPS:.2f}", s["sec"], s.get("w"), typ, s["src"], s.get("ss", 0), cr, url, rights])
    print(h, "->", fin.name, f"{total:.1f}s", len(shots), "shots")

if __name__ == "__main__":
    for h in sys.argv[1:] or ["H1", "H2", "H3"]: run(h)
