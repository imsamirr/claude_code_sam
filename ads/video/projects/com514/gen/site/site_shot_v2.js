// v2 (2026-12-15): narrow (320 css px) capture at 4x so the price/HSA block and the guarantee line wrap and can be shown big and sharp.
const { chromium, devices } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 320, height: 900 }, deviceScaleFactor: 4, isMobile: true, hasTouch: true, userAgent: devices['iPhone 13'].userAgent, locale: 'en-US' });
  const p = await ctx.newPage();
  await p.goto('https://comfortorthowear.com/products/comfortwear-ortho-stretch-cushion-shoes-of1', { waitUntil: 'domcontentloaded', timeout: 60000 });
  await p.waitForTimeout(7000); await p.keyboard.press('Escape');
  await p.evaluate(async () => { for (let y = 0; y < 4000; y += 300) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 200)); } window.scrollTo(0, 0); });
  await p.waitForTimeout(1500);
  await p.evaluate(() => { for (const e of document.querySelectorAll('body *')) { const ps = getComputedStyle(e).position; if (ps === 'fixed' || ps === 'sticky') e.style.setProperty('display', 'none', 'important'); } });   // sticky Select Options bar covered the HSA line
  await p.waitForTimeout(500);
  await p.screenshot({ path: process.argv[2] + '/product_narrow_tall.png', clip: { x: 0, y: 0, width: 320, height: 3200 }, fullPage: true });
  const boxes = await p.evaluate(() => {
    const out = {};
    const find = (re) => { const els = [...document.querySelectorAll('body *')].filter(e => e.children.length < 6 && re.test(e.innerText || '') && e.offsetHeight > 0 && e.offsetHeight < 260); els.sort((a, b) => a.innerText.length - b.innerText.length); const r = els[0] && els[0].getBoundingClientRect(); return r ? [r.x, r.y + window.scrollY, r.width, r.height, els[0].innerText.slice(0, 160)] : null; };
    out.guarantee = find(/Feel the difference in 30 days/i); out.hsa = find(/HSA\/FSA eligible/i); out.price = find(/\$59\.95/); out.title = find(/Ortho Stretch Cushion Shoes/);
    return out;
  });
  console.log(JSON.stringify(boxes)); console.log(await p.title());
  await b.close();
})();
