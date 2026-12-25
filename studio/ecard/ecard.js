const { chromium } = require('playwright');
const D = process.argv[2];
const html = `<style>
body{margin:0;width:1080px;height:1920px;background:radial-gradient(circle at 50% 20%,#fff8ec,#f6e2c4 70%,#ecd0a6);font-family:'Noto Sans Kannada','Noto Serif Kannada';color:#3a1c06;position:relative;overflow:hidden}
.t{position:absolute;left:0;right:0;text-align:center}
.h1{top:70px;font-family:'Noto Serif Kannada';font-weight:800;font-size:86px;color:#b0121b}
.h2{top:190px;font-size:40px;font-weight:600;color:#1f3a6b}
.baby{position:absolute;left:280px;top:270px;width:520px;height:520px;border-radius:50%;box-shadow:0 0 0 10px #8fae5d,0 10px 30px rgba(0,0,0,.25)}
.f1{top:820px;font-size:46px;font-weight:700}
.f2{top:885px;font-size:40px;font-weight:600;color:#5a3412}
.cost{top:940px;font-size:92px;font-weight:900;color:#b0121b}
.bank{position:absolute;left:60px;top:1110px;width:560px;font-size:36px;font-family:"DejaVu Sans","Noto Sans Kannada";line-height:1.45}
.bank b{font-family:'DejaVu Sans Mono';font-size:38px;color:#000}
.qr{position:absolute;right:60px;top:1100px;width:380px;height:380px;background:#fff;padding:10px;border-radius:16px;box-shadow:0 6px 18px rgba(0,0,0,.2)}
.qrt{position:absolute;right:60px;top:1500px;width:400px;text-align:center;font-size:30px;font-weight:700;color:#1f3a6b}
.ig{top:1545px;line-height:1.3;font-size:38px;font-weight:700;color:#1f3a6b;font-family:'DejaVu Sans'}
.warn{top:1675px;left:60px;right:60px;font-size:31px;font-weight:600;color:#6b2c00;background:rgba(255,255,255,.6);border-radius:14px;padding:10px 16px}
</style>
<div class="t h1">ಮಗು ಚಿರಸ್ವಿಯನ್ನು ಉಳಿಸಿ 🙏</div>
<div class="t h2">ಅವಳಿಗೆ ಆರೋಗ್ಯಕರ ಜೀವನದ ಅವಕಾಶ ನೀಡಿ</div>
<img class="baby" src="baby.png">
<div class="t f1">SMA ಟೈಪ್ 1 · ಜೋಲ್ಜೆನ್ಸ್ಮಾ ಇಂಜೆಕ್ಷನ್</div>
<div class="t f2">ಒಟ್ಟು ಚಿಕಿತ್ಸಾ ವೆಚ್ಚ</div>
<div class="t cost">₹11 ಕೋಟಿ</div>
<div class="bank"><div style="font-weight:800;font-size:40px;color:#b0121b">ಬ್ಯಾಂಕ್ ವಿವರ</div>
AIGIRI FOUNDATION<br>Axis Bank<br>ಖಾತೆ ಸಂಖ್ಯೆ:<br><b>926020030919814</b><br>IFSC: <b>UTIB0003126</b></div>
<div class="qr"><img src="qr.jpg" style="width:100%;height:100%"></div>
<div class="qrt">UPI ಸ್ಕ್ಯಾನ್ ಮಾಡಿ ಕಳಿಸಿ</div>
<div class="t ig">Instagram<br>@aigiri_foundation  ·  @rithiksha_theseeker</div>
<div class="t warn">ದೇಣಿಗೆ ಕೊಡುವ ಮೊದಲು @aigiri_foundation ಪೇಜ್‌ನಲ್ಲಿ ವಿವರ ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ</div>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
require('fs').writeFileSync(D+'/ecard.html',html);await p.goto('file://'+D+'/ecard.html');await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:D+'/endcard.png'});await b.close();})();
