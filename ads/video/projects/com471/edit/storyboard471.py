"""Preview A (storyboard): every shot's keyframe held for its spoken duration over the v3 voiceover, with the words it covers and what it must show underneath.
python edit/storyboard471.py [H1] -> out/COM471_<H>_v3_storyboard.mp4"""
import json, subprocess, sys, textwrap
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(Path(__file__).resolve().parent))
import edl471v3 as D
h = sys.argv[1] if len(sys.argv) > 1 else "H1"
P = D.P; B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
W = json.load(open(P / "tl" / f"{h}_words.json")); SEE = {s[2]: s[7] for s in D.SC.S}
sh = D.shots(h); tmp = P / "build" / "sb"; tmp.mkdir(parents=True, exist_ok=True); lst = []; (P / "out").mkdir(exist_ok=True)
for n, s in enumerate(sh):
    nxt = sh[n + 1]["_t"] if n + 1 < len(sh) else s["_t"] + s["_d"]
    said = " ".join(w["w"] for w in W[s["sec"]] if s["_t"] - 0.01 <= w["s"] < nxt - 0.01)
    c = Image.new("RGB", (1080, 1920), (18, 18, 20)); k = P / "gen3" / f"K_{s['_clip']}.png"
    if k.exists(): c.paste(Image.open(k).convert("RGB").resize((810, 1440), Image.LANCZOS), (135, 20))
    d = ImageDraw.Draw(c); d.text((60, 1476), f"{s['sec']} · shot {s['_clip']} · {n + 1}/{len(sh)} · {s['_d']:.1f} s", font=ImageFont.truetype(R, 28), fill=(150, 150, 160)); y = 1516
    for ln in textwrap.wrap("“" + said + "”", 40)[:3]: d.text((60, y), ln, font=ImageFont.truetype(B, 42), fill=(255, 255, 255)); y += 52
    y += 8
    for ln in textwrap.wrap(SEE[s["_clip"]], 66)[:5]: d.text((60, y), ln, font=ImageFont.truetype(R, 27), fill=(190, 200, 215)); y += 34
    f = tmp / f"{h}_{n:03d}.png"; c.save(f); t0 = 0 if n == 0 else s["_t"]; lst += [f"file '{f}'", f"duration {nxt - t0:.3f}"]
lst.append(f"file '{f}'"); (tmp / f"list_{h}.txt").write_text("\n".join(lst))
out = P / "out" / f"COM471_{h}_v3_storyboard.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(tmp / f"list_{h}.txt"), "-i", str(P / "tl" / f"{h}.wav"), "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-crf", "20", "-c:a", "aac", "-b:a", "128k",
                "-t", f"{sh[-1]['_t'] + sh[-1]['_d']:.2f}", "-movflags", "+faststart", str(out)], check=True)
print("wrote", out)
