#!/usr/bin/env node
/* Exit 0 when the store answers a headless browser with 200 on /cart.js, else 1 (e.g. 429 from bot protection).
   Usage: node store_ok.js https://example.com
   Wait for it in the background:  until node store_ok.js https://example.com; do sleep 120; done */
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  const r = await p.goto(process.argv[2].replace(/\/$/, '') + '/cart.js');
  const s = r.status();
  await b.close();
  console.log('cart.js', s);
  process.exit(s === 200 ? 0 : 1);
})().catch(() => process.exit(1));
