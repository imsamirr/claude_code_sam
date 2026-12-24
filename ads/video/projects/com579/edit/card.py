"""Evergreen Spanish end card on the Kie plate (gen/card/plate1.png), 1080x1920, the original card's layout:
headline top (small black line + big red line), red tilted ticket, shoes, round seal bottom-left, shipping badge bottom-right.
Words: the brief's four elements; seal/badge line breaks by StefanBrain (stefanbrain/titles_endcard.md). python edit/card.py -> build/card.png"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math
W, H = 1080, 1920; F = "../../fonts/"
def font(n, s): return ImageFont.truetype(F + n, s)
def build():
    im = Image.open("gen/card/plate1.png").convert("RGB").resize((W, H), Image.LANCZOS); d = ImageDraw.Draw(im)
    RED = (214, 30, 40)
    d.text((W // 2, 250), "HASTA", font=font("Montserrat-800.ttf", 120), fill=(25, 25, 25), anchor="mm")
    d.text((W // 2, 440), "40% OFF", font=font("Montserrat-900.ttf", 215), fill=RED, anchor="mm")
    # ticket
    t = Image.new("RGBA", (640, 190), (0, 0, 0, 0)); td = ImageDraw.Draw(t)
    td.rounded_rectangle((0, 0, 639, 189), 18, fill=RED + (255,))
    for y in range(18, 190, 34): td.ellipse((-12, y - 12, 12, y + 12), fill=(0, 0, 0, 0)); td.ellipse((627, y - 12, 651, y + 12), fill=(0, 0, 0, 0))
    td.text((320, 92), "MENOS DE $60", font=font("Montserrat-800.ttf", 70), fill="white", anchor="mm")
    t = t.rotate(6, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", t.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 90), mask=t.split()[3]); sh = sh.filter(ImageFilter.GaussianBlur(8))
    x, y = W // 2 - t.width // 2, 610; im.paste(sh, (x + 6, y + 10), sh); im.paste(t, (x, y), t)
    # seal
    cx, cy, R = 190, 1700, 130; s = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(s)
    pts = [(cx + (R + (9 if i % 2 else 0)) * math.cos(i * math.pi / 24), cy + (R + (9 if i % 2 else 0)) * math.sin(i * math.pi / 24)) for i in range(48)]
    sd.polygon(pts, fill=(196, 160, 60, 255)); sd.ellipse((cx - R + 12, cy - R + 12, cx + R - 12, cy + R - 12), fill=(246, 226, 150, 255))
    sd.ellipse((cx - R + 22, cy - R + 22, cx + R - 22, cy + R - 22), fill=(28, 110, 52, 255))
    sd.text((cx, cy - 52), "GARANTÍA", font=font("Montserrat-800.ttf", 33), fill="white", anchor="mm")
    sd.text((cx, cy - 14), "DE", font=font("Montserrat-800.ttf", 26), fill=(246, 226, 150), anchor="mm")
    sd.text((cx, cy + 36), "30 DÍAS", font=font("Montserrat-900.ttf", 40), fill="white", anchor="mm")
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh.paste((0, 0, 0, 80), mask=s.split()[3]); sh = sh.filter(ImageFilter.GaussianBlur(7)); im.paste(sh, (4, 8), sh); im.paste(s, (0, 0), s)
    # shipping badge
    d = ImageDraw.Draw(im); bx, by = 890, 1700
    d.text((bx, by - 38), "ENVÍO", font=font("Anton-400.ttf", 92), fill=(20, 20, 20), anchor="mm")
    d.rounded_rectangle((bx - 135, by + 18, bx + 135, by + 92), 8, fill=(20, 20, 20)); d.text((bx, by + 53), "GRATIS", font=font("Montserrat-800.ttf", 52), fill="white", anchor="mm")
    return im
if __name__ == "__main__": build().save("build/card.png"); print("ok")
