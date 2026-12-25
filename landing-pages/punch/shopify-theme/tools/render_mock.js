#!/usr/bin/env node
/* Renders the real theme files (layout, sections, snippet, generated templates) with sample data into static
   HTML mocks, using liquidjs with small stand-ins for Shopify's objects, filters and tags.
   It is a layout preview, not a Shopify render: see the stand-ins below for what is approximated.

     NODE_PATH=<dir with node_modules containing liquidjs> node tools/render_mock.js

   Writes tools/mock.html (product page), tools/mock-home.html, tools/mock-collection.html. */
const fs = require('fs');
const path = require('path');
const { Liquid } = require('liquidjs');

const THEME = path.dirname(__dirname);
const IMG_DIR = path.join(THEME, '..', 'images');
const read = (p) => fs.readFileSync(path.join(THEME, p), 'utf8');

/* ---- sample catalogue from ../images/d-<handle>-1..3.jpg + the shared punch-info-*.jpg ---- */
const all = fs.readdirSync(IMG_DIR).sort();
const files = all.filter((f) => /^d-.*-1\.jpg$/.test(f));
const info = all.filter((f) => /^punch-info-.*\.jpg$/.test(f));
const image = (f, alt) => ({ src: '../../images/' + f, alt: alt || '', width: 1600, height: 1600, aspect_ratio: 1 });
const products = files.map((f, i) => {
  const handle = f.replace(/^d-|-1\.jpg$/g, '');
  const title = handle.split('-').map((w) => w[0].toUpperCase() + w.slice(1)).join(' ') + ' Punch Needle Kit';
  const own = all.filter((x) => new RegExp('^d-' + handle + '-\\d\\.jpg$').test(x));
  const images = own.concat(info).map((x) => image(x, title));
  const variant = { id: 4000 + i, price: 3995, compare_at_price: 4995, available: true, sku: 'PAS-' + handle, title: 'Default Title', url: '/products/' + handle + '?variant=' + (4000 + i) };
  return { id: 1000 + i, handle, title, type: 'Punch Needle Kit', vendor: 'Punch Artist Shop', url: '/products/' + handle, available: true,
    description: '<p>Sample product description from Shopify. It is the product\'s own text, not theme copy.</p><ul><li>Sample detail one</li><li>Sample detail two</li></ul>',
    featured_image: images[0], images, variants: [variant], selected_or_first_available_variant: variant, has_only_default_variant: true };
});
const kits = { handle: 'punch-needle-kits', title: 'Punch Needle Kits', url: '/collections/punch-needle-kits', products,
  description: '<p>Sample collection description from Shopify.</p>', image: null };

function cartOf(lines) {
  const items = lines.map(([p, quantity, free], n) => {
    const v = p.variants[0];
    const original = v.price * quantity;
    const final = original - (free || 0) * v.price;
    return { key: v.id + ':k' + n, product: p, product_id: p.id, variant: v, quantity, url: v.url, image: p.featured_image,
      original_line_price: original, final_line_price: final,
      line_level_discount_allocations: free ? [{ amount: free * v.price, discount_application: { title: 'Buy 2 get 1 free' } }] : [] };
  });
  return { items, item_count: items.reduce((a, i) => a + i.quantity, 0), total_price: items.reduce((a, i) => a + i.final_line_price, 0),
    cart_level_discount_applications: [], currency: { iso_code: 'USD' } };
}

/* ---- liquidjs with Shopify stand-ins ---- */
const money = (c) => '$' + (Number(c) / 100).toFixed(2);
const prep = (src) => src
  .replace(/{%-?\s*schema\s*-?%}[\s\S]*?{%-?\s*endschema\s*-?%}/g, '')
  .replace(/{%-?\s*form\s+'customer'[^%]*%}/g, '<form method="post" action="/contact#punch-news">')
  .replace(/{%-?\s*endform\s*-?%}/g, '</form>')
  .replace(/posted_successfully\?/g, 'posted_successfully');
const schemaOf = (name) => JSON.parse(/{%-?\s*schema\s*-?%}([\s\S]*?){%-?\s*endschema\s*-?%}/.exec(read('sections/' + name + '.liquid'))[1]);

const snippets = {};
for (const f of fs.readdirSync(path.join(THEME, 'snippets'))) snippets[f.replace(/\.liquid$/, '')] = prep(read('snippets/' + f));
const engine = new Liquid({ templates: snippets, cache: false });
const arg = (args, key, fallback) => { const hit = args.find((a) => Array.isArray(a) && a[0] === key); return hit ? hit[1] : fallback; };
engine.registerFilter('image_url', (img) => (img && img.src) || '');
engine.registerFilter('money', money);
engine.registerFilter('money_without_trailing_zeros', (c) => money(c).replace(/\.00$/, ''));
engine.registerFilter('asset_url', (name) => '../assets/' + name);
engine.registerFilter('stylesheet_tag', (url) => `<link rel="stylesheet" href="${url}">`);
engine.registerFilter('payment_type_svg_tag', (type, ...args) => `<svg class="${arg(args, 'class', '')}" viewBox="0 0 38 24" role="img" aria-label="${type}"><rect x=".5" y=".5" width="37" height="23" rx="3.5" fill="#fff" stroke="#B0C4C2"/><text x="19" y="15" font-size="7" text-anchor="middle" fill="#004542" font-family="sans-serif">${type}</text></svg>`);
engine.registerFilter('divided_by', (a, b) => (Number.isInteger(Number(a)) && Number.isInteger(Number(b)) ? Math.floor(a / b) : a / b));

let globals = {};
let pick = 0;
function renderSection(name, id, settings, blocks) {
  const schema = schemaOf(name);
  const resolve = (defs, given) => {
    const out = {};
    for (const s of defs || []) {
      if (!s.id) continue;
      let v = given && s.id in given ? given[s.id] : s.default;
      if (s.type === 'collection') v = v === kits.handle ? kits : null;
      else if (s.type === 'image_picker') v = v ? image(all.filter((f) => /-2\.jpg$/.test(f))[pick++ % 20] || files[0], 'Sample image') : null;
      else if (s.type === 'video' || s.type === 'product') v = null;
      else if (v === undefined) v = s.type === 'checkbox' ? false : '';
      out[s.id] = v;
    }
    return out;
  };
  const section = { id, settings: resolve(schema.settings, settings),
    blocks: (blocks || []).map((b) => ({ id: b.id, type: b.type, shopify_attributes: '', settings: resolve((schema.blocks.find((x) => x.type === b.type) || {}).settings, b.settings) })) };
  const html = engine.parseAndRenderSync(prep(read('sections/' + name + '.liquid')), { ...globals, section });
  const cls = ['shopify-section', schema.class].filter(Boolean).join(' ');
  return `<${schema.tag || 'div'} id="shopify-section-${id}" class="${cls}">${html}</${schema.tag || 'div'}>`;
}
engine.registerTag('section', {
  parse(token) { this.name = token.args.replace(/['"\s]/g, ''); },
  render() { return renderSection(this.name, this.name, null, null); },
});

function page(templateFile, extra, out) {
  const tpl = JSON.parse(read('templates/' + templateFile));
  globals = {
    shop: { name: 'Punch Artist Shop', money_format: '${{amount}}', enabled_payment_types: ['visa', 'master', 'amex', 'paypal', 'shop_pay'],
      policies: [{ title: 'Privacy Policy', url: '#' }, { title: 'Refund Policy', url: '#' }, { title: 'Shipping Policy', url: '#' }, { title: 'Terms of Service', url: '#' }] },
    routes: { root_url: '/', cart_url: '/cart', cart_add_url: '/cart/add' },
    request: { locale: { iso_code: 'en' }, origin: 'https://example.com', page_type: 'index' },
    collections: { 'punch-needle-kits': kits },
    linklists: { footer: { links: [{ title: 'Sample menu link', url: '#' }, { title: 'Sample menu link', url: '#' }, { title: 'Sample menu link', url: '#' }] } },
    cart: cartOf([]), canonical_url: 'https://example.com/', page_title: 'Mock', page_description: '', current_page: 1, content_for_header: '',
    ...extra,
  };
  const body = tpl.order.map((key) => {
    const s = tpl.sections[key];
    return renderSection(s.type, 'template--1__' + key, s.settings, (s.block_order || []).map((b) => ({ id: b, ...s.blocks[b] })));
  }).join('\n');
  if (tpl.layout !== 'punch') throw new Error(templateFile + ' does not use the punch layout');
  const html = engine.parseAndRenderSync(prep(read('layout/punch.liquid')), { ...globals, content_for_layout: body });
  fs.writeFileSync(path.join(__dirname, out), html);
  console.log('wrote tools/' + out, '(' + html.length + ' bytes)');
}

const hero = products.find((p) => p.handle === 'great-wave') || products[0];
const others = products.filter((p) => p !== hero);
page('product.punch.json', { product: hero, request: { locale: { iso_code: 'en' }, origin: 'https://example.com', page_type: 'product' },
  page_title: hero.title, cart: cartOf([[hero, 1], [others[0], 2, 1]]) }, 'mock.html');
page('index.json', { cart: cartOf([[hero, 1]]) }, 'mock-home.html');
page('collection.json', { collection: kits, request: { locale: { iso_code: 'en' }, origin: 'https://example.com', page_type: 'collection' }, page_title: kits.title }, 'mock-collection.html');
