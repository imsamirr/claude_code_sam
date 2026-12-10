// Render brand-kit/logo/*.svg to transparent PNGs, plus a preview sheet.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const dir = process.argv[2], preview = process.argv[3];
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.svg'))) {
    const svg = fs.readFileSync(path.join(dir, f), 'utf8');
    const w = +svg.match(/width="(\d+)"/)[1], h = +svg.match(/height="(\d+)"/)[1];
    await p.setViewportSize({ width: w, height: h });
    await p.setContent(`<html><body style="margin:0;background:transparent">${svg}</body></html>`);
    await p.screenshot({ path: path.join(dir, f.replace('.svg', '.png')), omitBackground: true, clip: { x: 0, y: 0, width: w, height: h } });
  }
  const tile = (f, bg) => `<div style="background:${bg};padding:24px;margin:8px;display:inline-block"><img src="data:image/svg+xml;base64,${fs.readFileSync(path.join(dir, f)).toString('base64')}" style="height:80px"></div>`;
  await p.setViewportSize({ width: 1400, height: 600 });
  await p.goto('about:blank');
  await p.setContent(`<body style="margin:10px;font-family:sans-serif">` +
    tile('naturalaway-logo.svg', '#fff') + tile('naturalaway-logo-green.svg', '#EDF9FF') +
    tile('naturalaway-logo-reverse.svg', '#08673B') + tile('naturalaway-logo-white.svg', '#033E22') +
    tile('naturalaway-mark.svg', '#fff') + tile('naturalaway-mark-white.svg', '#08673B') + '</body>');
  await p.waitForTimeout(300);
  await p.screenshot({ path: preview, fullPage: true });
  await b.close();
})();
