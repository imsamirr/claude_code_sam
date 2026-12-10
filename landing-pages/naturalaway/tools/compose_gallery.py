"""Lay StefanBrain's on-image copy onto the AI visuals to make the 7 gallery images.

usage: python3 tools/compose_gallery.py   (run from landing-pages/naturalaway)
inputs: gen/v4/*.png (Kie.ai visuals, text-free), copy/r2.json (StefanBrain round 2 + fixes), gen/fonts/Figtree.ttf
outputs: images/na-t1.jpg ... na-t7.jpg (1200x1200)
The words come only from copy/r2.json; this script handles layout.
"""
import json, math, re
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = 1200
G, GD, Y, BG, B2, SKY, INK = '#08673B', '#033E22', '#F9C904', '#EDF9FF', '#C9E8FB', '#3BA9E0', '#0B3D24'
FONT = 'gen/fonts/Figtree.ttf'
C = json.load(open('copy/r2.json'))
SRC = 'gen/v4/'
PICK = json.load(open('gen/v4-pick.json'))  # which take of each visual to use


def font(size, weight=800):
    f = ImageFont.truetype(FONT, size)
    try:
        f.set_variation_by_axes([weight])
    except Exception:
        pass
    return f


def src(name):
    return Image.open(SRC + PICK.get(name, name) + '.png').convert('RGB')


def cover(im, w, h, fy=0.5):
    r = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x = (im.width - w) // 2
    y = int((im.height - h) * fy)
    return im.crop((x, y, x + w, y + h))


def rounded(im, rad):
    m = Image.new('L', im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), rad, fill=255)
    return m


def ctext(d, cx, y, txt, f, fill, **kw):
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, **kw)


def wrap(d, txt, f, maxw):
    lines, cur = [], ''
    for w in txt.split():
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines


def strip_num(t):
    m = re.match(r'^\s*(\d+)\.\s*(.*)$', t)
    return (m.group(1), m.group(2)) if m else (None, t)


def shadow(canvas, box, rad, off=8, blur=18, alpha=50):
    sh = Image.new('RGBA', canvas.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((box[0], box[1] + off, box[2], box[3] + off), rad, fill=(3, 62, 34, alpha))
    canvas.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))


def save(im, n):
    im.convert('RGB').save(f'images/na-t{n}.jpg', quality=88, optimize=True, progressive=True)


# 1 hero, 2 trio: photos only
save(cover(src('t1-hero'), S, S), 1)
save(cover(src('t2-trio'), S, S), 2)

# 3 badge
b = C['img_badge']
im = Image.new('RGBA', (S, S), G)
d = ImageDraw.Draw(im)
blob = Image.new('RGBA', (S, S), (0, 0, 0, 0))
bd = ImageDraw.Draw(blob)
for (x, y, r, col) in [(80, 120, 260, (14, 122, 71, 255)), (1120, 260, 230, (14, 122, 71, 255)), (140, 1080, 300, (3, 62, 34, 255)),
                       (1100, 1050, 260, (59, 169, 224, 70)), (980, 640, 60, (201, 232, 251, 60)), (210, 640, 36, (201, 232, 251, 60)),
                       (1010, 140, 22, (249, 201, 4, 160)), (160, 860, 18, (249, 201, 4, 160))]:
    bd.ellipse((x - r, y - r, x + r, y + r), fill=col)
im.alpha_composite(blob.filter(ImageFilter.GaussianBlur(2)))
d = ImageDraw.Draw(im)
hf = font(92)
lines = wrap(d, b['headline'], hf, 1040)
y = 150 if len(lines) == 1 else 110
for ln in lines:
    ctext(d, S / 2, y, ln, hf, '#FFFFFF')
    y += 104
cx, cy, R = 600, 730, 300
d.ellipse((cx - R + 26, cy - R + 26, cx + R - 26, cy + R - 26), fill=GD)
# circular arrow (white arc with head)
d.arc((cx - R, cy - R, cx + R, cy + R), start=-60, end=200, fill='#FFFFFF', width=34)
a = math.radians(200)
hx, hy = cx + R * math.cos(a), cy + R * math.sin(a)
tang = a + math.pi / 2  # direction of travel at the end of the arc (clockwise in screen space)
p1 = (hx + 62 * math.cos(tang), hy + 62 * math.sin(tang))
p2 = (hx + 46 * math.cos(a), hy + 46 * math.sin(a))
p3 = (hx - 46 * math.cos(a), hy - 46 * math.sin(a))
d.polygon([p1, p2, p3], fill='#FFFFFF')
big = b['ring_big'].split(' ', 1)
f1, f2, f3 = font(250, 900), font(96, 900), font(56, 700)
ctext(d, cx, cy - 250, big[0], f1, Y)
if len(big) > 1:
    ctext(d, cx, cy + 30, big[1], f2, '#FFFFFF')
ctext(d, cx, cy + 140, b['ring_small'], f3, B2)
save(im, 3)

# 4 check: 2x2 photo grid with green caption bars
c = C['img_check']
im = Image.new('RGBA', (S, S), '#FFFFFF')
d = ImageDraw.Draw(im)
tf = font(76, 850)
lines = wrap(d, c['title'], tf, 1100)
y = 40 if len(lines) == 2 else 70
for ln in lines:
    ctext(d, S / 2, y, ln, tf, INK)
    y += 84
top, m, gap = 200, 24, 14
pw = (S - 2 * m - gap) // 2
ph_img = round(pw * 0.75) - 22
bar = 70
for k, n in enumerate(['c1-cut', 'c2-sheet', 'c3-light', 'c4-zoom']):
    x = m + (k % 2) * (pw + gap)
    y = top + (k // 2) * (ph_img + bar + gap)
    tile = Image.new('RGBA', (pw, ph_img + bar), G)
    tile.paste(cover(src(n), pw, ph_img), (0, 0))
    td = ImageDraw.Draw(tile)
    cf = font(34, 750)
    ctext(td, pw / 2, ph_img + 15, c['steps'][k], cf, '#FFFFFF')
    im.paste(tile, (x, y), rounded(tile, 18))
save(im, 4)

# 5 mechanism: 2x2 white cards with numbered captions
mc = C['img_mechanism']
im = Image.new('RGBA', (S, S), '#F2F8FB')
d = ImageDraw.Draw(im)
tf = font(70, 850)
ctext(d, S / 2, 34, mc['title_line1'], tf, INK)
ctext(d, S / 2, 112, mc['title_line2'], tf, G)
top, m, gap = 212, 24, 16
cw = (S - 2 * m - gap) // 2
ch = (S - top - m - gap) // 2
cap = 92
for k, n in enumerate(['m1-lure', 'm2-grip', 'm3-locked', 'm4-visible']):
    x = m + (k % 2) * (cw + gap)
    y = top + (k // 2) * (ch + gap)
    shadow(im, (x, y, x + cw, y + ch), 20, off=4, blur=10, alpha=30)
    card = Image.new('RGBA', (cw, ch), '#FFFFFF')
    card.paste(cover(src(n), cw, ch - cap, fy=0.5), (0, 0))
    cd = ImageDraw.Draw(card)
    num, txt = strip_num(mc['panels'][k])
    cf = font(31, 750)
    lines = wrap(cd, txt, cf, cw - 110)
    ty = ch - cap + (cap - 38 * len(lines)) / 2 - 2
    cd.ellipse((22, ch - cap / 2 - 22, 66, ch - cap / 2 + 22), fill=G)
    if num:
        ctext(cd, 44, ch - cap / 2 - 19, num, font(30, 900), '#FFFFFF')
    for ln in lines:
        cd.text((84, ty), ln, font=cf, fill=INK)
        ty += 38
    im.paste(card, (x, y), rounded(card, 20))
save(im, 5)

# 6 layers: exploded photo + title + 4 callouts on the right
lc = C['img_layers']
im = cover(src('l1-layers'), S, S).convert('RGBA')
d = ImageDraw.Draw(im)
d.text((54, 44), lc['title'], font=font(72, 850), fill=INK)
sl = wrap(d, lc['subline'], font(34, 600), 760)
yy = 132
for ln in sl:
    d.text((56, yy), ln, font=font(34, 600), fill=G)
    yy += 42
d.rounded_rectangle((56, yy + 12, 196, yy + 20), 4, fill=Y)
# anchor points on the layers (fractions of the visual), from top layer down
anchors = PICK.get('l1_anchors', [[0.70, 0.33], [0.62, 0.47], [0.64, 0.57], [0.62, 0.73]])
ys = [330, 520, 710, 900]
icons = ['fabric', 'leaf', 'lock', 'shield']
for k, L in enumerate(lc['layers']):
    ix, iy = 850, ys[k]
    ax, ay = anchors[k][0] * S, anchors[k][1] * S
    d.line((ax, ay, ix - 52, iy), fill=GD, width=3)
    d.ellipse((ax - 7, ay - 7, ax + 7, ay + 7), fill=GD)
    d.ellipse((ix - 46, iy - 46, ix + 46, iy + 46), fill=G)
    # simple icons
    if icons[k] == 'fabric':
        for o in range(-24, 25, 12):
            d.line((ix - 24, iy + o, ix + 24, iy + o), fill='#FFFFFF', width=3)
            d.line((ix + o, iy - 24, ix + o, iy + 24), fill='#FFFFFF', width=3)
    elif icons[k] == 'leaf':
        d.chord((ix - 24, iy - 26, ix + 24, iy + 22), 200, 20, fill='#FFFFFF')
        d.line((ix - 18, iy + 22, ix + 14, iy - 12), fill=G, width=4)
    elif icons[k] == 'lock':
        d.rounded_rectangle((ix - 22, iy - 4, ix + 22, iy + 26), 6, fill='#FFFFFF')
        d.arc((ix - 15, iy - 30, ix + 15, iy + 6), 180, 360, fill='#FFFFFF', width=6)
        d.ellipse((ix - 5, iy + 6, ix + 5, iy + 16), fill=G)
    else:
        d.polygon([(ix, iy - 28), (ix + 24, iy - 18), (ix + 20, iy + 10), (ix, iy + 28), (ix - 20, iy + 10), (ix - 24, iy - 18)], fill='#FFFFFF')
        d.line((ix - 10, iy, ix - 2, iy + 9, ix + 12, iy - 9), fill=G, width=5)
    tx = ix + 60
    d.text((tx, iy - 48), f'0{k + 1}. {L["label"].upper()}', font=font(27, 850), fill=INK)
    ty = iy - 12
    for ln in wrap(d, L['text'], font(23, 550), S - tx - 26):
        d.text((tx, ty), ln, font=font(23, 550), fill='#2C4A3A')
        ty += 29
save(im, 6)

# 7 install: photo + headline + 3 pointer callouts
ic = C['img_install']
im = cover(src('i1-install'), S, S).convert('RGBA')
fade = Image.new('RGBA', (S, S), (0, 0, 0, 0))
fd = ImageDraw.Draw(fade)
for yv in range(0, 330):
    fd.line((0, yv, S, yv), fill=(237, 249, 255, int(200 * (1 - yv / 330))))
im.alpha_composite(fade)
d = ImageDraw.Draw(im)
ctext(d, S / 2, 46, ic['headline_line1'], font(92, 900), INK)
ctext(d, S / 2, 152, ic['headline_line2'], font(58, 750), G)
pts = PICK.get('i1_callouts', [[[0.47, 0.57], [0.58, 0.40], 'r'], [[0.40, 0.80], [0.12, 0.88], 'l'], [[0.70, 0.86], [0.80, 0.94], 'r']])
cf = font(40, 750)
for k, (a, t, side) in enumerate(pts):
    ax, ay, tx, ty = a[0] * S, a[1] * S, t[0] * S, t[1] * S
    txt = ic['callouts'][k]
    w = d.textlength(txt, font=cf)
    d.line((ax, ay, tx, ty), fill=INK, width=3)
    d.ellipse((ax - 7, ay - 7, ax + 7, ay + 7), fill=INK)
    x1 = tx + (w + 20 if side == 'r' else -(w + 20))
    d.line((tx, ty, x1, ty), fill=INK, width=3)
    d.text((min(tx, x1) + 10, ty - 52), txt, font=cf, fill=INK)
save(im, 7)
print('ok')
