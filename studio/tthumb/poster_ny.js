const {chromium}=require('playwright');const fs=require('fs');
const [art,out]=process.argv.slice(2);
const b64=fs.readFileSync(art).toString('base64');
const html=`<html><body style="margin:0"><div style="position:relative;width:1080px;height:1350px;background:url(data:image/png;base64,${b64}) center/cover">
<div style="position:absolute;top:0;left:0;right:0;height:300px;background:linear-gradient(rgba(20,10,40,.82),rgba(20,10,40,0))"></div>
<div style="position:absolute;bottom:0;left:0;right:0;height:360px;background:linear-gradient(rgba(40,15,5,0),rgba(40,15,5,.92) 55%)"></div>
<div style="position:absolute;top:40px;width:100%;text-align:center;font-family:'Noto Sans Kannada';font-weight:700;color:#ffd54a;font-size:70px;white-space:nowrap;text-shadow:0 4px 14px rgba(0,0,0,.7)">ಹೊಸ ವರ್ಷದ ಶುಭಾಶಯಗಳು</div>
<div style="position:absolute;top:150px;width:100%;text-align:center;font-family:'DejaVu Serif';font-weight:700;color:#fff;font-size:84px;letter-spacing:10px;text-shadow:0 4px 14px rgba(0,0,0,.7)">✨ 2027 ✨</div>
<div style="position:absolute;bottom:150px;width:100%;text-align:center;font-family:'Noto Sans Kannada';font-weight:700;color:#fff;font-size:46px;text-shadow:0 3px 10px rgba(0,0,0,.8)">ಗೌರಿ ಅಜ್ಜಿ ಮತ್ತು ಪಾರ್ಥನಿಂದ ❤️</div>
<div style="position:absolute;bottom:78px;width:100%;text-align:center;font-family:'DejaVu Serif';font-weight:700;color:#ffd54a;font-size:46px">Partha with Gowri's Kitchen</div>
<div style="position:absolute;bottom:26px;width:100%;text-align:center;font-family:'Noto Sans Kannada';color:#fff;font-size:32px">ಅಜ್ಜಿಯ ಕಥೆ, ಮೊಮ್ಮಗನ ಪ್ರಪಂಚ</div>
</div></body></html>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});await p.setContent(html);await p.waitForTimeout(400);await p.screenshot({path:out,type:'jpeg',quality:93});await b.close();})();
