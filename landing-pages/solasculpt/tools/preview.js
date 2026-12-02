// usage: node preview.js URL OUTPREFIX  -> desktop + iPhone 13 full-page screenshots, overflow check, console errors
const { chromium, devices } = require('playwright');
const [,, url, out] = process.argv;
(async () => {
  const b = await chromium.launch();
  for (const [mode, opts] of [['desktop', { viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 }], ['mobile', devices['iPhone 13']]]) {
    const ctx = await b.newContext(opts); const p = await ctx.newPage(); const errs = [];
    p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); }); p.on('pageerror', e => errs.push(String(e)));
    const r = await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 }); await p.waitForTimeout(4000);
    for (let i = 0; i < 30; i++) { await p.mouse.wheel(0, 900); await p.waitForTimeout(150); }
    await p.waitForTimeout(1500);
    const info = await p.evaluate(() => ({ title: document.title, overflow: document.documentElement.scrollWidth - innerWidth, h1: document.querySelector('h1')?.innerText, sections: document.querySelectorAll('main section').length, liquidErr: (document.body.innerText.match(/Liquid error[^\n]*/g) || []).slice(0, 5) }));
    console.log(mode, r.status(), JSON.stringify(info), errs.slice(0, 5));
    await p.screenshot({ path: `${out}-${mode}.png`, fullPage: true });
    await ctx.close();
  }
  await b.close();
})();
