"""Preview (a): the storyboard. One keyframe per shot in cut order with the words it covers under it -> build/storyboard_<H>.mp4 (2 s a frame) + build/qa/storyboard_<H>_<n>.jpg sheets.
    python edit/tools/storyboard.py H1 [H2 H3]"""
import json, subprocess, sys, textwrap
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
P = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(P / "edit"))
import edl485 as D
F1 = ImageFont.truetype(str(P.parents[1] / "fonts" / "Montserrat-800.ttf"), 30); F2 = ImageFont.truetype(str(P.parents[1] / "fonts" / "Montserrat-600.ttf"), 20)
for h in sys.argv[1:] or ["H1"]:
    W = json.load(open(P / "tl" / f"{h}_words.json")); sh = D.shots(h); tmp = P / "build" / f"sb_{h}"; tmp.mkdir(parents=True, exist_ok=True); frames = []
    for k, s in enumerate(sh):
        ws = W[s["sec"]]; t0 = s["_t"]; t1 = sh[k + 1]["_t"] if k + 1 < len(sh) else 1e9
        txt = " ".join(w["w"] for w in ws if t0 - 0.02 <= w["s"] < t1 - 0.02) or ("(end card)" if s["_clip"] == "e_card" else "")
        im = Image.open(P / "gen2" / f"K_{s['_clip']}.png").convert("RGB").resize((720, 1280)); d = ImageDraw.Draw(im, "RGBA")
        lines = textwrap.wrap(txt, 34); bh = 46 * len(lines) + 70; d.rectangle((0, 1280 - bh, 720, 1280), fill=(0, 0, 0, 190))
        d.text((24, 1280 - bh + 12), f"{k + 1:02d} · {s['sec']} · {s['_clip']} · {s['_d']:.1f}s", font=F2, fill=(255, 220, 90))
        for i, l in enumerate(lines): d.text((24, 1280 - bh + 46 + 46 * i), l, font=F1, fill="white")
        f = tmp / f"{k:03d}.jpg"; im.save(f, quality=88); frames.append(f)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "0.5", "-i", str(tmp / "%03d.jpg"), "-vf", "fps=10,format=yuv420p", "-c:v", "libx264", "-crf", "24", str(P / "build" / f"storyboard_{h}.mp4")], check=True)
    for n in range(0, len(frames), 24):
        S = Image.new("RGB", (240 * 8, 427 * 3), "white")
        for i, f in enumerate(frames[n:n + 24]): S.paste(Image.open(f).resize((240, 427)), ((i % 8) * 240, (i // 8) * 427))
        S.save(P / "build" / "qa" / f"storyboard_{h}_{n // 24}.jpg", quality=85)
    print(h, len(frames), "frames")
