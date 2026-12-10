"""Export the NaturalAway logo (as drawn in sections/na-header.liquid) to SVG files.
Text is converted to outlines from Figtree weight 800, letter-spacing -0.03em, as in na.css."""
import sys, os
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

FONT, OUT = sys.argv[1], sys.argv[2]
f = instantiateVariableFont(TTFont(FONT), {"wght": 800})
gs, cmap, upm = f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm
cap = f["OS/2"].sCapHeight
FS = 100.0                     # font size in SVG units
k = FS / upm
ICON_W, ICON_H, GAP = 30 * FS / 26, 27 * FS / 26, 8 * FS / 26

def text_path(s, x0, base):
    pen = SVGPathPen(gs); x = x0
    for ch in s:
        g = cmap[ord(ch)]
        gs[g].draw(TransformPen(pen, (k, 0, 0, -k, x, base)))
        x += gs[g].width * k - 0.03 * FS
    return pen.getCommands(), x

def icon(c_stem, c_leaf, c_sky, x, y):
    s = ICON_W / 30 * 30 / 34      # viewBox 34x30 drawn at 30x27 (meet)
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s:.4f})">'
            f'<path d="M17 29V15" stroke="{c_stem}" stroke-width="2.6" stroke-linecap="round" fill="none"/>'
            f'<path d="M17 17C7 17 3 11 3 4c8 0 14 4 14 13z" fill="{c_leaf}"/>'
            f'<path d="M17 13c0-7 5-12 14-12 0 8-5 13-14 12z" fill="{c_sky}"/></g>')

def full(c1, c2, csky):
    pad = 12
    base = pad + ICON_H / 2 + cap * k / 2          # cap height centred on the icon
    tx = pad + ICON_W + GAP
    p1, x = text_path("Natural", tx, base)
    p2, x = text_path("Away", x, base)
    w, h = x + pad, ICON_H + 2 * pad
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.1f} {h:.1f}" width="{w*4:.0f}" height="{h*4:.0f}">'
            + icon(c1, c1, csky, pad, pad) + f'<path d="{p1}" fill="{c1}"/><path d="{p2}" fill="{c2}"/></svg>')

def mark(c1, csky):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -1 34 32" width="1020" height="960">'
            f'<path d="M17 29V15" stroke="{c1}" stroke-width="2.6" stroke-linecap="round" fill="none"/>'
            f'<path d="M17 17C7 17 3 11 3 4c8 0 14 4 14 13z" fill="{c1}"/>'
            f'<path d="M17 13c0-7 5-12 14-12 0 8-5 13-14 12z" fill="{csky}"/></svg>')

G, SKY, W = "#08673B", "#3BA9E0", "#FFFFFF"
files = {
    "naturalaway-logo.svg": full(G, SKY, SKY),
    "naturalaway-logo-reverse.svg": full(W, SKY, SKY),
    "naturalaway-logo-white.svg": full(W, W, W),
    "naturalaway-logo-green.svg": full(G, G, G),
    "naturalaway-mark.svg": mark(G, SKY),
    "naturalaway-mark-white.svg": mark(W, W),
}
for n, s in files.items():
    open(os.path.join(OUT, n), "w").write(s)
print("wrote", len(files))
