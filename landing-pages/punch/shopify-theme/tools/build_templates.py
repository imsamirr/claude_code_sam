#!/usr/bin/env python3
"""Fills the Punch Artist Shop theme with the copy in tools/copy.json.

Writes   templates/index.json, templates/product.punch.json, templates/collection.json
Patches  the schema `default` values of the static sections (header, footer, cart drawer) in place
Writes   tools/COPY_KEYS.md (the list of keys, where each shows, and its character limit)

Run it again after every change to copy.json; it is idempotent. It prints a warning for every value that is
still a TK placeholder or longer than its limit. Never run it over a live theme whose templates the owner
has edited in the theme editor: it rewrites the three templates wholesale.

    python3 tools/build_templates.py            # build
    python3 tools/build_templates.py --strict   # exit 1 if a value is over its limit or still TK
"""
import html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
THEME = os.path.dirname(HERE)
COLLECTION = 'punch-needle-kits'

# (key, where it shows, character limit or None). [] marks a list; the limit applies to every entry.
KEYS = [
    ('header.announcement', 'Announcement bar, top of every page', 55),
    ('header.nav_label', 'Header link to the collection (left of the wordmark)', 18),

    ('hero.heading', 'Home page hero heading', 44),
    ('hero.sub', 'Home page hero line under the heading', 110),
    ('hero.button', 'Home page hero button (goes to the collection)', 20),

    ('buybox.offer_strip', 'Product page: pill above the product title', 45),
    ('buybox.rating_line', 'Product page: line next to the stars. Blank hides stars and line', 60),
    ('buybox.sub_line', 'Product page: line under the product title', 90),
    ('buybox.chips[].label', 'Product page: small label of each of the 3 chips', 22),
    ('buybox.chips[].value', 'Product page: value of each of the 3 chips', 22),
    ('buybox.offer_pill', 'Product page: pill next to the price. Blank hides it', 22),
    ('buybox.atc', 'Product page: Add to cart button', 18),
    ('buybox.sold_out', 'Product page: button label when the kit is sold out', 18),
    ('buybox.added', 'Product page: button label for 2 seconds after adding', 18),
    ('buybox.error', 'Product page: message when adding to cart fails', 90),
    ('buybox.stock', 'Product page: stock line with the green dot', 45),
    ('buybox.guarantee_line', 'Product page: guarantee line with the heart', 40),
    ('buybox.bullets[]', 'Product page: the 3 benefit bullets with check marks', 60),
    ('buybox.accordions[].title', 'Product page: accordion title', 30),
    ('buybox.accordions[].icon', 'Product page: accordion icon, one of box, truck, shield, info', None),
    ('buybox.accordions[].body', 'Product page: accordion text. Blank line = new paragraph; lines starting with "- " = bullet list', 600),
    ('buybox.description_heading', 'Product page: small heading above the product\'s own description', 30),
    ('buybox.pay_alt', 'Product page: alt text of the payment banner image', 80),
    ('buybox.sticky_button', 'Product page: button in the sticky bar at the bottom of the screen', 16),

    ('why.heading', 'Why section heading (product page and home)', 40),
    ('why.blocks[].icon', 'Why section: one emoji shown in the round badge of each of the 4 benefits', None),
    ('why.blocks[].title', 'Why section: benefit title', 26),
    ('why.blocks[].body', 'Why section: benefit text', 110),

    ('how.heading', 'How it works heading (product page and home)', 34),
    ('how.steps[].title', 'How it works: title of each of the 3 steps', 22),
    ('how.steps[].line', 'How it works: line under each step title', 80),

    ('reviews.heading', 'Reviews heading (product page and home)', 40),
    ('reviews.rating_line', 'Reviews: line next to the stars under the heading. Blank hides it', 60),
    ('reviews.empty', 'Reviews: line shown while there are no review cards', 90),
    ('reviews.cards[].name', 'Reviews: customer name on a review card (cards are optional)', 30),
    ('reviews.cards[].text', 'Reviews: review text', 220),
    ('reviews.cards[].stars', 'Reviews: number of stars, 1 to 5', None),
    ('reviews.cards[].image', 'Reviews: photo, shopify://shop_images/... (optional)', None),

    ('guarantee.heading', 'Guarantee heading (product page and home)', 40),
    ('guarantee.body', 'Guarantee text. Blank line = new paragraph', 220),

    ('faq.heading', 'FAQ heading (product page and home)', 40),
    ('faq.items[].q', 'FAQ question', 80),
    ('faq.items[].a', 'FAQ answer. Blank line = new paragraph', 280),

    ('designs.heading_product', 'Product page: heading of the "more designs" grid', 30),
    ('designs.heading_home', 'Home page: heading of the grid with all designs', 30),
    ('designs.add', 'Quick add button on every product card (home, product page, collection)', 12),
    ('designs.view_all', 'Product page: button under the grid, goes to the collection. Blank hides it', 20),

    ('collection.empty', 'Collection page: line shown if the collection has no products', 90),

    ('cart.title', 'Cart drawer title', 16),
    ('cart.empty', 'Cart drawer: line shown when the cart is empty', 60),
    ('cart.remove_label', 'Cart drawer: screen-reader label of the remove button', 20),
    ('cart.msg_before', 'Cart drawer progress message with fewer kits than milestone 1. [count] = kits still needed for free shipping; <strong> allowed', 60),
    ('cart.msg_between', 'Cart drawer progress message between the milestones. [count] = kits still needed for the free kit; <strong> allowed', 60),
    ('cart.msg_after', 'Cart drawer progress message once both are unlocked; <strong> allowed', 60),
    ('cart.label_1', 'Cart drawer: label under the truck (milestone 1, free shipping)', 14),
    ('cart.label_2', 'Cart drawer: label under the gift (milestone 2, free kit)', 14),
    ('cart.upsell_heading', 'Cart drawer: heading of the carousel with other designs', 30),
    ('cart.upsell_add', 'Cart drawer: Add button on a carousel card', 12),
    ('cart.total_label', 'Cart drawer: label left of the total', 18),
    ('cart.save_prefix', 'Cart drawer: word before the saved amount in the pill. Blank hides the pill', 8),
    ('cart.checkout', 'Cart drawer: checkout button. [total] = cart total', 22),
    ('cart.guarantee_line', 'Cart drawer: line with the heart under the checkout button', 40),

    ('footer.blurb', 'Footer: short text under the wordmark', 120),
    ('footer.links_heading', 'Footer: heading above the menu links', 20),
    ('footer.newsletter_heading', 'Footer: newsletter heading', 40),
    ('footer.newsletter_line', 'Footer: line under the newsletter heading', 90),
    ('footer.newsletter_placeholder', 'Footer: placeholder in the email field', 24),
    ('footer.newsletter_button', 'Footer: newsletter button', 10),
    ('footer.newsletter_success', 'Footer: message after signing up', 90),
    ('footer.newsletter_error', 'Footer: message when the email is not accepted', 90),

    ('images.hero_desktop', 'Home hero, wide image (about 2400 x 1000)', None),
    ('images.hero_mobile', 'Home hero, mobile image (about 1200 x 1200)', None),
    ('images.why', 'Why section, square image (also the poster if a video is added)', None),
    ('images.how_1', 'How it works step 1, square image', None),
    ('images.how_2', 'How it works step 2, square image', None),
    ('images.how_3', 'How it works step 3, square image', None),
    ('images.guarantee', 'Guarantee section image (optional, blank = text only)', None),
    ('images.pay_banner', 'Product page payment banner (optional, blank = hidden)', None),
]

# Static sections: copy key -> setting id. Their text lives in the schema defaults.
STATIC = {
    'punch-header': {'header.announcement': 'announcement', 'header.nav_label': 'nav_label'},
    'punch-footer': {
        'footer.blurb': 'blurb', 'footer.links_heading': 'links_heading', 'footer.newsletter_heading': 'news_heading',
        'footer.newsletter_line': 'news_text', 'footer.newsletter_placeholder': 'news_placeholder',
        'footer.newsletter_button': 'news_button', 'footer.newsletter_success': 'news_success',
        'footer.newsletter_error': 'news_error',
    },
    'punch-cart-drawer': {
        'cart.title': 'title', 'cart.empty': 'empty', 'cart.remove_label': 'remove_label', 'cart.msg_before': 'msg_1',
        'cart.msg_between': 'msg_2', 'cart.msg_after': 'msg_3', 'cart.label_1': 'label_1', 'cart.label_2': 'label_2',
        'cart.upsell_heading': 'upsell_heading', 'cart.upsell_add': 'upsell_add', 'cart.total_label': 'total_label',
        'cart.save_prefix': 'save_prefix', 'cart.checkout': 'checkout', 'cart.guarantee_line': 'note',
    },
}

TAG = re.compile(r'<[^>]+>')
warnings = []


def get(copy, key):
    node = copy
    for part in key.split('.'):
        node = node.get(part, '') if isinstance(node, dict) else ''
    return node


def values(copy, key):
    """Every (label, value) a KEYS entry points at; lists are expanded."""
    if '[]' not in key:
        return [(key, get(copy, key))]
    head, tail = key.split('[]', 1)
    out = []
    for i, entry in enumerate(get(copy, head) or []):
        val = entry.get(tail.lstrip('.'), '') if tail else entry
        out.append((f'{head}[{i}]{tail}', val))
    return out


def check(copy):
    for key, _, limit in KEYS:
        for label, val in values(copy, key):
            if not isinstance(val, str):
                continue
            if val.startswith('TK'):
                warnings.append(f'still a placeholder: {label}')
            n = len(TAG.sub('', val))
            if limit and n > limit:
                warnings.append(f'over limit: {label} is {n} characters (limit {limit})')


def rich(text):
    """Plain text -> richtext HTML. Blank line = paragraph, '- ' lines = list. HTML is passed through."""
    text = (text or '').strip()
    if not text or text.startswith('<'):
        return text
    out = []
    for para in re.split(r'\n\s*\n', text):
        lines = [l.strip() for l in para.splitlines() if l.strip()]
        if lines and all(l.startswith('- ') for l in lines):
            out.append('<ul>' + ''.join(f'<li>{html.escape(l[2:], quote=False)}</li>' for l in lines) + '</ul>')
        else:
            out.append('<p>' + '<br>'.join(html.escape(l, quote=False) for l in lines) + '</p>')
    return ''.join(out)


def clean(settings):
    """Template JSON: leave blank values out so the section falls back to nothing."""
    return {k: v for k, v in settings.items() if v not in ('', None)}


def section(type_, settings, items=()):
    s = {'type': type_, 'settings': clean(settings)}
    if items:
        s['blocks'], s['block_order'] = {}, []
        for i, (btype, bsettings) in enumerate(items, 1):
            key = f'{btype}_{i}'
            s['blocks'][key] = {'type': btype, 'settings': clean(bsettings)}
            s['block_order'].append(key)
    return s


def shared_sections(c):
    img = c.get('images', {})
    why = section('punch-why', {'heading': get(c, 'why.heading'), 'image': img.get('why', ''), 'bg': 'white'},
                  [('benefit', {'icon': b.get('icon', ''), 'title': b.get('title', ''), 'text': b.get('body', '')}) for b in get(c, 'why.blocks') or []])
    how = section('punch-how', {'heading': get(c, 'how.heading'), 'bg': 'aqua'},
                  [('step', {'image': img.get(f'how_{i}', ''), 'title': s.get('title', ''), 'text': s.get('line', '')}) for i, s in enumerate(get(c, 'how.steps') or [], 1)])
    reviews = section('punch-reviews', {'heading': get(c, 'reviews.heading'), 'rating_text': get(c, 'reviews.rating_line'), 'empty_text': get(c, 'reviews.empty'), 'bg': 'cream'},
                      [('review', {'image': r.get('image', ''), 'name': r.get('name', ''), 'text': r.get('text', ''), 'stars': int(r.get('stars', 5) or 5)}) for r in get(c, 'reviews.cards') or []])
    guarantee = section('punch-guarantee', {'heading': get(c, 'guarantee.heading'), 'text': rich(get(c, 'guarantee.body')), 'image': img.get('guarantee', ''), 'bg': 'white'})
    faq = section('punch-faq', {'heading': get(c, 'faq.heading'), 'open_first': True, 'bg': 'aqua'},
                  [('qa', {'question': q.get('q', ''), 'answer': rich(q.get('a', ''))}) for q in get(c, 'faq.items') or []])
    return {'why': why, 'how': how, 'reviews': reviews, 'guarantee': guarantee, 'faq': faq}


def product_template(c):
    img = c.get('images', {})
    b = c.get('buybox', {})
    items = [('chip', {'label': x.get('label', ''), 'value': x.get('value', '')}) for x in b.get('chips', [])]
    items += [('bullet', {'text': x}) for x in b.get('bullets', [])]
    items += [('accordion', {'title': x.get('title', ''), 'icon': x.get('icon', 'info'), 'content': rich(x.get('body', ''))}) for x in b.get('accordions', [])]
    buy = section('punch-buybox', {
        'offer_strip': b.get('offer_strip', ''), 'rating_text': b.get('rating_line', ''), 'sub_line': b.get('sub_line', ''),
        'offer_pill': b.get('offer_pill', ''), 'atc_label': b.get('atc', ''), 'sold_out_label': b.get('sold_out', ''),
        'added_label': b.get('added', ''), 'error_label': b.get('error', ''), 'stock_text': b.get('stock', ''),
        'guarantee_line': b.get('guarantee_line', ''), 'pay_image': img.get('pay_banner', ''), 'pay_alt': b.get('pay_alt', ''),
        'description_heading': b.get('description_heading', ''), 'sticky_show': True, 'sticky_label': b.get('sticky_button', ''),
    }, items)
    designs = section('punch-designs', {'heading': get(c, 'designs.heading_product'), 'collection': COLLECTION, 'limit': 8,
                                        'add_label': get(c, 'designs.add'), 'button_label': get(c, 'designs.view_all'), 'bg': 'cream'})
    sections = {'buybox': buy, **shared_sections(c), 'designs': designs}
    return {'layout': 'punch', 'sections': sections, 'order': ['buybox', 'why', 'how', 'reviews', 'guarantee', 'faq', 'designs']}


def index_template(c):
    img = c.get('images', {})
    hero = section('punch-hero', {'heading': get(c, 'hero.heading'), 'text': get(c, 'hero.sub'), 'button_label': get(c, 'hero.button'),
                                  'collection': COLLECTION, 'image': img.get('hero_desktop', ''), 'image_mobile': img.get('hero_mobile', '')})
    designs = section('punch-designs', {'heading': get(c, 'designs.heading_home'), 'collection': COLLECTION, 'limit': 50,
                                        'add_label': get(c, 'designs.add'), 'bg': 'cream'})
    sections = {'hero': hero, 'designs': designs, **shared_sections(c)}
    return {'layout': 'punch', 'sections': sections, 'order': ['hero', 'designs', 'why', 'how', 'reviews', 'guarantee', 'faq']}


def collection_template(c):
    main = section('punch-collection', {'show_description': True, 'add_label': get(c, 'designs.add'), 'empty_text': get(c, 'collection.empty')})
    return {'layout': 'punch', 'sections': {'main': main}, 'order': ['main']}


def dump_schema(schema):
    """Schema JSON in the house style: one setting or block per line group."""
    lines = ['{']
    keys = list(schema)
    for n, k in enumerate(keys):
        comma = ',' if n < len(keys) - 1 else ''
        v = schema[k]
        if k in ('settings', 'blocks', 'presets') and isinstance(v, list):
            lines.append(f'  {json.dumps(k)}: [')
            lines.append(',\n'.join('    ' + json.dumps(x, ensure_ascii=False) for x in v))
            lines.append(f'  ]{comma}')
        else:
            lines.append(f'  {json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}{comma}')
    lines.append('}')
    return '\n'.join(lines)


def patch_static(name, mapping, copy):
    path = os.path.join(THEME, 'sections', name + '.liquid')
    src = open(path, encoding='utf-8').read()
    m = re.search(r'({%-?\s*schema\s*-?%})(.*?)({%-?\s*endschema\s*-?%})', src, re.S)
    schema = json.loads(m.group(2))
    by_id = {s['id']: s for s in schema['settings'] if 'id' in s}
    for key, sid in mapping.items():
        val = get(copy, key)
        if val in ('', None):
            by_id[sid].pop('default', None)   # Shopify rejects an empty default
        else:
            by_id[sid]['default'] = val
    out = src[:m.start(2)] + '\n' + dump_schema(schema) + '\n' + src[m.end(2):]
    if out != src:
        open(path, 'w', encoding='utf-8').write(out)


def write_docs():
    rows = ['# copy.json keys', '',
            'Fill `tools/copy.json`, then run `python3 tools/build_templates.py`. Limits count visible characters',
            '(HTML tags such as `<strong>` are not counted). `[]` marks a list: the limit applies to each entry.',
            'Text that is not listed here comes from Shopify itself: product titles, product descriptions, prices,',
            'the collection title and description, discount names, the footer menu and the store policy names.', '',
            '| Key | Where it shows | Limit |', '|---|---|---|']
    for key, where, limit in KEYS:
        rows.append(f'| `{key}` | {where} | {limit if limit else "-"} |')
    rows += ['', '## Notes', '',
             '- Header, footer and cart drawer are static sections: their text is written into the `default` values of their',
             '  schema. If someone later edits one of those settings in the theme editor, the editor value wins.',
             '- Image values look like `shopify://shop_images/punch-<name>.jpg`; the file must exist in Content > Files.',
             '- Videos (why section, how-it-works steps) are picked in the theme editor; the script leaves them empty.',
             '- Counts: 3 chips, 3 bullets, 4 accordions, 4 why blocks and 3 steps are what the layout is drawn for.',
             '  FAQ items and review cards can be any number; `reviews.cards` may be an empty list.', '']
    open(os.path.join(HERE, 'COPY_KEYS.md'), 'w', encoding='utf-8').write('\n'.join(rows))


def main():
    copy = json.load(open(os.path.join(HERE, 'copy.json'), encoding='utf-8'))
    check(copy)
    for name, tpl in (('index.json', index_template(copy)), ('product.punch.json', product_template(copy)), ('collection.json', collection_template(copy))):
        with open(os.path.join(THEME, 'templates', name), 'w', encoding='utf-8') as f:
            json.dump(tpl, f, indent=2, ensure_ascii=False)
            f.write('\n')
    for name, mapping in STATIC.items():
        patch_static(name, mapping, copy)
    write_docs()
    for w in warnings:
        print('warning:', w)
    print(f'built 3 templates, patched {len(STATIC)} static sections, {len(warnings)} warning(s)')
    if '--strict' in sys.argv and warnings:
        sys.exit(1)


if __name__ == '__main__':
    main()
