"""COM429 v3: 9:16 versions of the owned 16:9 mechanism animations (Drive library, misc/Plantar Fasciitis).
The animation keeps its full height, a 1350 px wide window of it is scaled to 1080x864 and set in the upper part of the
frame over a heavily blurred, stretched copy of itself, so the subtitle band (y ~1320) stays clear of the picture.
    python edit/make_inserts.py        -> gen3/<id>.mp4 (media is not committed; rebuild with this script)"""
import subprocess
from pathlib import Path
P = Path(__file__).resolve().parent.parent
A = P.parent / "sciatica_v1" / "assets" / "misc" / "Plantar Fasciitis"
JOBS = {  # id: (file, start s, length s, x offset of the 1350 px window as a fraction of the spare width[, speed])
 "INS_cradle":  ("Broll Anim 1 render revise 5.mp4", 0.0, 10.5, 0.92, 2.2),   # insole rises under the heel, pressure glow (the source move takes 10 s)
 "INS_fascia":  ("Broll Anim 1 render revise 5.mp4", 17.6, 9.5, 0.75),     # heel settles green on the insole, then the plantar fascia band
 "INS_collapse": ("Copy of Ortho shoe 3D VFX full animation revised final.mp4", 3.6, 7.6, 0.45),   # flat foam slide: arch collapses, red
 "INS_arch":    ("scene revise 4 (1).mp4", 0.0, 5.0, 0.5),                 # arch on the contoured footbed, red to green
 "BUNION_knit": ("Broll Angled  Bunion revise 2.mp4", 0.0, 6.4, 0.5),      # our knit shoe, bunion area red to green
}
def make(k):
    f, ss, t, fx, *sp = JOBS[k]; sp = sp[0] if sp else 1.0; out = P / "gen3" / f"{k}.mp4"; out.parent.mkdir(exist_ok=True)
    vf = (f"setpts=PTS/{sp},fps=30,split[a][b];[a]crop=1350:1080:(iw-1350)*{fx}:0,scale=1080:864[fg];"
          "[b]scale=270:480,gblur=sigma=24,scale=1080:1920,eq=brightness=-0.04[bg];[bg][fg]overlay=0:330,format=yuv420p")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(t), "-i", str(A / f), "-filter_complex", vf, "-an",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "14", str(out)], check=True)
    print("wrote", out)
if __name__ == "__main__":
    for k in JOBS: make(k)
