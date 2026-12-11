// Lays StefanBrain's copy (copy.json) over the Kie.ai visuals (out/*.png) and renders the 5 infographics at 900x900.
// usage: node render.js   (from landing-pages/naturalaway/infographics)  -> ../images/na-info1..5.jpg
// Words come only from copy.json; this file is layout.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const C = JSON.parse(fs.readFileSync('copy.json', 'utf8'));
const OUT = path.resolve('out');
const img = n => 'file://' + OUT + '/' + n + '.png';
const FONT = 'file://' + path.resolve('../gen/fonts/Figtree.ttf');
const G = '#08673B', GD = '#033E22', Y = '#F9C904', CREAM = '#FBF6EC', INK = '#0B3D24', SKY = '#3BA9E0';
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
const br = a => (Array.isArray(a) ? a : [a]).map(esc).join('<br>');

const ICON = {
  leaf: '<path d="M14 46c0-22 14-32 34-32 0 22-10 34-32 34M14 46l18-18"/>',
  calendar: '<rect x="12" y="16" width="40" height="34" rx="4"/><path d="M12 26h40M22 11v9M42 11v9"/><path d="M21 34h4M30 34h4M39 34h4M21 42h4M30 42h4" stroke-width="4"/>',
  kidpet: '<circle cx="23" cy="30" r="10"/><path d="M19 29h0M27 29h0" stroke-width="4"/><path d="M19 34q4 3 8 0"/><path d="M36 26q4-8 10-6l4 8q-2 12-10 14-6-2-6-10"/><path d="M41 30h0M47 30h0" stroke-width="4"/>',
  nospray: '<path d="M22 24h14v26H22zM24 24v-6h10v6M34 18h8l2 4M44 14l4-2M46 20h4"/><path d="M12 12l40 40"/>',
  magnifier: '<circle cx="27" cy="27" r="14"/><path d="M37 37l13 13"/><ellipse cx="27" cy="28" rx="4" ry="5"/><path d="M23 25l-4-3M31 25l4-3M23 29h-5M31 29h5M23 32l-4 3M31 32l4 3"/>',
  shield: '<path d="M32 10l18 7v12c0 12-8 20-18 25-10-5-18-13-18-25V17z"/><path d="M24 32l6 6 11-12"/>',
  moon: '<path d="M44 40A18 18 0 0 1 26 14a18 18 0 1 0 18 26z"/>',
  hand: '<rect x="14" y="20" width="20" height="28" rx="4"/><path d="M34 34l10-6q4-2 6 2l-10 10q-4 4-10 4"/>',
};
const icon = (k, size = 74) => `<svg width="${size}" height="${size}" viewBox="0 0 64 64" fill="none" stroke="${INK}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">${ICON[k] || ICON.leaf}</svg>`;
const tick = (s = 46) => `<svg width="${s}" height="${s}" viewBox="0 0 48 48"><circle cx="24" cy="24" r="22" fill="#3FB27F"/><path d="M14 25l7 7 13-15" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>`;

const base = `@font-face{font-family:F;src:url(${FONT})}*{box-sizing:border-box;margin:0;padding:0}
body{width:900px;height:900px;overflow:hidden;font-family:F,sans-serif;color:${INK};-webkit-font-smoothing:antialiased}
.h{font-weight:850;letter-spacing:-.02em;line-height:1.04;text-align:center;color:${GD}}`;

function g1(c) {
  const rows = c.rows.map(r => `<div class="row">${icon(r.icon)}<div class="t">${br(r.lines)}</div></div>`).join('');
  return `<style>${base}body{background:#FAFAFC}.p{position:absolute;left:0;top:40px;width:470px;height:820px;background:#FAFAFC url(${img('g1-prod')}) center/contain no-repeat}
  .list{position:absolute;left:470px;top:30px;width:410px}.row{display:flex;align-items:center;gap:22px;height:140px;border-bottom:1.5px solid #D9E3DC}
  .row:last-child{border:0}.row svg{flex:none;border:2.6px solid ${INK};border-radius:50%;padding:12px;width:100px;height:100px}
  .t{font-size:30px;font-weight:750;line-height:1.18}</style><div class="p"></div><div class="list">${rows}</div>`;
}
function g2(c) {
  const st = c.steps.map((s, i) => `<div class="sw"><div class="n">${i + 1}</div><div class="st"><div class="ph" style="background-image:url(${img('g2-s' + (i + 1))})"></div>
  <div class="cap"><b>${esc(s.label)}</b><span>${br(s.lines)}</span></div></div></div>`).join('');
  return `<style>${base}body{background:${CREAM}}.h{font-size:64px;margin:34px 0 0}
  .row{position:absolute;left:28px;right:28px;top:226px;display:flex;gap:14px}.sw{position:relative;flex:1}.st{position:relative;height:620px;border:3px solid ${G};border-radius:140px 140px 26px 26px;overflow:hidden;background:#fff}
  .ph{position:absolute;inset:0 0 170px;background-size:cover;background-position:center}
  .n{position:absolute;z-index:2;left:50%;top:-2px;transform:translate(-50%,-50%);width:64px;height:64px;border-radius:50%;background:${G};color:#fff;font-size:38px;font-weight:850;display:grid;place-items:center;border:4px solid ${CREAM}}
  .cap{position:absolute;left:10px;right:10px;bottom:10px;height:158px;background:#fff;border-radius:22px;text-align:center;padding-top:16px}
  .cap b{display:block;font-size:42px;font-weight:900;color:${GD};letter-spacing:-.01em}.cap span{display:block;font-size:24px;font-weight:600;line-height:1.2;margin-top:6px}
  .stw{position:absolute;top:226px;left:0;right:0}</style><div class="h">${br(c.headline)}</div><div class="row" style="top:250px">${st}</div>`;
}
function g3(c) {
  const p = c.panels.map((t, i) => `<div class="pn"><div class="ph" style="background-image:url(${img('g3-p' + (i + 1))})"></div>
  <div class="m" style="background-image:url(${img('g3-m' + (i + 1))})"></div><div class="cap"><i>${i + 1}</i><span>${br(t)}</span></div></div>`).join('');
  return `<style>${base}body{background:#fff}.h{font-size:62px;margin-top:30px}
  .grid{position:absolute;left:30px;right:30px;top:200px;bottom:26px;display:grid;grid-template-columns:1fr 1fr;gap:18px}
  .pn{position:relative;background:#F3F5F4;border-radius:22px;overflow:hidden}.ph{position:absolute;inset:0 0 98px;background-size:cover;background-position:center}
  .m{position:absolute;right:16px;top:46px;width:118px;height:118px;border-radius:50%;border:4px solid #fff;box-shadow:0 4px 14px rgba(0,0,0,.18);background-size:cover;background-position:center}
  .cap{position:absolute;left:10px;right:10px;bottom:10px;height:88px;background:#fff;border-radius:16px;display:flex;align-items:center;gap:12px;padding:0 14px}
  .cap i{font-style:normal;flex:none;width:40px;height:40px;border-radius:50%;background:${G};color:#fff;font-weight:850;font-size:22px;display:grid;place-items:center}
  .cap span{font-size:23px;font-weight:650;line-height:1.18}</style><div class="h">${br(c.headline)}</div><div class="grid">${p}</div>`;
}
function g4(c) {
  const pos = [[150, 330, 'l'], [750, 330, 'r'], [120, 545, 'l'], [780, 545, 'r'], [170, 760, 'l'], [730, 760, 'r']];
  const pl = c.places.map((p, i) => {
    const [x, y] = pos[i];
    return `<div class="pc" style="left:${x - 85}px;top:${y - 95}px"><div class="ci" style="background-image:url(${img('g4-' + p.img)})"></div><div class="lb">${esc(p.label)}</div></div>
    <svg class="ln" width="900" height="900"><line x1="${x}" y1="${y - 10}" x2="450" y2="${520 + (y - 545) * 0.45}" stroke="${G}" stroke-width="2" opacity=".55"/><circle cx="${x + (450 - x) * 0.42}" cy="${y - 10 + ((520 + (y - 545) * 0.45) - (y - 10)) * 0.42}" r="5" fill="${G}"/></svg>`;
  }).join('');
  return `<style>${base}body{background:${CREAM}}.h{font-size:62px;margin-top:30px;font-family:F}.sub{text-align:center;font-size:28px;font-weight:600;margin-top:10px}
  .ln{position:absolute;left:0;top:0;z-index:0}.glow{position:absolute;left:450px;top:520px;width:420px;height:420px;transform:translate(-50%,-50%);border-radius:50%;
  background:repeating-radial-gradient(circle,rgba(59,169,224,.16) 0 2px,transparent 2px 34px);}
  .card{position:absolute;z-index:2;left:450px;top:520px;width:300px;height:300px;transform:translate(-50%,-50%);background:url(${img('g4-card')}) center/138% no-repeat;-webkit-mask-image:radial-gradient(closest-side,#000 72%,transparent 98%);mix-blend-mode:multiply}
  .pc{position:absolute;z-index:3;width:170px;text-align:center}.ci{width:170px;height:170px;border-radius:50%;border:4px solid ${G};background-size:cover;background-position:center;background-color:#fff}
  .lb{font-size:26px;font-weight:750;margin-top:6px}</style><div class="h">${br(c.headline)}</div><div class="sub">${esc(c.sub)}</div><div class="glow"></div>${pl}<div class="card"></div>`;
}
function g5(c) {
  const cols = c.columns;  // [ours, a1, a2, a3]
  const pics = ['g4-card', 'g5-wash', 'g5-spray', 'g5-purifier'];
  const head = cols.map((n, i) => `<div class="hc${i ? '' : ' us'}"><div class="ph" style="background-image:url(${img(pics[i])})"></div><div class="cn">${esc(n)}</div></div>`).join('');
  const rows = c.rows.map(r => `<div class="tr"><div class="rl">${esc(r.label)}</div>${r.cells.map((v, i) =>
    `<div class="td${i ? '' : ' us'}">${v === true || v === '✓' ? tick(i ? 40 : 46) : esc(v)}</div>`).join('')}</div>`).join('');
  return `<style>${base}body{background:${CREAM}}.h{font-size:42px;margin-top:28px}.sub{text-align:center;font-size:28px;font-weight:750;margin-top:8px}
  .t{position:absolute;left:24px;right:24px;top:150px}.hr,.tr{display:grid;grid-template-columns:200px 172px repeat(3,1fr)}
  .hr{align-items:end}.hr>div:first-child{}.hc{text-align:center;padding:0 6px 10px}.hc .ph{height:140px;border-radius:14px;background-size:cover;background-position:center;margin:0 6px 10px}
  .hc.us .ph{background-size:150%;}.cn{font-size:24px;font-weight:800;line-height:1.1;color:${GD}}
  .us{background:${G};color:#fff}.hc.us{border-radius:22px 22px 0 0;padding-top:14px}.hc.us .cn{color:#fff;font-size:23px}
  .tr{border-top:1.5px solid #CFD8D2;min-height:104px}.rl{display:flex;align-items:center;font-size:22px;font-weight:750;line-height:1.2;padding-right:8px}
  .td{display:flex;align-items:center;justify-content:center;text-align:center;font-size:19px;font-weight:550;line-height:1.2;padding:6px}
  .td.us{font-size:26px;font-weight:850;color:#BFF0D6}.tr:last-child .td.us{border-radius:0 0 22px 22px}</style>
  <div class="h">${esc(c.headline)}</div><div class="sub">${esc(c.sub)}</div><div class="t"><div class="hr"><div></div>${head}</div>${rows}</div>`;
}

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 900, height: 900 }, deviceScaleFactor: 1 });
  const only = process.argv[2];
  for (const [k, f] of Object.entries({ g1, g2, g3, g4, g5 })) {
    if (only && only !== k) continue;
    const tmp = path.resolve('_render.html');
    fs.writeFileSync(tmp, `<!doctype html><meta charset=utf-8>${f(C[k])}`);
    await p.goto('file://' + tmp, { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(300);
    const file = path.resolve(`../images/na-info${k.slice(1)}.jpg`);
    await p.screenshot({ path: file, type: 'jpeg', quality: 92 });
    console.log('wrote', file);
    fs.unlinkSync(tmp);
  }
  await b.close();
})();
