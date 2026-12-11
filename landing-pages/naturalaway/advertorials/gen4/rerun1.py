# Round-4 reruns after review: split1 (more mites, clearer cutaway), install (smaller flat cards),
# t1 (box was off-design). Writes jobs_r1.json.
import json, re
src = open('make_jobs.py').read()
ns = {}
exec(src.split('J = []')[0], ns)
PHOTO, PRODUCT, NOTXT, REFS = ns['PHOTO'], ns['PRODUCT'], ns['NOTXT'], ns['REFS']
J = [
 {"name": "split1", "refs": [], "aspect_ratio": "4:3", "prompt":
  "Photoreal 3D cutaway medical-style illustration, side view: a woman in her 60s with short grey hair and a grey-blue t-shirt "
  "sleeps on her side, head on a white pillow, under a grey blanket, in a dim bedroom lit by a warm table lamp at the far left. "
  "The front half of the pillow and of the thick mattress below is cut away like a cross-section, revealing the inside packed "
  "densely with hundreds of clearly visible, large, detailed tan-brown dust mites with eight legs, clumped in the fibres and foam; "
  "a cloud of fine dust particles rises from the pillow toward her nose; a faint glowing red outline of her nasal airway and throat "
  "shows on her face; metal coil springs visible along the bottom of the mattress cutaway. Warm dim night lighting, high detail, sharp. "
  + NOTXT},
 {"name": "install", "refs": REFS, "aspect_ratio": "1:1", "prompt":
  "Bright close-up of a thick white quilted mattress on a bed, its side edge running diagonally across the frame; an adult hand at the "
  "lower right slides one small NaturalAway card, front side up, under the mattress edge; the card is small, about the size of the hand's "
  "palm only (roughly 7 x 10 cm), a thin flat pad, not a pouch or pillow; two more small cards lie flat side by side on top of the "
  "mattress near the white pillows at the upper left, each looking small relative to the bed (each card covers less than one quilting "
  "square and a half). The card fronts show the leaf icon, small 'NaturalAway' wordmark, the yellow slashed-mite circle and the small "
  "yellow ribbon label, all printed small and neat. Soft daylight, white and airy. " + PHOTO + PRODUCT},
]
t1 = [j for j in json.load(open('jobs.json')) if j['name'] == 't1'][0]
t1['prompt'] = t1['prompt'].replace("the NaturalAway box upright", "the NaturalAway box (plain forest green with the yellow top band exactly like the reference box; no flowers or other pictures on it) upright")
J.append(t1)
json.dump(J, open('jobs_r1.json', 'w'), indent=1)
print([j['name'] for j in J])
