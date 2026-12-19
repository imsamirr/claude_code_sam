"""Write productSet variables for the two draft pillowcase sets (Solid, Stripes), sold as cart upsells.

Titles, descriptions, SEO: StefanBrain (copy/07-stefanbrain-pillowcases.md).
Photos: Ecoy's pillowcase-set / pillowcase-set-stripes product JSON (research/), keeping only the plain pillow shots and
lifestyle photos. Dropped by eye on contact sheets: storage-bag packshots (ECOY logo) and photos with printed text
("Gentle on skin & hair", "Secure fit", "2 matching pillowcases").
Price $29, compare-at $58 (owner, 2026-12-19). Not part of the B1G1 discount (it lists the sheet sets only).
"""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, '..', 'research')
KEEP = {
    'pillowcase-set': [0, 3, 4, 7, 8, 11, 12, 15, 16, 19, 20, 23, 24, 27, 28, 31, 32, 35, 36, 39, 40, 43, 44, 47,
                       48, 51, 52, 55, 58, 59, 62, 63, 65, 67, 70, 71, 74],
    'pillowcase-set-stripes': [0, 3, 4, 7, 8, 11, 12, 15, 16, 19, 20, 23, 24, 27, 28, 31, 32, 35, 36, 39, 40, 43,
                               46, 49, 52, 55, 58, 61, 64, 67],
}
COLOUR_FIX = {'Burnt orange': 'Burnt Orange'}
PRODUCTS = {
    'pillowcase-set': dict(
        handle='the-bamboo-pillowcase-set', code='PCS', title='The Bamboo Pillowcase Set - Solid',
        body='<p>Upgrade your sleep with The Bamboo Pillowcase Set in Solid. Includes 2 pillowcases crafted from 100% bamboo viscose in a 400 thread count sateen weave. Pre-washed for immediate softness, each pillowcase feels silky, smooth, and cool to the touch all night.</p><p>Choose from 19 rich colors. Backed by our 100-night satisfaction guarantee with full refunds.</p>',
        seo_title='The Bamboo Pillowcase Set - Solid | Bamboo Sheets Co.',
        seo_desc='Set of 2 cooling pillowcases in 19 solid colors. 100% bamboo viscose, 400TC sateen, silky and cool to the touch. Backed by our 100-night guarantee.',
        tags=['bamboo-pillowcases', 'style:solid']),
    'pillowcase-set-stripes': dict(
        handle='the-bamboo-pillowcase-set-stripes', code='PCT', title='The Bamboo Pillowcase Set - Stripes',
        body='<p>Add classic detail to your bed with The Bamboo Pillowcase Set in Stripes. Includes 2 pillowcases crafted from 100% bamboo viscose in a 400 thread count sateen weave. Pre-washed for immediate softness, the smooth sateen stays silky and cool to the touch.</p><p>Available in 20 two-tone stripe colorways. Backed by our risk-free 100-night satisfaction guarantee.</p>',
        seo_title='The Bamboo Pillowcase Set - Stripes | Bamboo Sheets Co.',
        seo_desc='Set of 2 cooling pillowcases in 20 stripe colorways. 100% bamboo viscose, 400TC sateen, silky and cool to the touch. Backed by our 100-night guarantee.',
        tags=['bamboo-pillowcases', 'style:stripes']),
}
def slug(s): return re.sub(r'[^A-Z0-9]+', '', s.upper().replace(' AND ', ''))

def build(h):
    d = PRODUCTS[h]; p = json.load(open(os.path.join(R, h + '.json')))['product']
    vid2col = {v['id']: v['option1'] for v in p['variants']}
    cur = None; imgs = []
    for i, im in enumerate(p['images']):
        cols = [vid2col[x] for x in im['variant_ids'] if x in vid2col]
        if cols: cur = cols[0]
        if i in KEEP[h]:
            imgs.append({'i': i, 'colour': COLOUR_FIX.get(cur, cur), 'src': im['src'].split('?')[0], 'variant_image': bool(cols)})
    colours = [COLOUR_FIX.get(c, c) for c in p['options'][0]['values']]
    hero = {}
    for x in imgs:
        if x['variant_image'] and x['colour'] not in hero: hero[x['colour']] = x['src']
    assert set(hero) == set(colours), ('colour without its variant photo', set(colours) - set(hero))
    alt = lambda c: f"{c} — The Bamboo Pillowcase Set"
    inp = {
        'title': d['title'], 'handle': d['handle'], 'descriptionHtml': d['body'],
        'vendor': 'Bamboo Sheets Co.', 'productType': 'Pillowcase Set', 'status': 'DRAFT', 'tags': d['tags'],
        'seo': {'title': d['seo_title'], 'description': d['seo_desc']},
        'productOptions': [{'name': 'Color', 'position': 1, 'values': [{'name': c} for c in colours]}],
        'files': [{'originalSource': x['src'], 'contentType': 'IMAGE', 'alt': alt(x['colour'])} for x in imgs],
        'variants': [{
            'optionValues': [{'optionName': 'Color', 'name': c}],
            'price': '29.00', 'compareAtPrice': '58.00', 'sku': f"TBSC-{d['code']}-{slug(c)}",
            'inventoryPolicy': 'CONTINUE', 'taxable': True,
            'inventoryItem': {'tracked': False, 'requiresShipping': True, 'measurement': {'weight': {'value': 0.38, 'unit': 'KILOGRAMS'}}},
            'file': {'originalSource': hero[c], 'contentType': 'IMAGE', 'alt': alt(c)},
        } for c in colours],
    }
    return {'input': inp, 'synchronous': False}

if __name__ == '__main__':
    for h, d in PRODUCTS.items():
        v = build(h); out = os.path.join(R, f"productset-{d['handle']}.json")
        json.dump(v, open(out, 'w'))
        print(d['handle'], len(v['input']['files']), 'photos', len(v['input']['variants']), 'variants', os.path.getsize(out), 'bytes')
