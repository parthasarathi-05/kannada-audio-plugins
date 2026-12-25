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
 open: big("ಗೌರಿಯ ಅಡುಗೆ ಮನೆ","Gowri's Kitchen","ಭಾನುವಾರದ ಬಾಡೂಟ 🍗"),
 c1: step("ನಾಟಿ ಕೋಳಿ + ಅರಿಶಿನ, ಉಪ್ಪು","Wash the country chicken with turmeric & salt"),
 c2: step("ಒಣಮೆಣಸು · ಧನಿಯಾ · ಮೆಣಸು · ಜೀರಿಗೆ","Roast: dry chilli, coriander, pepper, cumin"),
 c3: step("ಚಕ್ಕೆ · ಲವಂಗ · ಗಸಗಸೆ","Cinnamon, cloves, poppy seeds"),
 c4: step("ಈರುಳ್ಳಿ · ಒಣಕೊಬ್ಬರಿ · ಬೆಳ್ಳುಳ್ಳಿ","Then onion, dry coconut, garlic"),
 c5: step("ಕೊತ್ತಂಬರಿ ಜೊತೆ ನುಣ್ಣಗೆ ರುಬ್ಬಿ","Grind smooth with coriander leaves"),
 c6: step("ಈರುಳ್ಳಿ, ಕರಿಬೇವು + ಕೋಳಿ ಬಾಡಿಸಿ","Fry onion, curry leaves, then chicken"),
 c7: step("ಮಸಾಲೆ + ನೀರು + ಉಪ್ಪು · ಬೇಯೋವರೆಗೆ ಕುದಿಸಿ","Masala, water, salt: boil till cooked"),
 c8: step("ಬಿಸಿ ಮುದ್ದೆ + ನಾಟಿ ಕೋಳಿ ಸಾರು 😋","Hot ragi mudde with naati koli saaru"),
 end: `<div class="wrap"><div class="band"><div class="kn sh" style="font-size:72px">ಗೌರಿಯ ಅಡುಗೆ ಮನೆ</div><div class="en sh" style="font-size:44px">Gowri's Kitchen</div><div class="kn sh sub" style="font-size:46px;margin-top:8px">ಮಂಡ್ಯದ ಅಜ್ಜಿ ಅಡುಗೆ ❤️</div></div></div>`,
};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [k,h] of Object.entries(pages)){await p.setContent(`<style>${css}</style>${h}`);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`${out}/${k}.png`,omitBackground:true});}
await b.close();})();
