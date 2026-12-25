// Vertical (1080x1920) overlays for the Hanuman Chalisa Short.
// usage: node vshort_subs.js <subs.json> <outdir>
const { chromium } = require('playwright');
const fs = require('fs');
const items = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const out = process.argv[3];
const css = `html,body{margin:0;background:transparent}body{width:1080px;height:1920px;overflow:hidden;position:relative}
.sh{text-shadow:0 0 5px #3a1400,0 0 5px #3a1400,3px 4px 8px rgba(0,0,0,.9)}
.top{position:absolute;left:0;right:0;top:250px;text-align:center}
.t1{font-family:'Noto Serif Kannada';font-weight:700;font-size:84px;color:#ffd23f}
.t2{font-family:'DejaVu Serif';font-weight:700;font-size:40px;color:#fff8e7;margin-top:6px}
.t3{font-family:'Noto Sans Kannada';font-weight:700;font-size:34px;color:#ffe6a8;margin-top:8px}
.verse{position:absolute;left:40px;right:40px;top:1260px;text-align:center;background:rgba(55,22,4,.62);border-radius:28px;padding:22px 20px 26px;border:2px solid rgba(255,210,63,.55)}
.lab{font-family:'Noto Sans Kannada';font-weight:700;font-size:32px;color:#ffd98a;margin-bottom:6px}
.kn{font-family:'Noto Serif Kannada';font-weight:700;font-size:50px;color:#fff8e7;line-height:1.38}
.end{position:absolute;left:0;right:0;top:1290px;text-align:center}
.e1{font-family:'Noto Serif Kannada';font-weight:700;font-size:72px;color:#ffd23f}
.e2{font-family:'Noto Sans Kannada';font-weight:700;font-size:46px;color:#fff8e7;margin-top:10px}`;
const pages = {
  top: `<div class="top"><div class="t1 sh">ಶ್ರೀ ಹನುಮಾನ್ ಚಾಲೀಸಾ 🙏</div><div class="t2 sh">Gowri Ajji &amp; Partha</div><div class="t3 sh">ಗೌರಿಯ ಅಡುಗೆ ಮನೆ · Gowri's Kitchen</div></div>`,
  end: `<div class="end"><div class="e1 sh">ಜೈ ಹನುಮಾನ್ 🙏</div><div class="e2 sh">ಲೈಕ್ · ಕಮೆಂಟ್ · ಶೇರ್ ಮಾಡಿ ❤️</div></div>`,
};
for (const it of items) {
  const lab = it.label ? `<div class="lab">${it.label}</div>` : '';
  const l2 = it.l2 ? `<div class="kn">${it.l2}</div>` : '';
  pages[it.id] = `<div class="verse">${lab}<div class="kn">${it.l1}</div>${l2}</div>`;
}
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const [k, h] of Object.entries(pages)) {
    await p.setContent(`<style>${css}</style>${h}`);
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: `${out}/${k}.png`, omitBackground: true });
  }
  await b.close();
})();
