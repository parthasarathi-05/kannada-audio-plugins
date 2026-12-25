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
 open: big("ಗೌರಿಯ ಅಡುಗೆ ಮನೆ","Gowri's Kitchen","ನಮ್ಮ ಮಳವಳ್ಳಿ · ಮದ್ದೂರು ಸ್ಪೆಷಲ್ ❤️"),
 c1: step("ಮಂಡ್ಯ ಜಿಲ್ಲೆ: 7 ತಾಲೂಕು","Mandya district: 7 taluks"),
 c2: step("🌊 ಗಗನಚುಕ್ಕಿ ಜಲಪಾತ · ಮಳವಳ್ಳಿ ತಾಲೂಕು","Gaganachukki falls · Malavalli taluk"),
 c3: step("⚡ ಶಿವನಸಮುದ್ರ 1902: ಏಷ್ಯಾದ ಮೊದಲ<br>ಜಲವಿದ್ಯುತ್ ಕೇಂದ್ರಗಳಲ್ಲಿ ಒಂದು","Shivanasamudra 1902: one of Asia's first hydro-power stations"),
 c4: step("🏞️ ಮುತ್ತತ್ತಿ · ಶಿಂಷಾ ಜಲಪಾತ","Muthathi · Shimsha falls"),
 c5: step("📜 1799: ಮಳವಳ್ಳಿ ಯುದ್ಧ · ಟಿಪ್ಪು ಸುಲ್ತಾನ್","1799: Battle of Malavalli"),
 c6: step("ಮದ್ದೂರು ಹೆಸರು ಹೇಗೆ ಬಂತು? 🤔","How did Maddur get its name?"),
 c7: step("💥 ಮದ್ದೂರು = ಮದ್ದುಗುಂಡುಗಳ ಊರು (ಜನಪದ ಕಥೆ)","Maddur: 'town of ammunition', as the story goes"),
 c8: step("😋 ಮದ್ದೂರು ವಡೆ","Famous Maddur vade"),
 end: big("ಗೌರಿಯ ಅಡುಗೆ ಮನೆ","Gowri's Kitchen","ನಿಮ್ಮ ಊರಿನ ಸ್ಪೆಷಲ್ ಕಾಮೆಂಟ್ ಮಾಡಿ 💬"),
};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [k,h] of Object.entries(pages)){await p.setContent(`<style>${css}</style>${h}`);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`${out}/${k}.png`,omitBackground:true});}
await b.close();})();
