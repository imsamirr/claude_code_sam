"""Stills -> 6 s 1080x1920 clips with a slow push-in; price tag drawn on the running shoe (digits, our text, not generated)."""
import subprocess
from PIL import Image, ImageDraw, ImageFont
F = "../../fonts/Montserrat-900.ttf"
def tag(src, out, text):
    im = Image.open(src).convert("RGB").resize((1080, 1935)).crop((0, 0, 1080, 1920)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(F, 120); w = d.textlength(text, font=f)
    x0, y0 = 600, 560; d.line((470, 1020, x0 + 40, y0 + 80), fill=(90, 90, 90), width=5)      # string from the shoe collar
    d.rounded_rectangle((x0, y0, x0 + w + 80, y0 + 190), 26, fill=(250, 246, 235), outline=(120, 110, 90), width=4)
    d.ellipse((x0 + 22, y0 + 72, x0 + 52, y0 + 102), fill=(90, 90, 90)); d.text((x0 + 62, y0 + 26), text, font=f, fill=(20, 20, 20)); im.save(out)
def clip(png, out, dur=6.0, z=1.08):
    n = int(dur * 30)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", png, "-vf",
        f"scale=1080:1920,zoompan=z='1+{z - 1}*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1920:fps=30", "-frames:v", str(n), "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", out], check=True)
tag("gen/stills/s_run.png", "gen/stills/s_run_tag.png", "$165")
for a, b in [("gen/stills/s_run.png", "gen/stills/run.mp4"), ("gen/stills/s_run_tag.png", "gen/stills/run_tag.mp4"), ("gen/stills/s_hosp.png", "gen/stills/hosp.mp4"),
             ("gen/site/card_home_sale.png", "gen/stills/home_sale.mp4"), ("gen/site/card_product_hsa.png", "gen/stills/product_hsa.mp4")]:
    clip(a, b); print(b)
