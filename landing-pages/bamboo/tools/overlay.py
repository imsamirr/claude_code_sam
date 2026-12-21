"""Put StefanBrain's callout text on the recoloured gallery images (2048x2048).
usage: overlay.py KIND IN.jpg OUT.jpg   (KIND: folded | closeup | fitted | pillow; text from copy/callouts.json)"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
F = lambda n, s: ImageFont.truetype(os.path.join(HERE, 'fonts', n), s)
INK, DOT = (18, 18, 18), (169, 158, 144)
COPY = json.load(open(os.path.join(HERE, '..', 'copy', 'callouts.json')))

def chip(base, xy, text, font, pad=(40, 22), dot=False, radius=None):
    d = ImageDraw.Draw(base)
    x, y = xy
    l, t, r, b = d.textbbox((0, 0), text, font=font)
    tw, th = r - l, b - t
    dw = int(th * 0.55) if dot else 0
    gap = int(th * 0.6) if dot else 0
    w, h = tw + dw + gap + 2 * pad[0], th + 2 * pad[1]
    sh = Image.new('RGBA', base.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([x, y + 6, x + w, y + h + 6], radius=radius if radius is not None else h // 2, fill=(0, 0, 0, 46))
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    layer = Image.new('RGBA', base.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle([x, y, x + w, y + h], radius=radius if radius is not None else h // 2, fill=(255, 255, 255, 232))
    base.alpha_composite(layer)
    d = ImageDraw.Draw(base)
    if dot:
        cy = y + h // 2
        d.ellipse([x + pad[0], cy - dw // 2, x + pad[0] + dw, cy + dw // 2], fill=DOT)
    d.text((x + pad[0] + dw + gap - l, y + pad[1] - t), text, font=font, fill=INK)
    return h

def check(d, cx, cy, r):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=INK)
    w = max(4, r // 5)
    d.line([(cx - r * .45, cy + r * .02), (cx - r * .1, cy + r * .38), (cx + r * .5, cy - r * .35)], fill=(255, 255, 255), width=w, joint='curve')

def folded(im):
    W = im.width
    shift = 170                                  # lift the stack to make room for the callouts
    body = im.crop((0, shift, W, W)); fill = ImageOps.flip(im.crop((0, W - shift, W, W)))
    out = Image.new('RGBA', im.size); out.paste(body, (0, 0)); out.paste(fill, (0, W - shift))
    d = ImageDraw.Draw(out)
    c = COPY['folded']
    hf = F('Fraunces-Regular.ttf', 132)
    l, t, r, b = d.textbbox((0, 0), c['heading'], font=hf)
    d.text(((W - (r - l)) // 2 - l, 120 - t), c['heading'], font=hf, fill=INK)
    cf = F('Outfit-Medium.ttf', 66)
    cols, rows = [130, 1080], [1590, 1790]
    for i, txt in enumerate(c['callouts']):
        x, y = cols[i % 2], rows[i // 2]
        l, t, r, b = d.textbbox((0, 0), txt, font=cf)
        check(d, x + 32, y + (b - t) // 2, 32)
        d.text((x + 88 - l, y - t), txt, font=cf, fill=INK)
    return out

def chips(im, kind):
    out = im.convert('RGBA'); c = COPY[kind]
    cf = F('Outfit-Medium.ttf', 68); tf = F('Fraunces-Regular.ttf', 104)
    y = 120
    for txt in c['callouts']:
        y += chip(out, (110, y), txt, cf, dot=True) + 26
    l, t, r, b = ImageDraw.Draw(out).textbbox((0, 0), c['label'], font=tf)
    chip(out, (110, out.height - 110 - (b - t) - 2 * 30), c['label'], tf, pad=(52, 30), radius=28)
    return out

if __name__ == '__main__':
    kind, src, dst = sys.argv[1:4]
    im = Image.open(src).convert('RGBA')
    out = folded(im) if kind == 'folded' else chips(im, kind)
    out.convert('RGB').save(dst, quality=90, optimize=True, progressive=True)
