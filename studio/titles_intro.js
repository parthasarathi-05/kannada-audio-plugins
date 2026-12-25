const { chromium } = require('playwright');
const out = process.argv[2];
const css = `html{margin:0;background:transparent}body{margin:0;background:transparent;width:1344px;height:768px;zoom:1.42857;overflow:hidden;position:relative}
.wrap{position:absolute;left:0;right:0;display:flex;flex-direction:column;align-items:center;text-align:center}
.kn{font-family:'Noto Serif Kannada';font-weight:700;color:#fff8e7}
.en{font-family:'DejaVu Serif';font-weight:700;color:#ffe6a8}
.sh{text-shadow:0 0 3px #4a1f05,0 0 3px #4a1f05,2px 3px 6px rgba(0,0,0,.85),0 0 18px rgba(0,0,0,.5)}
.band{background:linear-gradient(90deg,rgba(60,25,5,0),rgba(60,25,5,.72) 18%,rgba(60,25,5,.72) 82%,rgba(60,25,5,0));padding:10px 120px 14px}
.pin{display:inline-block;width:14px;height:14px;border-radius:50% 50% 50% 0;transform:rotate(-45deg);background:#ffd98a;margin-right:10px;vertical-align:middle;box-shadow:0 0 4px #4a1f05}`;
const pages = {
 open: `<div class="wrap" style="top:250px"><div class="band"><div class="kn sh" style="font-size:64px">ಗೌರಿಯ ಅಡುಗೆ ಮನೆ</div><div class="en sh" style="font-size:42px;margin-top:2px">Gauri's Kitchen</div><div class="kn sh" style="font-size:36px;margin-top:14px;color:#ffd98a">ಪಾರ್ಥ ಮತ್ತು ಗೌರಿ ಅಜ್ಜಿ · Meet Partha &amp; Gauri Ajji</div></div></div>`,
 place: `<div class="wrap" style="top:610px"><div class="band"><div class="kn sh" style="font-size:40px"><span class="pin"></span>ಮಳವಳ್ಳಿ, ಮಂಡ್ಯ ಜಿಲ್ಲೆ</div><div class="en sh" style="font-size:26px">Malavalli, Mandya District</div></div></div>`,
 end: `<div class="wrap" style="top:548px"><div class="band"><div class="kn sh" style="font-size:56px">ಗೌರಿಯ ಅಡುಗೆ ಮನೆ</div><div class="en sh" style="font-size:38px">Gauri's Kitchen</div></div></div>`,
};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
for(const [k,h] of Object.entries(pages)){await p.setContent(`<style>${css}</style>${h}`);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`${out}/${k}.png`,omitBackground:true});}
await b.close();})();
