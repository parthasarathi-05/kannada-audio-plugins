// Bold "punch word" PNGs for the 2-second pacing style.
// usage: node words.js <outdir> <json list of words>
// writes w<i>.png (normal) and w<i>b.png (10% bigger, for the pop frame)
const { chromium } = require('playwright');
const [out, list] = process.argv.slice(2);
const words = JSON.parse(list);
const css = `html,body{margin:0;background:transparent;width:1080px;height:1920px;overflow:hidden;position:relative}
.w{position:absolute;left:0;right:0;top:1085px;display:flex;justify-content:center}
.t{font-family:'Noto Serif Kannada','DejaVu Sans';font-weight:800;color:#ffe03a;
 -webkit-text-stroke:3px #2a0f00;paint-order:stroke fill;
 text-shadow:0 0 6px #2a0f00,0 0 10px #2a0f00,5px 6px 0 #b3361b,0 8px 24px rgba(0,0,0,.6);
 transform-origin:50% 60%;white-space:nowrap;line-height:1.2;
 background:rgba(25,10,0,.72);border:4px solid #ffd23f;border-radius:34px;padding:2px 40px 14px;box-shadow:0 8px 22px rgba(0,0,0,.55)}`;
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (let i = 0; i < words.length; i++) {
    for (const [suf, sc] of [['', 1], ['b', 1.12]]) {
      const fs = words[i].length > 12 ? 80 : 98;
      await p.setContent(`<style>${css}</style><div class="w"><div class="t" style="font-size:${fs}px;transform:scale(${sc})">${words[i]}</div></div>`);
      await p.evaluate(() => document.fonts.ready);
      await p.screenshot({ path: `${out}/w${i}${suf}.png`, omitBackground: true });
    }
  }
  await b.close();
})();
