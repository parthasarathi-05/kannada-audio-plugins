const { chromium } = require('playwright');
const [bg, out] = [process.argv[2], process.argv[3]];
const fs = require('fs');
const b64 = fs.readFileSync(bg).toString('base64');
const html = `<style>
html,body{margin:0;width:1080px;height:1920px;overflow:hidden}
.bg{position:absolute;inset:0;background:url(data:image/jpeg;base64,${b64}) center/cover}
.shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(40,15,0,.25) 0%,rgba(40,15,0,0) 20%,rgba(40,15,0,0) 48%,rgba(40,15,0,.9) 100%)}
.top{position:absolute;top:1170px;left:0;right:0;text-align:center}
.kn{font-family:'Noto Serif Kannada';font-weight:700}
.en{font-family:'DejaVu Serif';font-weight:700}
.title{font-size:100px;color:#ffd23f;line-height:1.15;text-shadow:0 0 6px #3a1400,0 0 6px #3a1400,5px 6px 0 #7a2b00,0 0 30px rgba(0,0,0,.6)}
.sub{font-size:54px;color:#fff;text-shadow:0 0 5px #3a1400,3px 3px 6px #000;margin-top:6px}
.bottom{position:absolute;bottom:150px;left:0;right:0;text-align:center}
.pill{display:inline-block;background:#c0392b;color:#fff;border-radius:60px;padding:12px 46px 18px;font-size:58px;box-shadow:0 6px 18px rgba(0,0,0,.5);border:4px solid #ffd23f}
.brand{font-size:56px;color:#fff8e7;margin-top:22px;text-shadow:0 0 5px #3a1400,3px 3px 6px #000}
.brand2{font-size:38px;color:#ffe6a8;text-shadow:0 0 5px #3a1400,3px 3px 6px #000}
</style>
<div class="bg"></div><div class="shade"></div>
<div class="top"><div class="kn title">ಜಜ್ಜಿದ ಟೊಮೆಟೊ ಸಾರು</div><div class="en sub">ಅಜ್ಜಿ ಶೈಲಿ · ಕಲ್ಲಲ್ಲಿ ಜಜ್ಜಿದ ಮಸಾಲೆ 🍅</div></div>
<div class="bottom"><div class="kn pill">ಅಜ್ಜಿ &amp; ಪಾರ್ಥಾ ಸ್ಪೆಷಲ್</div><div class="kn brand">ಗೌರಿಯ ಅಡುಗೆ ಮನೆ</div><div class="en brand2">Gowri's Kitchen</div></div>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});await p.setContent(html);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:out,type:'jpeg',quality:95});await b.close();})();
