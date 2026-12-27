// caption strip 1080x420 transparent PNG frames
const {chromium}=require('playwright');const fs=require('fs');
const N=+process.argv[2],W=JSON.parse(fs.readFileSync('v/words.json'));
const L=JSON.parse(fs.readFileSync('lines.json'));// [[nWords,[hot idx],[break idx]],...]
const TH=t=>['#4A5168','#0B0F22','#1428A0','#1428A01c'];const H=JSON.parse(fs.readFileSync('hud.json'));const svgp=f=>fs.readFileSync('logo/'+f+'.svg','utf8').match(/ d="([^"]+)"/)[1];const LG={a:svgp('apple'),s:svgp('samsung')};
const f=w=>fs.readFileSync(`node_modules/@fontsource/figtree/files/figtree-latin-${w}-normal.woff2`,'base64');
let i=0;const G=L.map(([n,h,br])=>{const g=W.slice(i,i+n).map((x,k)=>({...x,h:h.includes(k),br:(br||[]).includes(k)}));i+=n;return g});
G.forEach((g,k)=>{g.end=k+1<G.length?Math.min(G[k+1][0].s-.03,g[g.length-1].e+.5):1e9});
if(i!=W.length)console.log('WORD COUNT',i,W.length);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:330}});
await p.setContent(`<style>${[400,800].map(w=>`@font-face{font-family:G;font-weight:${w};src:url(data:font/woff2;base64,${f(w)})}`).join('')}
body{margin:0;background:transparent;font:400 72px/1.22 G;color:var(--a);text-align:center}#hud{height:112px;margin:0 90px;border-radius:34px;background:#0E1016;color:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 34px;font:800 62px/1 G}#hud .m{text-align:center;font:800 36px/1.15 G}#hud .m small{display:block;font:400 24px/1.3 G;color:#A9B0C4}#hud .s{display:flex;align-items:center;gap:22px}#c{height:195px;display:flex;flex-direction:column;justify-content:center;letter-spacing:-1px}
.w{display:inline-block;margin:0 9px}.n{font-weight:800;color:var(--b)}.h{font-weight:800;color:var(--b);position:relative;padding:0 12px;margin:0 6px}
.h i{position:absolute;inset:4px 0 0;border:3px solid var(--c);background:var(--d);transform-origin:0 50%}.h i:before,.h i:after{content:'';position:absolute;width:12px;height:12px;border-radius:50%;background:var(--c)}.h i:before{left:-7px;top:-7px}.h i:after{right:-7px;bottom:-7px}
.h b{position:relative}</style><div id=hw style="height:120px"></div><div id=c></div>`);
await p.evaluate(v=>{window.H=v[0];window.LG=v[1]},[H,LG]);await p.evaluate(G=>{window.G=G.map(g=>g.w)&&G},G.map(g=>({w:[...g],end:g.end})));
const only=process.argv[3]?process.argv[3].split(',').map(Number):null,O=+(process.argv[4]||0);for(let k=0;k<N;k++){if(only?!only.includes(k):k%3!=O)continue;await p.evaluate(v=>['a','b','c','d'].forEach((x,i)=>document.body.style.setProperty('--'+x,v[i])),TH(k/30));await p.evaluate(t=>{const g=G.filter(g=>t>=g.w[0].s-.03&&t<g.end).pop();let h='';if(g){const o=Math.max(0,1-(g.end-t)/.12);
let cur=-1;g.w.forEach((w,i)=>{if(t>=w.s-.03)cur=i});
h=`<div style="opacity:${1-o};filter:blur(${o*8}px)">`+g.w.map((w,i)=>{if(i>cur)return '';const a=Math.min(1,(t-w.s+.03)/.12);const e=`opacity:${a};filter:blur(${(1-a)*9}px)`;
return (w.br?'<br>':'')+(w.h?`<span class="w h" style="${e}"><i style="transform:scaleX(${a})"></i><b>${w.w}</b></span>`:`<span class="w ${i==cur?'n':''}" style="${e}">${w.w}</span>`)}).join('')+'</div>'}
document.getElementById('c').innerHTML=h;const H=window.H;let u='';const q=Math.min(1,Math.max(0,(t-H.show[0])/.25))*Math.min(1,Math.max(0,(H.show[1]-t)/.2));if(q>0){const r=H.r.filter(r=>t>=r[0]-.06).pop()||H.r[0];const n=a=>a.filter(x=>t>=x).length;const pk=a=>{const x=a.filter(x=>t>=x).pop();return x===undefined?1:1+.5*Math.exp(-7*(t-x))*Math.cos(14*(t-x))};const sc=(a)=>`<span style="color:#FFC421;display:inline-block;transform:scale(${pk(a)})">${n(a)}</span>`;const g=(d,w)=>`<svg width=${w} viewBox="${w>60?'0 9.3 24 5.4':'0 0 24 24'}"><path fill="#fff" d="${d}"/></svg>`;u=`<div id=hud style="opacity:${q};transform:translateY(${(1-q)*-40}px)"><div class=s>${g(LG.a,52)}${sc(H.a)}</div><div class=m>ROUND ${r[1]} · ${r[2]}<small>${r[3]}</small></div><div class=s>${sc(H.s)}${g(LG.s,150)}</div></div>`}document.getElementById('hw').innerHTML=u},k/30);
await p.screenshot({path:`cap/${String(k).padStart(4,'0')}.png`,omitBackground:true})}
await b.close()})()
