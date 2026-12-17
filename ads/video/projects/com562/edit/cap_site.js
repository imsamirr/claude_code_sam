const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 430, height: 932 }, deviceScaleFactor: 2.5 });
  await p.goto('https://comfortorthowear.com/', { waitUntil: 'networkidle', timeout: 90000 }).catch(e => console.log('goto', e.message));
  await p.waitForTimeout(4000);
  for (const sel of ['button[aria-label*="lose"]', '.klaviyo-close-form', '[aria-label="Close dialog"]']) { try { await p.click(sel, { timeout: 1500 }); } catch (e) {} }
  await p.screenshot({ path: 'stock/site/home_top.png' });
  await p.screenshot({ path: 'stock/site/home_full.png', fullPage: true });
  console.log(await p.evaluate(() => document.body.innerText.slice(0, 1500)));
  await b.close();
})();
