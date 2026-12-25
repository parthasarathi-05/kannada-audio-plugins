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
 open: big("ಗೌರಿಯ ಅಡುಗೆ ಮನೆ","Gowri's Kitchen","ಕ್ರಿಸ್ಮಸ್ ಕಥೆ 🎄"),
 c1: step("✨ ಅಜ್ಜಿ ಹೇಳೋ ಸುಂದರ ಕಥೆ","Ajji's beautiful story"),
 c2: step("⭐ ಬೆತ್ಲೆಹೇಮ್ · ಬಹಳ ವರ್ಷಗಳ ಹಿಂದೆ","Bethlehem, long ago"),
 c3: step("🐄 ದನದ ಕೊಟ್ಟಿಗೆಯ ಗೋದಲಿಯಲ್ಲಿ ಜನನ","Born in a manger, not a palace"),
 c4: step("✨ ದೇವದೂತರ ಸಂತೋಷ · 🐑 ಕುರುಬರ ಭೇಟಿ · ⭐ ನಕ್ಷತ್ರ","Angels rejoiced · shepherds came · a star shone"),
 c5: step("🤝 ಸಹಾಯ · 🙏 ಕ್ಷಮೆ · 🕊️ ಶಾಂತಿ, ದಯೆ","Help the poor · forgive · live in peace"),
 c6: step("❤️ ಪ್ರೀತಿ ಹಂಚಿದಾಗಲೇ ನಿಜವಾದ ಸಂತೋಷ","True joy comes from sharing love"),
 c7: step("🎄 ಪ್ರೀತಿ · ಕರುಣೆ · ಕ್ಷಮೆ · ಸಂತೋಷ ಹಂಚುವ ಹಬ್ಬ","A festival of sharing love, kindness, forgiveness and joy"),
 c8: step("🕊️ ಪ್ರೀತಿ · ಶಾಂತಿ · ಸಂತೋಷ · ಸಮೃದ್ಧಿ","Love · peace · joy · prosperity"),
 end: big("ಗೌರಿಯ ಅಡುಗೆ ಮನೆ","Gowri's Kitchen","ಕ್ರಿಸ್ಮಸ್ ಹಬ್ಬದ ಶುಭಾಶಯಗಳು 🎄"),
};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [k,h] of Object.entries(pages)){await p.setContent(`<style>${css}</style>${h}`);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`${out}/${k}.png`,omitBackground:true});}
await b.close();})();
