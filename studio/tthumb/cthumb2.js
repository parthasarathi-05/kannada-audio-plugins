const { chromium } = require('playwright');
const fs = require('fs');
const [d,out,TT,SB] = process.argv.slice(2);
const b = f => 'data:image/jpeg;base64,' + fs.readFileSync(d + '/' + f).toString('base64');
const html = `<style>
html,body{margin:0;width:1080px;height:1920px;overflow:hidden;background:#2a1000}
.g{position:absolute;inset:0;background:url(${b('G.jpg')}) center/cover;filter:brightness(.75)}
.panel{position:absolute;top:0;width:540px;height:1180px;background-size:cover;background-position:center}
.l{left:0;width:1080px;background-image:url(${b('A.jpg')})}
.r{display:none;right:0;background-image:url(${b('P.jpg')})}
.div{display:none;position:absolute;top:0;left:534px;width:12px;height:1180px;background:linear-gradient(#ffe48a,#ffb300);box-shadow:0 0 24px #ffcf40}
.base{position:absolute;top:1174px;left:0;right:0;height:12px;background:linear-gradient(90deg,#ffb300,#ffe48a,#ffb300);box-shadow:0 0 24px #ffcf40}
.shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(40,15,0,0) 52%,rgba(40,15,0,.55) 62%,rgba(40,15,0,.92) 100%)}
.tag{position:absolute;top:1080px;font-size:46px;color:#3a1400;background:#ffd23f;border-radius:40px;padding:4px 30px 10px;box-shadow:0 4px 12px rgba(0,0,0,.5)}
.t1{left:40px}.t2{right:40px}
.top{position:absolute;top:1195px;left:0;right:0;text-align:center}
.kn{font-family:'Noto Serif Kannada';font-weight:700}
.en{font-family:'DejaVu Serif';font-weight:700}
.title{font-size:94px;color:#ffd23f;line-height:1.08;text-shadow:0 0 6px #3a1400,0 0 6px #3a1400,5px 6px 0 #7a2b00,0 0 30px rgba(0,0,0,.6)}
.sub{font-size:54px;color:#fff;text-shadow:0 0 5px #3a1400,3px 3px 6px #000;margin-top:6px}
.bottom{position:absolute;bottom:70px;left:0;right:0;text-align:center}
.pill{display:inline-block;background:#c0392b;color:#fff;border-radius:60px;padding:12px 46px 18px;font-size:58px;box-shadow:0 6px 18px rgba(0,0,0,.5);border:4px solid #ffd23f}
.brand{font-size:56px;color:#fff8e7;margin-top:22px;text-shadow:0 0 5px #3a1400,3px 3px 6px #000}
.brand2{font-size:38px;color:#ffe6a8;text-shadow:0 0 5px #3a1400,3px 3px 6px #000}
.baby{position:absolute;top:36px;right:36px;width:360px;height:360px;border-radius:50%;background:url(${b('B.jpg')}) center/cover;border:10px solid #ffd23f;box-shadow:0 8px 26px rgba(0,0,0,.6)}
.bname{position:absolute;top:400px;right:36px;width:380px;text-align:center;font-size:46px;color:#fff;background:#c0392b;border:4px solid #ffd23f;border-radius:40px;padding:2px 0 8px;box-shadow:0 4px 12px rgba(0,0,0,.5)}
.bank{font-family:'DejaVu Sans';font-weight:700;font-size:34px;color:#ffe6a8;margin-top:14px;text-shadow:0 0 5px #3a1400,2px 2px 5px #000;line-height:1.35}
</style>
<div class="g"></div><div class="panel l"></div><div class="panel r"></div><div class="div"></div><div class="base"></div><div class="shade"></div>
<div class="baby"></div><div class="kn bname">ಪಾಪು ಚಿರಸ್ವಿ</div>
<div class="kn tag t1">ಗೌರಿ ಅಜ್ಜಿ</div><div class="kn tag t2">ಪಾರ್ಥಾ</div>
<div class="top"><div class="kn title">${TT}</div><div class="kn sub">${SB}</div><div class="bank">AIGIRI FOUNDATION · Axis Bank<br>A/c 926020030919814 · IFSC UTIB0003126</div></div>
<div class="bottom"><div class="kn pill">ಶೇರ್ ಮಾಡಿ 🙏</div><div class="kn brand">ಗೌರಿಯ ಅಡುಗೆ ಮನೆ</div><div class="en brand2">Gowri's Kitchen</div></div>`;
(async()=>{const br=await chromium.launch();const p=await br.newPage({viewport:{width:1080,height:1920}});await p.setContent(html);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:out,type:'jpeg',quality:95});await br.close();})();
