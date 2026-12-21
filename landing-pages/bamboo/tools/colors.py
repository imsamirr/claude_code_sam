"""Sample each Solid colour's real fabric shade (CIELAB) from its own product photo.
Region boxes are fractions (x0,y0,x1,y1) of a part of the photo that is lit sheet surface."""
import json, sys, numpy as np
from PIL import Image
from skimage import color

SRC = {  # colour: (file in ours/, box)
 'Burnt Orange': ('BurntOrange1', (.35,.55,.75,.75)),
 'Forest Green': ('ForestGreen1', (.35,.50,.75,.70)),
 'Eggplant': ('Eggplant2', (.35,.50,.75,.70)),
 'Black': ('Black1', (.35,.50,.75,.70)),
 'Reef Teal': ('ReefTeal1', (.35,.45,.75,.62)),
 'Merlot': ('Merlot2', (.35,.50,.75,.70)),
 'Charcoal': ('Charcoal2', (.35,.50,.75,.70)),
 'Ocean': ('Ocean1', (.35,.50,.75,.70)),
 'Oatmeal': ('Oatmeal1', (.35,.50,.75,.70)),
 'Sage': ('Sage1', (.35,.50,.75,.70)),
 'White': ('White1', (.35,.50,.75,.70)),
 'Chocolate': ('Chocolate2', (.35,.50,.75,.70)),
 'Midnight Pine': ('MidnightPine1', (.35,.50,.75,.70)),
 'Sky': ('Sky4', (.10,.10,.90,.90)),
 'Jacaranda': ('Jacaranda1', (.35,.50,.75,.70)),
 'Butter': ('Butter1', (.35,.45,.75,.62)),
 'Iceberg': ('Iceberg1', (.35,.50,.75,.70)),
 'Mulberry': ('Mulberry2', (.30,.45,.75,.62)),
 'Dune': ('Dune1', (.35,.50,.75,.70)),
 'Caramel': ('Caramel2', (.35,.55,.75,.75)),
 'Dusk': ('Dusk2', (.35,.50,.75,.70)),
 'Storm Blue': ('StormBlue2', (.30,.45,.75,.62)),
 'Lagoon': ('Lagoon1', (.35,.50,.75,.70)),
 'Matcha': ('Matcha2', (.35,.50,.75,.70)),
 'Burgundy': ('Burgundy3', (.10,.10,.90,.90)),
}
def sample(path, box):
    im = np.asarray(Image.open(path).convert('RGB')).astype(float)/255
    h, w = im.shape[:2]; x0,y0,x1,y1 = box
    lab = color.rgb2lab(im[int(y0*h):int(y1*h), int(x0*w):int(x1*w)]).reshape(-1,3)
    lo, hi = np.percentile(lab[:,0], [50, 90])
    lit = lab[(lab[:,0] >= lo) & (lab[:,0] <= hi)]          # the lit part of the fabric, same rule for every photo
    return [float(np.median(lit[:,i])) for i in range(3)] + [float(hi), float(lo)]
if __name__ == '__main__':
    d = sys.argv[1]
    out = {c: sample(f'{d}/{f}.jpg', b) for c,(f,b) in SRC.items()}
    json.dump(out, open(sys.argv[2],'w'), indent=1)
    for c,v in out.items(): print(f'{c:14s} L={v[0]:5.1f} a={v[1]:6.1f} b={v[2]:6.1f}  L90={v[3]:5.1f} L10={v[4]:5.1f}')
