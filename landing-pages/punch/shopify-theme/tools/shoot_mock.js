#!/usr/bin/env node
/* Screenshots the static mocks (run tools/render_mock.js first) at iPhone 13 and 1440px and reports
   sideways scroll and tap targets under 44px.   node tools/shoot_mock.js */
const path = require('path');
const { chromium, devices } = require('playwright');
const OUT = path.join(__dirname, '..', '..', 'screenshots');
const url = (f) => 'file://' + path.join(__dirname, f);

(async () => {
  const browser = await chromium.launch();
  const views = [['mobile', { ...devices['iPhone 13'] }], ['desktop', { viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 }]];
  for (const [view, opts] of views) {
    for (const [file, name] of [['mock.html', 'mock'], ['mock-home.html', 'mock-home'], ['mock-collection.html', 'mock-collection']]) {
      const ctx = await browser.newContext(opts);
      const page = await ctx.newPage();
      const errors = [];
      page.on('pageerror', (e) => errors.push(e.message));
      await page.goto(url(file), { waitUntil: 'load' });
      await page.evaluate(async () => {
        document.querySelectorAll('img[loading="lazy"]').forEach((i) => { i.loading = 'eager'; });
        await Promise.all(Array.from(document.images).map((i) => (i.complete ? null : new Promise((r) => { i.onload = i.onerror = r; }))));
        await document.fonts.ready;
      });
      const report = await page.evaluate(() => {
        const small = [];
        document.querySelectorAll('a, button, summary, input:not([type=hidden])').forEach((el) => {
          if (el.closest('[hidden]') || el.getAttribute('aria-hidden') === 'true' || el.closest('.sticky-atc')) return;
          const r = el.getBoundingClientRect();
          if (!r.width || !r.height) return;
          if (r.height < 43.5 || r.width < 43.5) small.push((el.className || el.tagName) + ' ' + Math.round(r.width) + 'x' + Math.round(r.height));
        });
        return { overflow: document.documentElement.scrollWidth - window.innerWidth, small: Array.from(new Set(small)),
          fonts: [document.fonts.check('16px "Bebas Neue"'), document.fonts.check('16px "Schibsted Grotesk"')] };
      });
      console.log(view, name, JSON.stringify(report), errors.length ? 'JS errors: ' + errors.join('; ') : '');
      await page.addStyleTag({ content: '.sticky-atc{display:none}' });
      await page.screenshot({ path: path.join(OUT, `${name}-${view}.png`), fullPage: true });
      await page.screenshot({ path: path.join(OUT, `${name}-top-${view}.png`) });
      await page.addStyleTag({ content: '.sticky-atc{display:flex}' });
      if (name === 'mock') {
        await page.evaluate(() => window.scrollTo(0, 1600));
        await page.waitForTimeout(500);
        await page.screenshot({ path: path.join(OUT, `mock-sticky-${view}.png`) });
        const sticky = await page.evaluate(() => document.getElementById('sticky-atc').classList.contains('on'));
        await page.evaluate(() => window.scrollTo(0, 0));
        await page.click('[data-open-cart]');
        await page.waitForTimeout(400);
        const drawer = await page.evaluate(() => ({ open: !document.getElementById('cart-drawer').hidden, kits: document.querySelector('[data-cart-inner]').dataset.kits,
          overflow: document.documentElement.scrollWidth - window.innerWidth }));
        console.log(view, 'sticky on after scroll:', sticky, 'drawer:', JSON.stringify(drawer));
        await page.screenshot({ path: path.join(OUT, `mock-cart-${view}.png`) });
      }
      await ctx.close();
    }
  }
  await browser.close();
})();
