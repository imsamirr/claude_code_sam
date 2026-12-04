"""keyframe -> S_<id>.mp4 (3 s, 1080x1920, lanczos) for every 'still' scene; the engine adds the push-in."""
import subprocess, sys, importlib.util
from pathlib import Path
P = Path(__file__).resolve().parents[2]
sp = importlib.util.spec_from_file_location("sc", P / "edit" / "scenes485.py"); sc = importlib.util.module_from_spec(sp); sp.loader.exec_module(sc)
for s in sc.S:
    if s[2] != "still": continue
    k = P / "gen2" / f"K_{s[1]}.png"; o = P / "gen2" / f"S_{s[1]}.mp4"
    if k.exists() and (not o.exists() or o.stat().st_mtime < k.stat().st_mtime):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", "3", "-i", str(k), "-vf", "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,format=yuv420p", "-r", "30", "-c:v", "libx264", "-crf", "12", str(o)], check=True); print("still", o.name)
