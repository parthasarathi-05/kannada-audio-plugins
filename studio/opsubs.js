const { chromium } = require('playwright');
const lines=["ಅಜ್ಜಿ, ಇವತ್ತು ಯಾವ ಕಥೆ ಹೇಳ್ತೀಯಾ?","ಇವತ್ತು ಒಂದು ಅದ್ಭುತವಾದ ಕಥೆ ಹೇಳ್ತೀನಿ ಕಂದಾ!","ಹಾಗಾದ್ರೆ ಶುರು ಮಾಡು ಅಜ್ಜಿ!"];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(let i=0;i<lines.length;i++){await p.setContent(`<html><body style="margin:0;background:transparent"><div style="position:absolute;bottom:120px;left:50px;right:50px;text-align:center"><span style="display:inline-block;font-family:'Noto Sans Kannada';font-weight:700;font-size:64px;line-height:1.35;color:#fff;background:rgba(0,0,0,.6);padding:14px 30px;border-radius:22px;text-shadow:0 3px 6px #000">${lines[i]}</span></div></body></html>`);
await p.screenshot({path:process.argv[2]+'/s'+i+'.png',omitBackground:true});}
await b.close();})();
