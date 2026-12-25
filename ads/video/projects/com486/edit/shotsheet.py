"""One frame per shot of a rendered cut, with its caption and graphics, 4:5 guide lines drawn (checks 5, 9, 15).  python edit/shotsheet.py H1 [file] [frac] -> build/shots_<H>_N.jpg"""
import sys, subprocess
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parent))
import engine4 as E, edl4
h = sys.argv[1]; f = sys.argv[2] if len(sys.argv) > 2 else str(E.P / "out" / f"COM486_{h}_preview.mp4"); frac = float(sys.argv[3]) if len(sys.argv) > 3 else 0.5
audio, words, off, total = E.timeline_audio(h); shots = E.build([dict(x) for x in edl4.shots(h)], words, total)
CW, CH, COLS, ROWS = 240, 427, 8, 3
for p in range(0, len(shots), COLS * ROWS):
    S = Image.new("RGB", (CW * COLS, (CH + 16) * ROWS), (20, 20, 20)); d = ImageDraw.Draw(S)
    for k, s in enumerate(shots[p:p + COLS * ROWS]):
        t = s["t0"] + s["n"] / E.FPS * frac; x, y = (k % COLS) * CW, (k // COLS) * (CH + 16)
        r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", f, "-frames:v", "1", "-vf", f"scale={CW}:{CH}", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
        import io; S.paste(Image.open(io.BytesIO(r)), (x, y))
        for gy in (285, 1635): d.line((x, y + gy * CH / 1920, x + CW, y + gy * CH / 1920), fill=(255, 255, 0))
        d.text((x + 3, y + CH + 2), f"{s['t0']:.1f}s {s['_clip']} {s['n'] / E.FPS:.1f}", fill=(255, 255, 0))
    S.save(E.P / "build" / f"shots_{h}_{p // (COLS * ROWS)}.jpg", quality=80)
print(len(shots), "shots")
