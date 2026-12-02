#!/usr/bin/env node
/* Click through the live bundle picker the way a shopper would and check the cart after every add.

Usage: node picker_test.js config.json [smoke|full]
  smoke: one run per option (default). full: every colour in every camera slot (rotations).

config.json:
{
  "url": "https://example.com/products/handle",
  "variants": {"White": 123, "Black": 456},          // numeric variant ids, in swatch order
  "options": [                                         // one per .b-opt, in page order
    {"cameras": 1, "total": 99,  "gifts": []},
    {"cameras": 3, "total": 198, "gifts": ["r1"]},
    {"cameras": 5, "total": 297, "gifts": ["r1", "r2"]}
  ],
  "atc": "form[data-retra-atc] button[type=\"submit\"]",   // optional, if the theme prefix was renamed
  "pauseMs": 10000,                                        // optional pause between runs
  "screenshotDir": "/path/for/drawer/screenshots"          // optional
}

Each run uses a fresh browser context (fresh cart), so runs never race each other. The store's bot protection
answers fast automated traffic with HTTP 429: keep pauseMs at 8000+ and never fake a user agent to get past it.
Before a full run, check the store answers: node store_ok.js https://example.com
*/
const fs = require('fs');
const { chromium } = require('playwright');
const cfg = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const mode = process.argv[3] || 'smoke';
const NAMES = Object.keys(cfg.variants);
const ATC = cfg.atc || 'form[data-retra-atc] button[type="submit"]';
const PAUSE = cfg.pauseMs || 10000;
const sleep = ms => new Promise(r => setTimeout(r, ms));

function runsFor() {
  const runs = [];
  cfg.options.forEach((o, idx) => {
    const count = mode === 'full' ? NAMES.length : 1;
    for (let c = 0; c < count; c++) runs.push({ idx, opt: o, colours: Array.from({ length: o.cameras }, (_, j) => NAMES[(c + j) % NAMES.length]) });
  });
  return runs;
}

async function cartOf(p) {
  for (let a = 0; a < 4; a++) {
    const r = await p.evaluate(() => fetch('/cart.js', { headers: { Accept: 'application/json' } }).then(async x => ({ s: x.status, t: await x.text() })));
    if (r.s === 200) return JSON.parse(r.t);
    console.log(`  cart.js answered ${r.s}; waiting`);
    await sleep(20000 * (a + 1));
  }
  throw new Error('cart.js kept failing (store throttling?); stop and retry later');
}

(async () => {
  const b = await chromium.launch();
  let pass = 0, fail = 0;
  for (const run of runsFor()) {
    const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } });
    const p = await ctx.newPage();
    const statuses = [];
    p.on('response', r => { const u = new globalThis.URL(r.url()); if (/^\/cart\/(add|change)/.test(u.pathname) || u.search.includes('sections=')) statuses.push(r.status()); });
    await p.goto(cfg.url + (cfg.url.includes('?') ? '&' : '?') + 't=' + Date.now(), { waitUntil: 'networkidle' });
    if (run.opt.cameras === 1) await p.locator(`.swatches input[data-variant="${cfg.variants[run.colours[0]]}"]`).check({ force: true });
    await p.locator('.b-opt').nth(run.idx).locator('.b-opt__main').click();
    await sleep(300);
    if (run.opt.cameras > 1) {
      const sels = p.locator('.b-opt.is-on .b-sel');
      for (let j = 0; j < run.colours.length; j++) await sels.nth(j).selectOption(String(cfg.variants[run.colours[j]]));
    }
    await p.locator(ATC).first().click();
    let c;
    for (let t = 0; t < 6; t++) {
      await sleep(2500);
      c = await cartOf(p);
      const gifts = c.items.filter(i => i.properties && i.properties._reward).length;
      if (c.item_count >= run.opt.cameras && gifts === run.opt.gifts.length && t >= 1) break;
    }
    const want = {}; run.colours.forEach(n => { want[cfg.variants[n]] = (want[cfg.variants[n]] || 0) + 1; });
    const got = {}; const gifts = [];
    c.items.forEach(i => {
      if (i.properties && i.properties._reward) gifts.push(i.properties._reward + (i.final_line_price ? `($${i.final_line_price / 100})` : ''));
      else got[i.variant_id] = (got[i.variant_id] || 0) + i.quantity;
    });
    const errs = [];
    Object.keys({ ...want, ...got }).forEach(id => { if ((want[id] || 0) !== (got[id] || 0)) errs.push(`variant ${id}: cart ${got[id] || 0}, chose ${want[id] || 0}`); });
    if (c.total_price !== Math.round(run.opt.total * 100)) errs.push(`total $${c.total_price / 100}, want $${run.opt.total}`);
    if (gifts.slice().sort().join(',') !== run.opt.gifts.slice().sort().join(',')) errs.push(`gifts [${gifts}] want [${run.opt.gifts}]`);
    if (statuses.some(s => s >= 400)) errs.push(`cart requests failed: ${statuses.filter(s => s >= 400).join(',')} (429 = throttled test, rerun slower)`);
    const label = `option ${run.idx + 1} [${run.colours.join(', ')}] -> ${c.item_count} items, $${c.total_price / 100}, gifts ${gifts.join('+') || 'none'}`;
    if (errs.length) { fail++; console.log(`FAIL ${label} :: ${errs.join('; ')}`); } else { pass++; console.log(`ok   ${label}`); }
    if (cfg.screenshotDir && mode === 'smoke') await p.screenshot({ path: `${cfg.screenshotDir}/picker-test-option${run.idx + 1}.png` });
    await ctx.close();
    await sleep(PAUSE);
  }
  console.log(`${pass} pass, ${fail} fail`);
  await b.close();
  process.exit(fail ? 1 : 0);
})().catch(e => { console.error('ERR', e.message); process.exit(2); });
