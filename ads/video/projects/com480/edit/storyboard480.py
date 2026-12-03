"""Preview A (storyboard): every shot's keyframe held for its sung duration with its lyric line under it, over the song.  python edit/storyboard480.py -> out/COM480_H1_v2_storyboard.mp4"""
import json, subprocess, sys, textwrap
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(Path(__file__).resolve().parent))
import edl480v2 as D
P = D.P; B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
L = {r["id"]: r["text"] for r in json.load(open(P / "edit" / "lyrics.json"))["body"]}
sh = D.shots(); tmp = P / "build" / "sb"; tmp.mkdir(parents=True, exist_ok=True); lst = []
for n, s in enumerate(sh):
    c = Image.new("RGB", (1080, 1920), (18, 18, 20)); k = P / "gen3" / f"K_{s['_clip']}.png"
    if k.exists(): c.paste(Image.open(k).convert("RGB").resize((864, 1536), Image.LANCZOS), (108, 24))
    d = ImageDraw.Draw(c); d.text((108, 1580), f"{s['sec']} · shot {s['_clip']} · {n + 1}/{len(sh)}", font=ImageFont.truetype(R, 30), fill=(150, 150, 160))
    y = 1628
    for ln in textwrap.wrap(L[s["sec"]], 38)[:3]: d.text((108, y), ln, font=ImageFont.truetype(B, 44), fill=(255, 255, 255)); y += 56
    f = tmp / f"{n:03d}.png"; c.save(f); nxt = sh[n + 1]["_t"] if n + 1 < len(sh) else s["_t"] + s["_d"]
    t0 = 0 if n == 0 else s["_t"]; lst += [f"file '{f}'", f"duration {nxt - t0:.3f}"]
lst.append(f"file '{f}'"); (tmp / "list.txt").write_text("\n".join(lst))
out = P / "out" / "COM480_H1_v2_storyboard.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(tmp / "list.txt"), "-i", str(P / "song" / "H1.wav"), "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-crf", "20", "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", str(out)], check=True)
print("wrote", out)
