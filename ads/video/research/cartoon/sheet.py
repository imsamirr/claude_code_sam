"""Contact sheets with timestamps.
    python sheet.py <video> <outprefix> [fps=1] [start=0] [dur=all] [cols=8] [rows=5] [w=160]"""
import subprocess, sys, os
v, pre = sys.argv[1], sys.argv[2]
fps = float(sys.argv[3]) if len(sys.argv) > 3 else 1
st = float(sys.argv[4]) if len(sys.argv) > 4 else 0
du = sys.argv[5] if len(sys.argv) > 5 else None
cols = int(sys.argv[6]) if len(sys.argv) > 6 else 8
rows = int(sys.argv[7]) if len(sys.argv) > 7 else 5
w = int(sys.argv[8]) if len(sys.argv) > 8 else 160
vf = (f"fps={fps},scale={w}:-2,drawtext=text='%{{eif\\:t*{1/fps}+{st}\\:d}}.%{{eif\\:mod(t*{1/fps}*10+{st*10}\\,10)\\:d}}':x=3:y=3:fontsize=14:fontcolor=yellow:box=1:boxcolor=black@0.6,"
      f"tile={cols}x{rows}:padding=2:color=white")
args = ["ffmpeg", "-v", "error", "-y", "-ss", str(st), "-i", v] + (["-t", du] if du else []) + ["-vf", vf, "-q:v", "4", f"{pre}_%02d.jpg"]
subprocess.run(args, check=True)
