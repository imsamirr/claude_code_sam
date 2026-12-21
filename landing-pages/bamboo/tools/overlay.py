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
    """Heading on top, the stack a little smaller in the middle, the four callouts in one column below, all big
    enough to read on a phone (the gallery is ~360px wide there: 88px type here is ~15px on screen)."""
    W = im.width
    out = im.copy()
    top, bot = 430, 1700                          # the stack and its shadow
    body = im.crop((0, top, W, bot))
    k = 0.86
    body = body.resize((int(W * k), int((bot - top) * k)), Image.LANCZOS)
    feather = Image.new('L', body.size, 0)
    ImageDraw.Draw(feather).rectangle([60, 40, body.width - 60, body.height - 40], fill=255)
    feather = feather.filter(ImageFilter.GaussianBlur(30))
    bgfill = Image.new('RGBA', im.size, im.getpixel((8, 8)))       # plain backdrop the stack sits on
    out = Image.alpha_composite(bgfill, Image.new('RGBA', im.size, (0, 0, 0, 0)))
    out.paste(body, ((W - body.width) // 2, 290), feather)
    d = ImageDraw.Draw(out)
    c = COPY['folded']
    hf = F('Fraunces-Regular.ttf', 150)
    l, t, r, b = d.textbbox((0, 0), c['heading'], font=hf)
    d.text(((W - (r - l)) // 2 - l, 110 - t), c['heading'], font=hf, fill=INK)
    cf = F('Outfit-Medium.ttf', 88)
    widths = [d.textbbox((0, 0), txt, font=cf)[2] - d.textbbox((0, 0), txt, font=cf)[0] for txt in c['callouts']]
    x = (W - (max(widths) + 108)) // 2
    y0, step = 1430, 132
    for i, txt in enumerate(c['callouts']):
        y = y0 + i * step
        l, t, r, b = d.textbbox((0, 0), txt, font=cf)
        check(d, x + 38, y + (b - t) // 2, 38)
        d.text((x + 108 - l, y - t), txt, font=cf, fill=INK)
    return out

def chips(im, kind):
    out = im.convert('RGBA'); c = COPY[kind]
    cf = F('Outfit-Medium.ttf', 92); tf = F('Fraunces-Regular.ttf', 128)
    y = 110
    for txt in c['callouts']:
        y += chip(out, (100, y), txt, cf, pad=(48, 28), dot=True) + 28
    l, t, r, b = ImageDraw.Draw(out).textbbox((0, 0), c['label'], font=tf)
    chip(out, (100, out.height - 100 - (b - t) - 2 * 36), c['label'], tf, pad=(60, 36), radius=32)
    return out

if __name__ == '__main__':
    kind, src, dst = sys.argv[1:4]
    im = Image.open(src).convert('RGBA')
    out = folded(im) if kind == 'folded' else chips(im, kind)
    out.convert('RGB').save(dst, quality=90, optimize=True, progressive=True)
