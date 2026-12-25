// YouTube banner 2560x1440; key content inside the centred 1546x423 safe area.
// usage: node banner.js <dir> <out.jpg> [guides]
const { chromium } = require('playwright');
const path = require('path');
const dir = process.argv[2], out = process.argv[3], guides = process.argv[4] === 'guides';
const fs = require('fs');
const b64 = f => 'data:image/jpeg;base64,' + fs.readFileSync(path.join(dir, f)).toString('base64');
const bg = b64('f58.jpg'), card = b64('card.jpg');
const html = `<style>
html,body{margin:0}body{width:2560px;height:1440px;overflow:hidden;position:relative;background:#2a1205}
.bg{position:absolute;inset:-40px;background:url('${bg}') center/cover;filter:blur(7px) brightness(.5) saturate(1.1)}
.tint{position:absolute;inset:0;background:radial-gradient(ellipse at center,rgba(60,24,6,.15) 0%,rgba(40,14,3,.75) 75%)}
.band{position:absolute;left:0;right:0;top:470px;height:500px;background:linear-gradient(90deg,rgba(90,32,8,0),rgba(90,32,8,.55) 22%,rgba(90,32,8,.55) 78%,rgba(90,32,8,0));
 border-top:4px solid rgba(255,210,63,.55);border-bottom:4px solid rgba(255,210,63,.55)}
.safe{position:absolute;left:507px;top:508px;width:1546px;height:423px;display:flex;align-items:center;gap:56px}
.card{width:520px;height:400px;border-radius:34px;border:7px solid #ffd23f;background:url('${card}') center top/cover;box-shadow:0 14px 40px rgba(0,0,0,.6);flex:none}
.txt{display:flex;flex-direction:column;justify-content:center}
.sh{text-shadow:0 0 6px #3a1400,0 0 6px #3a1400,5px 6px 0 #7a2b00,0 0 30px rgba(0,0,0,.6)}
.t1{font-family:'Noto Serif Kannada';font-weight:700;font-size:118px;color:#ffd23f;line-height:1.15;white-space:nowrap}
.t2{font-family:'DejaVu Serif';font-weight:700;font-size:62px;color:#fff8e7;margin-top:2px}
.t3{font-family:'Noto Sans Kannada';font-weight:700;font-size:46px;color:#ffe6a8;margin-top:14px}
.t4{font-family:'Noto Sans Kannada';font-weight:700;font-size:34px;color:#fff;margin-top:12px;background:#c0392b;border:3px solid #ffd23f;border-radius:40px;padding:4px 26px 10px;align-self:flex-start}
.g{position:absolute;border:3px dashed #0f0}
</style>
<div class="bg"></div><div class="tint"></div><div class="band"></div>
<div class="safe"><div class="card"></div><div class="txt">
<div class="t1 sh">ಗೌರಿಯ ಅಡುಗೆ ಮನೆ</div>
<div class="t2 sh">Gowri's Kitchen</div>
<div class="t3 sh">ಅಜ್ಜಿ ಕೈ ರುಚಿ · ಹಳ್ಳಿ ಪ್ರೀತಿ ❤️</div>
<div class="t4">📍 ಮಳವಳ್ಳಿ, ಮಂಡ್ಯ · ಪ್ರತಿ ವಾರ ಹೊಸ ವಿಡಿಯೋ 🍲</div>
</div></div>
${guides ? '<div class="g" style="left:507px;top:508px;width:1546px;height:423px"></div><div class="g" style="left:0;top:508px;width:2560px;height:423px;border-color:#f0f"></div>' : ''}`;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 2560, height: 1440 } });
  await p.setContent(html, { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: out, type: 'jpeg', quality: 92 });
  await b.close();
})();
