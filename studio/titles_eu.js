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
 open: big("ಗೌರಿಯ ಅಡುಗೆ ಮನೆ","Gowri's Kitchen","ಏಕಾದಶಿ ಉಪವಾಸ ಯಾಕೆ? 🙏"),
 c1: step("ಏಕಾದಶಿ: ವಿಷ್ಣುವಿಗೆ ಪ್ರಿಯವಾದ ದಿನ","A day dear to Vishnu"),
 c2: step("15 ದಿನಕ್ಕೊಮ್ಮೆ ಹೊಟ್ಟೆಗೆ ರಜೆ 🍃","A rest day for the stomach every 15 days"),
 c3: step("ದಶಮಿ ರಾತ್ರಿ: ಹಗುರ ಊಟ","Dashami night: a light meal"),
 c4: step("ಏಕಾದಶಿ: ಹಣ್ಣು · ಹಾಲು · ಮಜ್ಜಿಗೆ · ನೀರು 💧","Ekadashi: fruit, milk, buttermilk, water"),
 c5: step("ದ್ವಾದಶಿ ಬೆಳಿಗ್ಗೆ: ಪಾರಣೆ","Dwadashi morning: break the fast"),
 c6: step("ವಿಜ್ಞಾನ ಏನು ಹೇಳುತ್ತೆ? 🔬","What does science say?"),
 c7: step("ಹೊಟ್ಟೆಗೆ ವಿಶ್ರಾಂತಿ · ಸಕ್ಕರೆ ಹಿಡಿತಕ್ಕೆ ಸಹಾಯ","Rest for digestion · may help blood sugar"),
 c8: step("ದೇಹ ಸ್ವಚ್ಛತೆ (ಆಟೋಫ್ಯಾಜಿ): ಇನ್ನೂ ಅಧ್ಯಯನ ನಡೀತಿದೆ","Autophagy: still being studied"),
 c9: step("ಮಕ್ಕಳು · ಸಕ್ಕರೆ ಕಾಯಿಲೆ · ಗರ್ಭಿಣಿಯರು: ಡಾಕ್ಟರ್ ಕೇಳಿ 🩺","Children, diabetics, pregnant women: ask a doctor"),
 end: `<div class="wrap"><div class="band"><div class="kn sh" style="font-size:72px">ಗೌರಿಯ ಅಡುಗೆ ಮನೆ</div><div class="en sh" style="font-size:44px">Gowri's Kitchen</div><div class="kn sh sub" style="font-size:46px;margin-top:8px">ವೈಕುಂಠ ಏಕಾದಶಿ ಶುಭಾಶಯಗಳು 🙏</div></div></div>`,
};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [k,h] of Object.entries(pages)){await p.setContent(`<style>${css}</style>${h}`);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`${out}/${k}.png`,omitBackground:true});}
await b.close();})();
