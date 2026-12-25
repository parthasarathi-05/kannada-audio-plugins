const { chromium } = require('playwright');
const out = process.argv[2];
const css = `html{margin:0;background:transparent}body{margin:0;background:transparent;width:1080px;height:1920px;overflow:hidden;position:relative}
.wrap{position:absolute;left:0;right:0;bottom:430px;display:flex;flex-direction:column;align-items:center;text-align:center}
.kn{font-family:'Noto Serif Kannada';font-weight:700;color:#fff8e7;line-height:1.25}
.en{font-family:'DejaVu Serif';font-weight:700;color:#ffe6a8}
.sub{color:#ffd98a}
.sh{text-shadow:0 0 4px #4a1f05,0 0 4px #4a1f05,3px 4px 8px rgba(0,0,0,.85)}
.band{background:linear-gradient(90deg,rgba(55,22,4,0),rgba(55,22,4,.78) 12%,rgba(55,22,4,.78) 88%,rgba(55,22,4,0));padding:14px 90px 18px}`;
const big=(kn,en,sub)=>`<div class="wrap"><div class="band"><div class="kn sh" style="font-size:72px">${kn}</div><div class="en sh" style="font-size:44px">${en}</div>${sub?`<div class="kn sh sub" style="font-size:46px;margin-top:8px">${sub}</div>`:''}</div></div>`;
const step=(kn,en)=>`<div class="wrap"><div class="band"><div class="kn sh" style="font-size:52px">${kn}</div><div class="en sh" style="font-size:32px">${en}</div></div></div>`;
const pages = {
 open: big("ಗೌರಿಯ ಅಡುಗೆ ಮನೆ","Gowri's Kitchen","ರಾಯರ ಕಥೆ · ಭಾಗ 2 🙏"),
 c1: step("ಕಥೆ 1: ಉರಿಯುವ ಗಂಧ 🔥","Story 1: The Burning Sandal Paste"),
 c2: step("ವರುಣ ಮಂತ್ರ · ತಂಪಾದ ಗಂಧ 💧","The Varuna Mantra Cools It"),
 c3: step("ಕಥೆ 2: ಥಾಮಸ್ ಮನ್ರೋ","Story 2: Sir Thomas Munro, around 1800"),
 c4: step("ಮನ್ರೋಗೆ ರಾಯರ ದರ್ಶನ ✨","Rayaru Appears to Munro"),
 c5: step("ಕಥೆ 3: ಅಪ್ಪಣಾಚಾರ್ಯರು","Story 3: Appanacharya"),
 c6: step("ಬೃಂದಾವನದಿಂದ ರಾಯರ ಧ್ವನಿ 🙏","Rayaru's Voice from the Brindavana"),
 end: `<div class="wrap"><div class="band"><div class="kn sh" style="font-size:72px">ಗೌರಿಯ ಅಡುಗೆ ಮನೆ</div><div class="en sh" style="font-size:44px">Gowri's Kitchen</div><div class="kn sh sub" style="font-size:46px;margin-top:8px">ಗುರುವಾರ · ರಾಯರ ದಿನ 🙏</div></div></div>`,
};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [k,h] of Object.entries(pages)){await p.setContent(`<style>${css}</style>${h}`);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`${out}/${k}.png`,omitBackground:true});}
await b.close();})();
