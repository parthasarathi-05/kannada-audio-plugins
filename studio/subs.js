const { chromium } = require('playwright');
const fs=require('fs');
const lines=JSON.parse(fs.readFileSync(process.argv[2],'utf8')); const out=process.argv[3];
const css=`html,body{margin:0;background:transparent;width:1920px;height:1080px;overflow:hidden;position:relative}
.w{position:absolute;left:0;right:0;bottom:262px;text-align:center}
.b{display:inline-block;background:rgba(0,0,0,.55);border-radius:14px;padding:6px 26px 10px}
.kn{font-family:'Noto Sans Kannada';font-weight:700;font-size:44px;color:#fff;line-height:1.3}
.en{font-family:'DejaVu Sans';font-size:28px;color:#ffe9a8}`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
for(let i=0;i<lines.length;i++){const [kn,en]=lines[i];await p.setContent(`<style>${css}</style><div class="w"><div class="b"><div class="kn">${kn}</div><div class="en">${en}</div></div></div>`);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`${out}/s${i}.png`,omitBackground:true});}
await b.close();})();
