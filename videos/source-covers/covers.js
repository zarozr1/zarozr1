// Covers for reels 4-6. Needs base.js and the drawing helpers of source-wa/wa_s.js loaded first (render.js does both).
const PC=s=>`<bdi dir="ltr">${s}</bdi>`;
const mouth={...mouths,flat:`<path d="M-46 172H46" stroke="${Y}" stroke-width="22" stroke-linecap="round"/>`};
const door=`<g filter="url(#s)"><path d="M-216 -302L-428 -356V354L-216 302Z" fill="url(#d)" stroke="url(#d)" stroke-width="40" stroke-linejoin="round"/></g><circle cx="-402" cy="0" r="19" fill="${K}"/>`;
const ph=({dx=0,dy=0,m='smile',frame=B,inside=K,extra=''})=>at(612,1268,.785,`<g transform="rotate(5)"><rect x="-224" y="-354" width="448" height="708" rx="82" fill="${frame}" filter="url(#s)"/><rect x="-188" y="-318" width="376" height="636" rx="48" fill="${inside}"/><g transform="translate(5 -70)">${eyes(1,dx,dy)}${mouth[m]}</g>${extra}${door}</g>`);
const cell=(k,c)=>`<g transform="translate(-8 222)"><rect x="-96" y="-46" width="192" height="92" rx="24" fill="none" stroke="#fff" stroke-width="12"/><rect x="106" y="-18" width="16" height="36" rx="7" fill="#fff"/><rect x="-78" y="-28" width="${156*k}" height="56" rx="12" fill="${c}"/></g>`;
const cable=`<path d="M590 1530V1960" stroke="${K}" stroke-width="26"/><rect x="548" y="1520" width="84" height="80" rx="18" fill="${K}"/>${[1665,1770,1875].map(y=>`<circle cx="590" cy="${y}" r="16" fill="${Y}"/>`).join('')}`;
const gauge=at(905,1395,.72,`<circle r="165" fill="#fff" stroke="${K}" stroke-width="18" filter="url(#s)"/><path d="M-105 30A110 110 0 0 1 105 30" stroke="${R}" stroke-width="28" fill="none" stroke-linecap="round"/><g transform="rotate(-62)"><path d="M0 34V-88" stroke="${K}" stroke-width="18" stroke-linecap="round"/></g><circle cy="34" r="22" fill="${K}"/>`);
const tag=(x,y,r,c,f,s)=>at(x,y,1,`<rect x="-98" y="-54" width="196" height="108" rx="36" fill="${c}" filter="url(#s)"/><text y="23" font-size="64" fill="${f}" style="direction:ltr">${s}</text>`,r);
const COVERS={
'4-slow-charge':['ليش',`الشحن بيبطّئ بعد ${PC('80%')}؟`,cable+ph({dx:20,dy:22,m:'flat',extra:cell(.8,Y)})+gauge],
'5-battery-health':['كم','صحة بطاريتك؟',ph({dx:22,dy:-8,m:'o',extra:cell(.8,G)})+tag(905,1040,8,G,'#fff','95%')+tag(935,1200,-6,Y,K,'85%')+tag(905,1360,8,R,'#fff','75%')],
'6-whatsapp-hd':['ليش','صورتك بتخرب عالواتساب؟',ph({dx:20,dy:24,m:'wave'})+at(878,1445,.42,bub(photo(.75)),5)]};
window.cover=n=>{const [a,b,art]=COVERS[n];document.body.innerHTML=`<svg width="1080" height="1920" style="position:absolute;inset:0"><defs><linearGradient id="d"><stop stop-color="#FFD24D"/><stop offset="1" stop-color="#F2A900"/></linearGradient><filter id="s" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="0" dy="18" stdDeviation="18" flood-color="#0b0640" flood-opacity=".25"/></filter></defs><rect width="1080" height="1920" fill="${C}"/>${art}</svg><div class="k"><span><i>${a}</i></span></div><div class="q"><span>${b}</span></div>`;
const q=document.querySelector('.q span');q.style.fontSize=Math.min(122,122*970/q.offsetWidth)+'px'};
