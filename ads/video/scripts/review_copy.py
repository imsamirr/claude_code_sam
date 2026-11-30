"""Make the review-platform copy of a finished cut (432x768, two-pass, <=13.2 MB so it fits the artifact asset limit).
    python ads/video/scripts/review_copy.py <final_or_preview.mp4> <AD-ID e.g. COM369-H1-v2>
-> ads/video/review/media/<AD-ID>.mp4. Then upload it with the Artifact tool (url = review platform, asset: true,
file_paths = [that file]) and write the ads/<AD-ID> row with ArtifactData (see the dr-video-editing skill, review_platform.md)."""
import subprocess, sys, os
from pathlib import Path
src, ad = os.path.abspath(sys.argv[1]), sys.argv[2]
out = Path(__file__).resolve().parents[1] / "review" / "media" / f"{ad}.mp4"; out.parent.mkdir(parents=True, exist_ok=True)
d = float(subprocess.run(["ffprobe", "-v", "quiet", "-show_entries", "format=duration", "-of", "csv=p=0", src], capture_output=True, text=True).stdout)
vb = int(13.2 * 8 * 1024 / d - 56)
os.chdir(out.parent)
base = ["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", "scale=432:768", "-c:v", "libx264", "-preset", "slow", "-b:v", f"{vb}k"]
subprocess.run(base + ["-pass", "1", "-an", "-f", "mp4", os.devnull], check=True)
subprocess.run(base + ["-pass", "2", "-c:a", "aac", "-b:a", "48k", "-ac", "1", "-movflags", "+faststart", str(out)], check=True)
for f in Path(".").glob("ffmpeg2pass*"): f.unlink()
print(out, f"{out.stat().st_size / 1e6:.1f} MB", f"{d:.1f}s")
