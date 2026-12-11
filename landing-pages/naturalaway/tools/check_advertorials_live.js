const { chromium, devices } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const path of ['/pages/mites-catchers', '/pages/catchers-not-just-tired']) {
    for (const vp of ['mobile', 'desktop']) {
      const ctx = await b.newContext(vp === 'mobile' ? devices['iPhone 13'] : { viewport: { width: 1440, height: 900 } });
      const p = await ctx.newPage(); const errs = [];
      p.on('pageerror', e => errs.push(e.message));
      await p.goto('https://reclaimnutra.com' + path + '?v=' + Date.now(), { waitUntil: 'networkidle', timeout: 60000 });
      for (let y = 0; y < 30000; y += 800) { await p.evaluate(y => window.scrollTo(0, y), y); await p.waitForTimeout(80); }
      await p.waitForTimeout(800);
      const r = await p.evaluate(() => {
        const imgs = [...document.querySelectorAll('.adv-img img, .adv-reason img, img')];
        return { over: document.documentElement.scrollWidth - innerWidth,
          adv4: imgs.filter(i => i.src.includes('na-adv4')).length,
          broken: imgs.filter(i => i.complete && i.naturalWidth === 0).map(i => i.src.slice(-50)),
          old: imgs.filter(i => /na-adv2-|na-adv-a-/.test(i.src)).length,
          hero: (() => { const i = document.querySelector('.adv-img img'); return i ? Math.round(i.getBoundingClientRect().width) + 'x' + Math.round(i.getBoundingClientRect().height) : null })() };
      });
      let cart = '';
      if (vp === 'mobile') {
        const btn = p.locator('button:has-text("Add to Cart")').first();
        await btn.scrollIntoViewIfNeeded(); await btn.click();
        await p.waitForTimeout(3000);
        cart = await p.evaluate(async () => (await (await fetch('/cart.js')).json()).item_count);
      }
      console.log(path, vp, JSON.stringify(r), 'cart', cart, 'errs', errs.length ? errs : 0);
      await ctx.close();
    }
  }
  await b.close();
})();
