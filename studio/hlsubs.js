// Big Kannada subtitles with a highlighted key phrase. usage: node hlsubs.js lines.json outdir
const { chromium } = require('playwright'); const fs=require('fs');
const {L}=JSON.parse(fs.readFileSync(process.argv[2])); const out=process.argv[3];
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(let i=0;i<L.length;i++){const [,, ,kn,key]=L[i]; let h=esc(kn); if(key) h=h.replace(esc(key),`<span style="color:#FFD23F">${esc(key)}</span>`);
await p.setContent(`<html><body style="margin:0;background:transparent"><div style="position:absolute;bottom:110px;left:40px;right:40px;text-align:center"><span style="display:inline-block;font-family:'Noto Sans Kannada';font-weight:700;font-size:60px;line-height:1.38;color:#fff;background:rgba(0,0,0,.62);padding:14px 30px;border-radius:22px;text-shadow:0 3px 6px #000">${h}</span></div></body></html>`);
await p.screenshot({path:`${out}/l${String(i).padStart(2,'0')}.png`,omitBackground:true});}
await b.close();})();
