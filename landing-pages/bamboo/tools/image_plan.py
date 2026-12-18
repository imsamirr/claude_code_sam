"""Build the curated image list per product from Ecoy's product JSON.

Ecoy lists each colour's photos in a run that starts with that colour's variant image.
Excluded (Ecoy branding visible): storage-bag packshots (ECOY logo) and "What's included"
diagrams (sewn "ecoy" tags). Lists below were checked by eye on contact sheets.
"""
import json, os, sys
R = os.path.join(os.path.dirname(__file__), '..', 'research')
EXCLUDE = {
    'sateen-bamboo-sheet-sets': {
        # storage bag packshots
        6, 14, 22, 32, 40, 48, 57, 65, 73, 81, 89, 97, 105, 113, 122, 130, 138, 146, 154, 162, 170, 178, 186, 194, 201,
        # what's included diagrams (ecoy tags)
        2, 10, 18, 28, 36, 44, 53, 61, 69, 77, 85, 93, 101, 109, 118, 126, 134, 142, 150, 158, 166, 174, 182, 190, 197,
    },
    'sateen-bamboo-sheet-sets-stripes': {
        6, 14, 22, 30, 38, 46, 54, 63, 72, 80, 88, 97, 106, 115, 124, 133, 142, 151, 160, 169,
        1, 9, 17, 25, 33, 41, 49, 58, 67, 75, 84, 93, 102, 111, 120, 129, 138, 147, 156, 165,
    },
}
COLOUR_FIX = {'Burnt orange': 'Burnt Orange'}

def plan(handle):
    p = json.load(open(os.path.join(R, handle + '.json')))['product']
    vid2col = {v['id']: v['option1'] for v in p['variants']}
    cur = None; out = []
    for i, im in enumerate(p['images']):
        cols = [vid2col[x] for x in im['variant_ids'] if x in vid2col]
        if cols: cur = cols[0]
        if i in EXCLUDE[handle]: continue
        src = im['src'].split('?')[0]
        out.append({'i': i, 'colour': COLOUR_FIX.get(cur, cur), 'src': src, 'variant_image': bool(cols)})
    return out

if __name__ == '__main__':
    res = {h: plan(h) for h in EXCLUDE}
    for h, l in res.items():
        cols = {}
        for x in l: cols[x['colour']] = cols.get(x['colour'], 0) + 1
        assert all(any(x['variant_image'] for x in l if x['colour'] == c) for c in cols), 'colour lost its variant image'
        print(h, len(l), 'images', len(cols), 'colours', min(cols.values()), '-', max(cols.values()), 'per colour')
    json.dump(res, open(os.path.join(R, 'image-plan.json'), 'w'), indent=1)
