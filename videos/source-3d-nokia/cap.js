// caption strip 1080x420 transparent PNG frames
const {chromium}=require('playwright');const fs=require('fs');
const N=+process.argv[2],W=JSON.parse(fs.readFileSync('v/words.json'));
const L=JSON.parse(fs.readFileSync('lines.json'));// [[nWords,[hot idx],[break idx]],...]
const f=w=>fs.readFileSync(`node_modules/@fontsource/figtree/files/figtree-latin-${w}-normal.woff2`,'base64');
let i=0;const G=L.map(([n,h,br])=>{const g=W.slice(i,i+n).map((x,k)=>({...x,h:h.includes(k),br:(br||[]).includes(k)}));i+=n;return g});
G.forEach((g,k)=>{g.end=k+1<G.length?Math.min(G[k+1][0].s-.03,g[g.length-1].e+.5):1e9});
if(i!=W.length)console.log('WORD COUNT',i,W.length);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:420}});
await p.setContent(`<style>${[400,800].map(w=>`@font-face{font-family:G;font-weight:${w};src:url(data:font/woff2;base64,${f(w)})}`).join('')}
body{margin:0;background:transparent;font:400 72px/1.22 G;color:#33507F;text-align:center}#c{height:420px;display:flex;flex-direction:column;justify-content:center;letter-spacing:-1px}
.w{display:inline-block;margin:0 9px}.n{font-weight:800;color:#0A1C40}.h{font-weight:800;color:#0A1C40;position:relative;padding:0 12px;margin:0 6px}
.h i{position:absolute;inset:4px 0 0;border:3px solid #124191;background:#1241911f;transform-origin:0 50%}.h i:before,.h i:after{content:'';position:absolute;width:12px;height:12px;border-radius:50%;background:#124191}.h i:before{left:-7px;top:-7px}.h i:after{right:-7px;bottom:-7px}
.h b{position:relative}</style><div id=c></div>`);
await p.evaluate(G=>{window.G=G.map(g=>g.w)&&G},G.map(g=>({w:[...g],end:g.end})));
for(let k=0;k<N;k++){await p.evaluate(t=>{const g=G.filter(g=>t>=g.w[0].s-.03&&t<g.end).pop();let h='';if(g){const o=Math.max(0,1-(g.end-t)/.12);
let cur=-1;g.w.forEach((w,i)=>{if(t>=w.s-.03)cur=i});
h=`<div style="opacity:${1-o};filter:blur(${o*8}px)">`+g.w.map((w,i)=>{if(i>cur)return '';const a=Math.min(1,(t-w.s+.03)/.12);const e=`opacity:${a};filter:blur(${(1-a)*9}px)`;
return (w.br?'<br>':'')+(w.h?`<span class="w h" style="${e}"><i style="transform:scaleX(${a})"></i><b>${w.w}</b></span>`:`<span class="w ${i==cur?'n':''}" style="${e}">${w.w}</span>`)}).join('')+'</div>'}
document.getElementById('c').innerHTML=h},k/30);
await p.screenshot({path:`cap/${String(k).padStart(4,'0')}.png`,omitBackground:true})}
await b.close()})()
