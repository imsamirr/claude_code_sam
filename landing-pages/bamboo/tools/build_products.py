"""Write productSet variables for the two draft products (Solid, Stripes).

Titles, descriptions and SEO text: StefanBrain (copy/01-stefanbrain-product-page.md, D3 and B1).
Photos: Ecoy's, curated in research/image-plan.json. Alt text = "<Colour> — The Bamboo Sheet Set"
(the theme's gallery shows the photos whose alt starts with the chosen colour).
"""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..')
plan = json.load(open(os.path.join(ROOT, 'research', 'image-plan.json')))

# AU size -> US size it fits (see HANDOFF.md, "Sizes"). AU King is not sold.
SIZES = [  # (US name, code, price, compare, kg)
    ('Twin / Twin XL', 'TW', '99.00', '198.00', 1.95),
    ('Full', 'F', '109.00', '218.00', 2.5),
    ('Queen', 'Q', '119.00', '238.00', 2.7),
    ('King', 'K', '139.00', '278.00', 3.2),
]

PRODUCTS = {
    'sateen-bamboo-sheet-sets': dict(
        handle='the-bamboo-sheet-set', code='SOL',
        title='The Bamboo Sheet Set - Solid',
        body='<p>Sleep cooler with The Bamboo Sheet Set in Solid. Made from 100% bamboo viscose in a 400 thread count sateen weave, each set feels silky, smooth, and cool to the touch from the very first night. Pre-washed for softness.</p><p>The sateen weave places flat surface threads against your skin while the bamboo fiber absorbs moisture to keep you comfortably dry. Each set includes 1 fitted sheet with deep 17.7 in walls (15.7 in on Twin/Twin XL), 1 flat sheet, and 2 pillowcases (1 on Twin/Twin XL).</p><p>Choose from 25 rich solid colors. Backed by our 100-night satisfaction guarantee.</p>',
        seo_title='Bamboo Sheet Set - Solid | The Bamboo Sheet Co.',
        seo_desc='100% bamboo viscose sheet sets in 25 solid colors. 400TC sateen weave, cool to the touch, with deep 17.7" pockets. Try them risk-free for 100 nights.',
        tags=['bamboo-sheets', 'style:solid']),
    'sateen-bamboo-sheet-sets-stripes': dict(
        handle='the-bamboo-sheet-set-stripes', code='STR',
        title='The Bamboo Sheet Set - Stripes',
        body='<p>Add timeless style with The Bamboo Sheet Set in Stripes. Crafted from 100% bamboo viscose in a 400 thread count sateen weave, each set feels silky, smooth, and cool to the touch. Pre-washed for immediate comfort.</p><p>The sateen weave maximizes cool fabric contact while absorbing moisture into the fiber. Each set includes 1 fitted sheet with 17.7 in deep walls (15.7 in on Twin/Twin XL), 1 flat sheet, and 2 pillowcases (1 on Twin/Twin XL).</p><p>Available in 20 two-tone stripe colorways. Try them risk-free with our 100-night satisfaction guarantee.</p>',
        seo_title='Bamboo Sheet Set - Stripes | The Bamboo Sheet Co.',
        seo_desc='Cooling 100% bamboo viscose sheets in 20 two-tone stripe patterns. 400TC sateen weave, deep 17.7" pockets, silky touch. 100-night trial with full refunds.',
        tags=['bamboo-sheets', 'style:stripes']),
}

def slug(s): return re.sub(r'[^A-Z0-9]+', '', s.upper().replace(' AND ', ''))

def build(src_handle):
    d = PRODUCTS[src_handle]; imgs = plan[src_handle]
    colours = []
    for x in imgs:
        if x['colour'] not in colours: colours.append(x['colour'])
    files = [{'originalSource': x['src'], 'contentType': 'IMAGE', 'alt': f"{x['colour']} — The Bamboo Sheet Set"} for x in imgs]
    hero = {c: next(x['src'] for x in imgs if x['colour'] == c and x['variant_image']) for c in colours}
    variants = []
    for c in colours:
        for us, code, price, cmp, kg in SIZES:
            variants.append({
                'optionValues': [{'optionName': 'Color', 'name': c}, {'optionName': 'Size', 'name': us}],
                'price': price, 'compareAtPrice': cmp,
                'sku': f"TBSC-{d['code']}-{slug(c)}-{code}",
                'inventoryPolicy': 'CONTINUE',
                'inventoryItem': {'tracked': False, 'requiresShipping': True, 'measurement': {'weight': {'value': kg, 'unit': 'KILOGRAMS'}}},
                'taxable': True,
                'file': {'originalSource': hero[c], 'contentType': 'IMAGE', 'alt': f"{c} — The Bamboo Sheet Set"},
            })
    inp = {
        'title': d['title'], 'handle': d['handle'], 'descriptionHtml': d['body'],
        'vendor': 'The Bamboo Sheet Company', 'productType': 'Sheet Set', 'status': 'DRAFT',
        'templateSuffix': 'bamboo', 'tags': d['tags'],
        'seo': {'title': d['seo_title'], 'description': d['seo_desc']},
        'productOptions': [
            {'name': 'Color', 'position': 1, 'values': [{'name': c} for c in colours]},
            {'name': 'Size', 'position': 2, 'values': [{'name': s[0]} for s in SIZES]},
        ],
        'files': files, 'variants': variants,
    }
    return {'input': inp, 'synchronous': False}

if __name__ == '__main__':
    for h, d in PRODUCTS.items():
        v = build(h); out = os.path.join(ROOT, 'research', f"productset-{d['handle']}.json")
        json.dump(v, open(out, 'w'))
        print(d['handle'], len(v['input']['files']), 'files', len(v['input']['variants']), 'variants', os.path.getsize(out), 'bytes')
