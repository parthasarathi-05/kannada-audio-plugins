// Renders one transparent 1920x1080 PNG per verse block (bottom band, Kannada).
// usage: node verse_subs.js <subs.json> <outdir>
// subs.json: [{"id":"v01","label":"ದೋಹಾ 1","l1":"...","l2":"..."}, ...]
const { chromium } = require('playwright');
const fs = require('fs');
const items = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const out = process.argv[3];
const css = `html,body{margin:0;background:transparent}body{width:1920px;height:1080px;overflow:hidden;position:relative}
.wrap{position:absolute;left:0;right:0;bottom:34px;display:flex;justify-content:center}
.band{background:linear-gradient(90deg,rgba(55,22,4,0),rgba(55,22,4,.72) 14%,rgba(55,22,4,.72) 86%,rgba(55,22,4,0));padding:10px 160px 14px;text-align:center}
.lab{font-family:'Noto Sans Kannada';font-weight:700;font-size:26px;color:#ffd98a;letter-spacing:1px}
.kn{font-family:'Noto Serif Kannada';font-weight:700;font-size:44px;color:#fff8e7;line-height:1.32;text-shadow:0 0 4px #4a1f05,0 0 4px #4a1f05,3px 4px 8px rgba(0,0,0,.85)}`;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  for (const it of items) {
    const lab = it.label ? `<div class="lab">${it.label}</div>` : '';
    const l2 = it.l2 ? `<div class="kn">${it.l2}</div>` : '';
    await p.setContent(`<style>${css}</style><div class="wrap"><div class="band">${lab}<div class="kn">${it.l1}</div>${l2}</div></div>`);
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: `${out}/${it.id}.png`, omitBackground: true });
  }
  await b.close();
})();
