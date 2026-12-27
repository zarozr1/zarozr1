const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:600,height:760}});
const F=`<style>@font-face{font-family:F;src:url(data:font/ttf;base64,${fs.readFileSync('inter700.ttf','base64')})}*{box-sizing:border-box}body{margin:0;font-family:F}</style>`;
const g=[['#FFC421','M20 30h60v40H20zM20 30l30 24 30-24'],['#35C46A','M30 20c-8 6-8 14-4 24 6 14 16 24 30 30 10 4 18 4 24-4l-14-14-8 6c-8-4-14-10-18-18l6-8z'],['#FF7A45','M50 16a34 34 0 100 68 34 34 0 000-68M50 30v22l14 8'],['#4FC3F7','M18 30h18l6-8h16l6 8h18v46H18zM50 40a12 12 0 100 24 12 12 0 000-24'],['#B388FF','M40 70V26l36-8v44M40 70a10 8 0 11-20 0 10 8 0 0120 0M76 62a10 8 0 11-20 0 10 8 0 0120 0'],['#F06292','M22 22h56v56H22zM22 40h56M38 16v14M62 16v14'],['#FFD54F','M20 28h24l8 8h28v38H20z'],['#80CBC4','M50 16a34 34 0 100 68 34 34 0 000-68M16 50h68M50 16c-20 20-20 48 0 68M50 16c20 20 20 48 0 68'],['#90A4AE','M50 34a16 16 0 100 32 16 16 0 000-32M50 14v14M50 72v14M14 50h14M72 50h14M25 25l10 10M65 65l10 10M75 25L65 35M35 65L25 75']];
const ic=g.map(([c,d])=>`<div style="display:flex;align-items:center;justify-content:center"><svg width=130 height=130 viewBox="0 0 100 100"><path d="${d}" fill="none" stroke="${c}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/></svg></div>`).join('');
await p.setContent(F+`<div style="width:600px;height:760px;background:linear-gradient(#2F7BE8,#0B2C7A);color:#fff;display:flex;flex-direction:column">
<div style="display:flex;justify-content:space-between;padding:22px 28px;font-size:44px;align-items:center"><span style="letter-spacing:4px">▂▄▆█</span><span style="font-size:56px">10:08</span><span style="border:5px solid #fff;border-radius:8px;width:70px;height:36px;padding:4px"><i style="display:block;background:#fff;height:100%;width:80%"></i></span></div>
<div style="flex:1;display:grid;grid-template-columns:repeat(3,1fr);padding:0 20px">${ic}</div>
<div style="display:flex;justify-content:space-between;padding:16px 30px 24px;font-size:42px;background:#0006"><span>Menu</span><span>Names</span></div></div>`);
await p.screenshot({path:'tex/nk.png'});
await b.close()})()
