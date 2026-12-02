"""Inanimate scenes (type "s" in scenes469.py) become 8 s clips with a slow, smooth push-in: python edit/stills.py -> gen2/V_<id>.mp4 (1080x1920, 30 fps)"""
import subprocess
from pathlib import Path
from scenes469 import CLIPS
G = Path(__file__).resolve().parent.parent / "gen2"
for i, t, *_ in CLIPS:
    if t != "s": continue
    z = "1.0+0.07*on/240"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", str(G / f"K_{i}.png"), "-vf",
                    f"scale=2160:3840:flags=lanczos,zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih*0.42-(ih/zoom*0.42)':d=240:s=1080x1920:fps=30,format=yuv420p",
                    "-t", "8", "-c:v", "libx264", "-crf", "14", "-preset", "medium", str(G / f"V_{i}.mp4")], check=True); print("still ->", f"V_{i}.mp4")
