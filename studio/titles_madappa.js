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
 open: big("ಗೌರಿಯ ಅಡುಗೆ ಮನೆ","Gowri's Kitchen","ಕಡೇ ಕಾರ್ತಿಕ · ಮಾದಪ್ಪನ ಕಥೆ 🪔"),
 c1: step("🪔 ಕಡೇ ಕಾರ್ತಿಕ ಸೋಮವಾರ · ಅಮಾವಾಸ್ಯೆ","Last Karthika Monday · Amavasya"),
 c2: step("⛰️ ಲಕ್ಷಾಂತರ ಭಕ್ತರು ಮಾದಪ್ಪನ ಬೆಟ್ಟಕ್ಕೆ","Lakhs of Devotees Go to MM Hills"),
 c3: step("👶 ಉತ್ತರಾಜಮ್ಮನ ದಿವ್ಯ ಮಗು","Born to Mother Uttarajamma"),
 c4: step("🌾 ಸುತ್ತೂರು · ಕುಂದೂರು ಮಠದಲ್ಲಿ ಬಾಲ್ಯ","Childhood at Suttur \&amp; Kunduru Mathas"),
 c5: step("✨ ಶ್ರವಣನ ಮಾಯೆಯಿಂದ ಋಷಿಗಳ ರಕ್ಷಣೆ","Freeing the Sages from Shravana"),
 c6: step("🐅 ಏಳು ಮಲೆಯ ಮಧ್ಯೆ · ಹುಲಿ ವಾಹನ","Seven Hills \&amp; the Tiger Vahana"),
 c7: step("🔥 ಕಡೇ ಕಾರ್ತಿಕ: ಮಹಾಜ್ಯೋತಿ ದರ್ಶನ","Kade Karthika: Maha Jyothi Darshana"),
 end: `<div class="wrap"><div class="band"><div class="kn sh" style="font-size:72px">ಗೌರಿಯ ಅಡುಗೆ ಮನೆ</div><div class="en sh" style="font-size:44px">Gowri's Kitchen</div><div class="kn sh sub" style="font-size:46px;margin-top:8px">ಉಘೇ ಉಘೇ ಮಾದಪ್ಪ 🙏</div></div></div>`,
};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [k,h] of Object.entries(pages)){await p.setContent(`<style>${css}</style>${h}`);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`${out}/${k}.png`,omitBackground:true});}
await b.close();})();
