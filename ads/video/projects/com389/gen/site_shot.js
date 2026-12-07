// Tall mobile screenshots of the live product page and home page (for a scroll shot of the current offer).
const { chromium, devices } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 540, height: 960 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true, userAgent: devices['iPhone 13'].userAgent, locale: 'en-US' });
  const p = await ctx.newPage();
  for (const [name, url] of [['product', 'https://comfortorthowear.com/products/comfortwear-ortho-stretch-cushion-shoes-of1'], ['home', 'https://comfortorthowear.com/']]) {
    try {
      await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
      await p.waitForTimeout(7000);
      await p.keyboard.press('Escape');
      await p.screenshot({ path: `site_${name}_top.png` });
      await p.evaluate(async () => { for (let y = 0; y < 3000; y += 400) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 250)); } window.scrollTo(0, 0); });
      await p.waitForTimeout(1500);
      await p.screenshot({ path: `site_${name}_tall.png`, clip: { x: 0, y: 0, width: 540, height: 2800 }, fullPage: true });
      console.log(name, 'ok', await p.title());
    } catch (e) { console.log(name, 'ERR', String(e).slice(0, 200)); }
  }
  await b.close();
})();
