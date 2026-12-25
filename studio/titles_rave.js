const { chromium } = require('playwright');
const out = process.argv[2];
const css = `html{margin:0;background:transparent}body{margin:0;background:transparent;width:1920px;height:1080px;overflow:hidden;position:relative}
.wrap{position:absolute;left:0;right:0;bottom:38px;display:flex;flex-direction:column;align-items:center;text-align:center}
.kn{font-family:'Noto Serif Kannada';font-weight:700;color:#fff8e7;line-height:1.25}
.en{font-family:'DejaVu Serif';font-weight:700;color:#ffe6a8}
.sub{color:#ffd98a}
.sh{text-shadow:0 0 4px #4a1f05,0 0 4px #4a1f05,3px 4px 8px rgba(0,0,0,.85)}
.band{background:linear-gradient(90deg,rgba(55,22,4,0),rgba(55,22,4,.74) 16%,rgba(55,22,4,.74) 84%,rgba(55,22,4,0));padding:12px 170px 16px}
.pin{display:inline-block;width:20px;height:20px;border-radius:50% 50% 50% 0;transform:rotate(-45deg);background:#ffd98a;margin-right:14px;vertical-align:middle;box-shadow:0 0 5px #4a1f05}`;
const big=(kn,en,sub)=>`<div class="wrap"><div class="band"><div class="kn sh" style="font-size:66px">${kn}</div><div class="en sh" style="font-size:40px">${en}</div>${sub?`<div class="kn sh sub" style="font-size:34px;margin-top:6px">${sub}</div>`:''}</div></div>`;
const loc=(kn,en)=>`<div class="wrap"><div class="band"><div class="kn sh" style="font-size:52px"><span class="pin"></span>${kn}</div><div class="en sh" style="font-size:32px">${en}</div></div></div>`;
const step=(kn,en)=>`<div class="wrap"><div class="band"><div class="kn sh" style="font-size:52px">${kn}</div><div class="en sh" style="font-size:32px">${en}</div></div></div>`;
const pages = {
 open: big("ಗೌರಿಯ ಅಡುಗೆ ಮನೆ","Gowri's Kitchen","ಗೌರಿ ಅಜ್ಜಿಯ ರವೆ ಉಂಡೆ · Gowri Ajji's Rave Unde"),
 s1: step("ಹಂತ 1: ತುಪ್ಪ, ಗೋಡಂಬಿ, ದ್ರಾಕ್ಷಿ","Step 1: Ghee, Cashews &amp; Raisins"),
 s2: step("ಹಂತ 2: ರವೆ ಹುರಿಯುವುದು","Step 2: Roasting the Rava"),
 s3: step("ಹಂತ 3: ಹಾಲು ಹಾಕಿ ಉಂಡೆ ಕಟ್ಟುವುದು","Step 3: Milk &amp; Rolling the Unde"),
 end: big("ಗೌರಿಯ ಅಡುಗೆ ಮನೆ","Gowri's Kitchen","ಲೈಕ್ · ಕಮೆಂಟ್ · ಶೇರ್ ಮಾಡಿ ❤️"),
};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
for(const [k,h] of Object.entries(pages)){await p.setContent(`<style>${css}</style>${h}`);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`${out}/${k}.png`,omitBackground:true});}
await b.close();})();
