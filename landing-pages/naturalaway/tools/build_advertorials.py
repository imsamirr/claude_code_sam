"""Build the two advertorial page templates from StefanBrain's copy.

usage: python3 build_advertorials.py
Reads advertorials/copy/01-stefanbrain-advertorials.json (+ 02 fixes if present) and the buy box/FAQ settings of
shopify-theme/templates/index.json, writes shopify-theme/templates/page.na-adv-<slug>.json.
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
COPY = os.path.join(ROOT, 'advertorials', 'copy')
THEME = os.path.join(ROOT, 'shopify-theme')

c = json.load(open(os.path.join(COPY, '02-stefanbrain-advertorials-fixed.json')))  # 01 with StefanBrain's fixes
fx_path = os.path.join(COPY, '02-stefanbrain-fixes.json')
if os.path.exists(fx_path):
    fx = json.load(open(fx_path))
    for dotted, val in fx.items():
        cur = c
        keys = [int(k) if k.isdigit() else k for k in re.split(r'[.\[\]]+', dotted) if k]
        for k in keys[:-1]:
            cur = cur[k]
        cur[keys[-1]] = val

idx = re.sub(r'/\*.*?\*/', '', open(os.path.join(THEME, 'templates', 'index.json')).read(), flags=re.S)
idx = json.loads(idx)


def md(t):
    return re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)


def p(*paras):
    return ''.join(f'<p>{md(x)}</p>' for x in paras if x)


def ul(items):
    return '<ul>' + ''.join(f'<li>{md(x)}</li>' for x in items) + '</ul>'


def img(name):
    return f'shopify://shop_images/{name}.jpg'


class Page:
    def __init__(self):
        self.sections, self.order, self.n = {}, [], 0

    def add(self, typ, settings, blocks=()):
        self.n += 1
        sid = f's{self.n:02d}'
        b, bo = {}, []
        for i, (bt, bs) in enumerate(blocks, 1):
            bid = f'b{i:02d}'
            b[bid] = {'type': bt, 'settings': bs}
            bo.append(bid)
        sec = {'type': typ, 'settings': settings}
        if bo:
            sec['blocks'], sec['block_order'] = b, bo
        self.sections[sid] = sec
        self.order.append(sid)

    def adv(self, bg, *blocks, anchor=''):
        self.add('na-adv', {'bg': bg, 'anchor': anchor}, blocks)

    def json(self):
        return {'layout': 'na', 'sections': self.sections, 'order': self.order}


def E(t): return ('eyebrow', {'text': t})
def H(t, lvl='h2', align='left'): return ('heading', {'text': t, 'level': lvl, 'align': align})
def T(html, align='left'): return ('text', {'text': html, 'align': align})
def I(name, l='', r='', crop=0): return ('image', {'image': img(name), 'label_l': l, 'label_r': r, 'crop_h': crop})
def L(style, items, title=''): return ('list', {'style': style, 'title': title, 'items': ul(items)})
def BOX(style, html, title='', date=False): return ('box', {'style': style, 'title': title, 'text': html, 'show_date': date})


S = c['shared']
UGC = [f'na-adv4-ugc{i}' for i in range(1, 7)]
REASON_IMG = [f'na-adv4-r{i}' for i in range(1, 7)]
TESTI_IMG = [f'na-adv4-t{i}' for i in range(1, 7)]
REVIEW_IMG = ['na-r1', 'na-r2', 'na-r3', 'na-r4', 'na-r5', 'na-g6']  # review row is disabled until real reviews exist


def build(key):
    pg, top = Page(), c[key]
    h = top['hero']
    labels = ['', '']  # TrueClean's hero has no Before/After pills
    hero_img = 'na-adv4-hero-a' if key == 'listicle' else 'na-adv4-hero-b'
    # 1. hero
    if key == 'listicle':
        pg.adv('white', H(h['h1'], 'h1'), I(hero_img, *labels, crop=340), T(p(h['p1'], h['p2'], h['p3'])),
               L('x', h['tried']), T(p(h['bold_line'], h['p4'])))
    else:
        pg.adv('white', H(h['h1'], 'h1'), I(hero_img, *labels, crop=340), T(p(h['p1'], h['p2'])),
               L('x', h['tried']), T(p(h['bold_line'], h['p3'], '**' + h['p4'].strip('*') + '**', h['p5'])))
    # 2. proof strip (photos only until real quotes are added)
    ps = S['proof_strip']
    pg.add('na-adv-cards', {'style': 'strip', 'bg': 'white', 'heading': ps['heading'], 'sub': ps['sub'],
                            'swipe': 'Swipe to see more'},
           [('card', {'image': img(n)}) for n in UGC])
    pg.adv('white', ('tiles', {f'tile_{i}': t for i, t in enumerate(ps['icon_tiles'], 1)}))
    # 3. real cause
    cs = top['cause']
    cause_img = 'na-adv4-cause-a' if key == 'listicle' else 'na-adv4-cause-b'
    blocks = [E(cs['eyebrow']), H(cs['h2']), T(p(cs['p1'], cs.get('p2', ''))), I(cause_img, crop=340),
              L('dot', cs['bullets'], cs['box_title'])]
    pg.adv('white', *blocks)
    # 4. failing
    f = S['failing']
    pg.adv('white', E(f['eyebrow']), H(f['h2']), T(p(f['intro'])), I('na-adv4-failed'),
           L('xw', [f"**{x['name']}:** {x['why']}" for x in f['fails']], f['box_title']),
           T(p(f['after_1'], f['after_2'])))
    # 5. fix
    fi = S['fix']
    pg.adv('white', E(fi['eyebrow']), H(fi['h2']), I('na-adv4-mech'), T(p(fi['p1'], fi['p2'])), L('steps', fi['steps']))
    # 6. reasons
    r = S['reasons']
    pg.adv('cream', E(r['eyebrow']), H(r['h2']),
           *[('reason', {'image': img(REASON_IMG[i]), 'title': x['title'], 'text': p(x['text'])}) for i, x in enumerate(r['items'])])
    # 7. proof
    pr = S['proof']
    pg.adv('cream', E(pr['eyebrow']), H(pr['h2']), ('pair', {'image_1': img('na-adv4-split1'), 'image_2': img('na-adv4-split2')}),
           T(p(pr['p1'], pr['p2'], pr['p3'])))
    # 8. why we built it
    b = S['built']
    pg.adv('mint', E(b['eyebrow']), H(b['h2_quote']), I('na-adv4-founder'), T(p(b['p1'], b['p2'])))
    # 9. photo testimonials: hidden until real quotes are added
    pg.add('na-adv-cards', {'style': 'testi', 'bg': 'white', 'heading': S['testimonials']['heading'], 'swipe': 'Swipe to see more'},
           [('card', {'image': img(n), 'quote': '', 'name': '', 'verified': True}) for n in TESTI_IMG])
    pg.sections[pg.order[-1]]['disabled'] = True
    # 10. how to use
    hw = S['how']
    pg.adv('white', E(hw['eyebrow']), H(hw['h2']), T(p(hw['p1'], hw['p2'])), I('na-adv4-install', crop=460),
           ('list', {'style': 'check', 'title': hw['box_title'].replace('\n', ' '), 'items': ul(hw['checklist'])}))
    # 11. reviews: hidden until real reviews are added
    rv = S['reviews']
    pg.add('na-adv-cards', {'style': 'review', 'bg': 'sky', 'eyebrow': rv['eyebrow'], 'heading': rv['h2'], 'rating': '',
                            'swipe': 'Swipe to see more', 'anchor': 'reviews'},
           [('card', {'image': img(n), 'title': '', 'quote': '', 'name': '', 'verified': True}) for n in REVIEW_IMG])
    pg.sections[pg.order[-1]]['disabled'] = True
    # 12. risk-free + notice + Amazon line
    rk, no, bx = S['risk'], S['notice'], S['buybox_extra']
    pg.adv('white', E(rk['eyebrow']), H(rk['h2']), BOX('warning', p(rk['warning'])), T(p(rk['p1'], rk['p2'])), I('na-adv4-guar', crop=360),
           BOX('notice', p(no['p1'], no['p2']), no['title'], True), BOX('amazon', p(bx['amazon_line'])))
    # 13. buy box (same settings as the home page) + guarantee box
    pg.sections['buy'] = json.loads(json.dumps(idx['sections']['buy']))
    pg.order.append('buy')
    g = bx['guarantee_box']
    gt, _, gx = g.partition(':')
    pg.adv('white', BOX('guarantee', p(gx.strip()), gt.strip()))
    # 14. FAQ
    pg.add('na-faq', {'heading': idx['sections']['faq']['settings']['heading'], 'cta': idx['sections']['faq']['settings']['cta']},
           [('question', {'question': q['q'], 'answer': p(q['a'])}) for q in S['faq']])
    return pg.json()


for key, slug in (('listicle', 'reasons'), ('not_just_tired', 'tired')):
    out = os.path.join(THEME, 'templates', f'page.na-adv-{slug}.json')
    with open(out, 'w') as f:
        json.dump(build(key), f, ensure_ascii=False, separators=(',', ':'))
        f.write('\n')
    print('wrote', out)
