const { chromium } = require('playwright');
const fs=require('fs');const [bg,out]=[process.argv[2],process.argv[3]];
const b64=fs.readFileSync(bg).toString('base64');
const html=`<style>
html,body{margin:0;width:1280px;height:720px;overflow:hidden}
.bgblur{position:absolute;inset:0;background:url(data:image/jpeg;base64,${b64}) center/cover;filter:blur(18px) brightness(.55)}.bg{position:absolute;left:0;top:0;width:760px;height:720px;background:url(data:image/jpeg;base64,${b64}) 50% center/auto 760px no-repeat;box-shadow:12px 0 30px rgba(0,0,0,.6)}
.shade{position:absolute;left:760px;right:0;top:0;bottom:0;background:linear-gradient(180deg,rgba(70,25,0,.55),rgba(40,12,0,.8))}
.box{position:absolute;left:760px;right:0;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center}
.kn{font-family:'Noto Serif Kannada';font-weight:700}.en{font-family:'DejaVu Serif';font-weight:700}
.title{font-size:104px;color:#ffd23f;line-height:1.1;text-shadow:0 0 6px #3a1400,0 0 6px #3a1400,5px 6px 0 #7a2b00,0 0 30px rgba(0,0,0,.6)}
.sub{font-size:34px;color:#fff;text-shadow:0 0 5px #3a1400,3px 3px 6px #000;margin:4px 0 26px}
.pill{display:inline-block;background:#c0392b;color:#fff;border-radius:50px;padding:8px 28px 14px;font-size:38px;box-shadow:0 6px 18px rgba(0,0,0,.5);border:4px solid #ffd23f}
.brand{font-size:44px;color:#fff8e7;margin-top:22px;text-shadow:0 0 5px #3a1400,3px 3px 6px #000}
.brand2{font-size:30px;color:#ffe6a8;text-shadow:0 0 5px #3a1400,3px 3px 6px #000}
</style><div class="bgblur"></div><div class="shade"></div><div class="bg"></div>
<div class="box"><div class="kn title" style="font-size:92px">ಗೌರಿಯ<br>ಅಡುಗೆ ಮನೆ</div><div class="en sub">Meet Gowri Ajji &amp; Partha 👋</div><div class="kn pill">📍 ಮಳವಳ್ಳಿ, ಮಂಡ್ಯ</div><div class="en brand" style="font-size:40px">Gowri's Kitchen</div><div class="kn brand2" style="font-size:32px;margin-top:6px">ಸ್ವಾಗತ! 🙏</div></div>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});await p.setContent(html);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:out,type:'jpeg',quality:95});await b.close();})();
