"""Put StefanBrain's callout text on the recoloured gallery images (2048x2048).
usage: overlay.py KIND IN.jpg OUT.jpg   (KIND: folded | closeup | fitted | pillow | fitted2 | pet | included; text from copy/callouts.json)"""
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

def tw(d, txt, f):
    l, t, r, b = d.textbbox((0, 0), txt, font=f); return r - l, l, t, b - t

def pointer(base, a, b):
    """Leader line from a to b with a ringed dot at b; a white under-stroke keeps it visible on dark sheets."""
    d = ImageDraw.Draw(base)
    d.line([a, b], fill=(255, 255, 255), width=10)
    d.line([a, b], fill=INK, width=5)
    x, y = b
    d.ellipse([x - 22, y - 22, x + 22, y + 22], fill=(255, 255, 255))
    d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=INK)

def icon(d, cx, cy, r, kind):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=INK)
    W, w = (255, 255, 255), 7
    if kind == 0:                                   # depth: double arrow
        d.line([(cx, cy - r * .55), (cx, cy + r * .55)], fill=W, width=w)
        for s in (-1, 1):
            y = cy + s * r * .55
            d.line([(cx - r * .25, y - s * r * .25), (cx, y), (cx + r * .25, y - s * r * .25)], fill=W, width=w, joint='curve')
    elif kind == 1:                                 # elastic: zigzag
        pts = [(cx - r * .6 + i * r * .2, cy + (r * .22 if i % 2 else -r * .22)) for i in range(7)]
        d.line(pts, fill=W, width=w, joint='curve')
    else:                                           # cool: snowflake
        import math
        for k in range(3):
            a = math.pi * k / 3
            dx, dy = math.cos(a) * r * .6, math.sin(a) * r * .6
            d.line([(cx - dx, cy - dy), (cx + dx, cy + dy)], fill=W, width=w)

def fitted2(im):
    """Underside corner on the right, three icon + title + subline callouts on the left with leaders to the sheet."""
    W = im.width; k = .75; ox = oy = W - int(W * k)
    bg = im.getpixel((30, 30))
    out = Image.new('RGBA', im.size, bg)
    ph = im.resize((int(W * k), int(W * k)), Image.LANCZOS)
    fe = Image.new('L', ph.size, 0)
    ImageDraw.Draw(fe).rectangle([60, 60, ph.width + 200, ph.height + 200], fill=255)
    out.paste(ph, (ox, oy), fe.filter(ImageFilter.GaussianBlur(28)))
    d = ImageDraw.Draw(out)
    tf, sf = F('Outfit-SemiBold.ttf', 74), F('Outfit-Medium.ttf', 55)
    dots = [(1088, 838), (1510, 1203), (1088, 1702)]
    x0, r = 80, 52
    for i, (title, sub) in enumerate(COPY['fitted2']['callouts']):
        cy = dots[i][1]
        icon(d, x0 + r, cy, r, i)
        w1, l1, t1, h1 = tw(d, title, tf); w2, l2, t2, h2 = tw(d, sub, sf)
        tx = x0 + 2 * r + 30; top = cy - (h1 + 18 + h2) // 2
        d.text((tx - l1, top - t1), title, font=tf, fill=INK)
        d.text((tx - l2, top + h1 + 18 - t2), sub, font=sf, fill=(70, 70, 70))
        pointer(out, (max(tx + w1, tx + w2) + 30, cy), dots[i]); d = ImageDraw.Draw(out)
    return out

def pet(im):
    """Dog-on-the-bed photo: heading and three dot chips on the plain wall above the headboard."""
    out = im.convert('RGBA'); c = COPY['pet']; d = ImageDraw.Draw(out)
    cx = 1100
    hf = F('Fraunces-Regular.ttf', 132)
    w, l, t, h = tw(d, c['heading'], hf)
    d.text((cx - w // 2 - l, 120 - t), c['heading'], font=hf, fill=INK)
    cf = F('Outfit-Medium.ttf', 76)
    ws = [tw(d, x, cf)[0] for x in c['callouts']]
    bw = max(ws) + int(tw(d, 'X', cf)[3] * 1.15) + 2 * 44
    y = 320
    for txt in c['callouts']:
        y += chip(out, (cx - bw // 2, y), txt, cf, pad=(44, 24), dot=True) + 22
    return out

def included(im):
    """What's in the box: heading top-left, the folded stack on the right running off the edge, leader labels to
    each layer on the left, size notes along the bottom."""
    W = im.width; bg = im.getpixel((30, 30))
    out = Image.new('RGBA', im.size, bg)
    box = (100, 420, 1960, 1760); k = .95
    st = im.crop(box); st = st.resize((int(st.width * k), int(st.height * k)), Image.LANCZOS)
    fe = Image.new('L', st.size, 0)
    ImageDraw.Draw(fe).rectangle([40, 40, st.width - 40, st.height - 40], fill=255)
    out.paste(st, (640, 520), fe.filter(ImageFilter.GaussianBlur(24)))
    d = ImageDraw.Draw(out); c = COPY['included']
    hf = F('Fraunces-Regular.ttf', 150)
    w, l, t, h = tw(d, c['heading'], hf)
    d.text((110 - l, 150 - t), c['heading'], font=hf, fill=INK)
    lf = F('Outfit-SemiBold.ttf', 76)
    dots = [(1010, 760), (720, 1021), (710, 1434)]
    for txt, dot in zip(c['labels'], dots):
        w, l, t, h = tw(d, txt, lf)
        d.text((110 - l, dot[1] - h // 2 - t), txt, font=lf, fill=INK)
        pointer(out, (110 + w + 28, dot[1]), dot); d = ImageDraw.Draw(out)
    nf = F('Outfit-Medium.ttf', 52)
    for i, txt in enumerate(c['notes']):
        w, l, t, h = tw(d, txt, nf)
        d.text((110 - l, 1850 + i * 80 - t), txt, font=nf, fill=(70, 70, 70))
    return out

if __name__ == '__main__':
    kind, src, dst = sys.argv[1:4]
    im = Image.open(src).convert('RGBA')
    out = {'folded': folded, 'fitted2': fitted2, 'pet': pet, 'included': included}.get(kind, lambda i: chips(i, kind))(im)
    out.convert('RGB').save(dst, quality=90, optimize=True, progressive=True)
