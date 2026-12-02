const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1700, height: 1700 } });
  await p.goto('file://' + path.resolve(__dirname, 'gallery.html')); await p.waitForTimeout(2500);
  const out = path.resolve(__dirname, '../images');
  for (const [id, name] of [['kit','g-kit'],['thigh','g-thigh'],['arm','g-arm'],['gu','g-guarantee']]) await (await p.$('#'+id)).screenshot({ path: `${out}/solasculpt-${name}.jpg`, type: 'jpeg', quality: 88 });
  await (await p.$('#logo')).screenshot({ path: `${out}/solasculpt-logo.png`, omitBackground: true });
  await (await p.$('#fav')).screenshot({ path: `${out}/solasculpt-favicon.png`, omitBackground: true });
  const bp = await b.newPage({ viewport: { width: 400, height: 400 } }); await bp.goto('file://' + path.resolve(__dirname, 'badge.svg')); await bp.waitForTimeout(800);
  await bp.screenshot({ path: `${out}/solasculpt-badge-30.png`, omitBackground: true, clip: {x:0,y:0,width:400,height:400} });
  await b.close();
})();
