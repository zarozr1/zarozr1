const K='#15141C',Y='#FFC421',B='#4636F5',C='#F4F1EA',R='#FF4B3E',G='#35C46A';
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),p=(t,a,d)=>cl((t-a)/d),ez=x=>1-Math.pow(1-x,3),io=x=>x*x*(3-2*x);
const bk=x=>x<=0?0:x>=1?1:1+2.7*Math.pow(x-1,3)+1.7*Math.pow(x-1,2);
const mix=(a,b,k)=>{const h=s=>[1,3,5].map(i=>parseInt(s.slice(i,i+2),16));a=h(a);b=h(b);return `rgb(${a.map((v,i)=>Math.round(v+(b[i]-v)*k))})`};
const T=(x,y,s,f,t,o=1)=>`<text x="${x}" y="${y}" font-size="${s}" fill="${f}" opacity="${o}">${t}</text>`;
const at=(x,y,s,i,r=0)=>s<=0.001?'':`<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})">${i}</g>`;
const blink=t=>{const m=(t+.6)%2.7;return m<.16?Math.max(.08,Math.abs(m-.08)/.08):1};
const eyes=(t,dx,dy)=>[-89,89].map(x=>`<g transform="translate(${x} 0) scale(1 ${blink(t)})"><ellipse rx="80" ry="100" fill="#fff" stroke="${K}" stroke-width="12"/><circle cx="${dx}" cy="${dy}" r="48" fill="${K}"/><circle cx="${dx+17}" cy="${dy-20}" r="17" fill="#fff"/></g>`).join('');
const mouths={smile:`<path d="M-50 160Q0 218 50 160" stroke="${Y}" stroke-width="24" stroke-linecap="round" fill="none"/>`,o:`<ellipse cy="172" rx="32" ry="40" fill="${Y}"/>`,wave:`<path d="M-62 175q21-34 42 0t42 0t42 0" stroke="${Y}" stroke-width="22" stroke-linecap="round" fill="none"/>`};
// phone centred at 0,0
function phone(t,open,{doorCol=Y,label='',lab=K,dx=0,dy=0,m='smile',frame=B,inside=K}={}){const th=open*131*Math.PI/180,x=-184+372*Math.cos(th),e=66*Math.sin(th);
return `<g transform="rotate(5)"><rect x="-224" y="-354" width="448" height="708" rx="82" fill="${frame}" filter="url(#s)"/><rect x="-188" y="-318" width="376" height="636" rx="48" fill="${inside}"/>
<g transform="translate(5 -70)">${eyes(t,dx,dy)}${mouths[m]}</g>
<g filter="url(#s)"><path d="M-168 -298L${x+(x>-184?-20:20)} ${-298-e}V${298+e}L-168 298Z" fill="${doorCol}" stroke="${doorCol}" stroke-width="40" stroke-linejoin="round"/></g>
${label&&Math.cos(th)>.1?`<g transform="scale(${Math.cos(th)} 1)">${label}</g>`:''}
${open>.4?`<circle cx="${x+44}" cy="0" r="19" fill="${K}"/>`:''}</g>`}
const bat=(w,h,k,col,stroke=K)=>`<rect x="${-w/2}" y="${-h/2}" width="${w}" height="${h}" rx="${h*.2}" fill="#fff" stroke="${stroke}" stroke-width="22"/><rect x="${w/2+18}" y="${-h*.18}" width="26" height="${h*.36}" rx="10" fill="${stroke}"/><rect x="${-w/2+26}" y="${-h/2+26}" width="${Math.max(20,(w-52)*k)}" height="${h-52}" rx="${h*.11}" fill="${col}"/>`;

const ic=(c,i,x='')=>`<g filter="url(#s)"><rect x="-90" y="-90" width="180" height="180" rx="46" fill="${c}"/>${i}</g>${x}`;
const cam=`<rect x="-54" y="-32" width="108" height="76" rx="18" fill="#fff"/><rect x="-22" y="-48" width="44" height="26" rx="8" fill="#fff"/><circle cy="6" r="25" fill="${B}"/>`;
const game=`<rect x="-60" y="-34" width="120" height="70" rx="35" fill="#fff"/><path d="M-32 -16V18M-49 1H-15" stroke="${R}" stroke-width="11" stroke-linecap="round"/><circle cx="24" cy="10" r="8" fill="${R}"/><circle cx="42" cy="-8" r="8" fill="${R}"/>`;
const chat=`<path d="M-50 -44H50Q62 -44 62 -32V20Q62 32 50 32H-6L-36 58V32H-50Q-62 32 -62 20V-32Q-62 -44 -50 -44Z" fill="#fff"/>`;
const face=(t,s,dx,dy,m,mc=Y)=>`<g transform="scale(${s})">${eyes(t,dx,dy)}${mouths[m].replaceAll(Y,mc)}</g>`;
const badX=`<circle r="62" fill="${R}" stroke="#fff" stroke-width="12"/><path d="M-22 -22L22 22M22 -22L-22 22" stroke="#fff" stroke-width="16" stroke-linecap="round"/>`;
const flame=`<path d="M0 -130C20 -70 90 -50 90 30A90 90 0 0 1 -90 30C-90 -10 -60 -30 -50 -70C-30 -50 -20 -50 0 -130Z" fill="${R}"/><path d="M0 -20C10 10 45 20 45 55A45 45 0 0 1 -45 55C-45 25 -10 20 0 -20Z" fill="${Y}"/>`;
const bolt=`<path d="M14 -70L-46 14H-6L-16 70L46 -18H6Z" fill="${K}"/>`;
const steam=(x,y,t)=>[-90,0,90].map((d,i)=>`<path transform="translate(${x+d} ${y+Math.sin(t*4+i)*12})" d="M0 0q-34 -32 0 -64t0 -64" stroke="${R}" stroke-width="20" stroke-linecap="round" fill="none"/>`).join('');
const shake=(t,a,d=.35)=>t>a&&t<a+d?Math.sin((t-a)*60)*14*(1-(t-a)/d):0;
const pop=(t,a)=>bk(p(t,a-.05,.35));
const save=(t,e)=>at(400,1230,pop(t,W[34])*e,`<path d="M-130 -200H130Q160 -200 160 -170V210L0 95L-160 210V-170Q-160 -200 -130 -200Z" fill="${B}" stroke="${B}" stroke-width="24" stroke-linejoin="round" filter="url(#s)"/><g transform="translate(0 -70)">${face(t,.68,22,0,'smile')}</g>`,-4)+at(760+Math.sin(t*4)*14,1230-Math.sin(t*4)*18,pop(t,W[35])*e,`<g filter="url(#s)"><path d="M-130 10L140 -120L60 140L10 40Z" fill="${Y}" stroke="${Y}" stroke-width="20" stroke-linejoin="round"/></g><path d="M10 40L140 -120" stroke="${K}" stroke-width="14" stroke-linecap="round"/>`);
const follow=(t,e)=>at(600,1150+Math.sin(t*3)*10,.88*pop(t,W[40]),phone(t,1,{dx:0,dy:5}))+at(540,1580,pop(t,W[40]+.9),`<rect x="-240" y="-62" width="480" height="124" rx="62" fill="${B}"/>${T(0,24,70,'#fff','ليش تك')}`);
const followLines=[[1,'وتابعني!',40],[0,'كل',41,'يوم،',42],[0,'معلومة',43,'بتفيدك',44]];
function caption(t,sc,t0,t1){const out=1-p(t,t1-.14,.14);
return `<div class="cap" style="opacity:${out}">`+sc[1].map(l=>{let h='',first=1;for(let i=1;i<l.length;i+=2){const k=sc[0]===0?1:bk(p(t,W[l[i+1]]-.06,.26));if(i===1)first=k;h+=`<span style="transform:scale(${k})">${l[i]}</span> `}return `<div class="${l[0]?'h':'l'}" style="${l[0]?`transform:rotate(-2deg) scale(${first})`:''}">${h}</div>`}).join('')+'</div>'}
function scene(t){const st=SC.map(s=>s[0]?W[s[0]]-.09:0);let i=st.length-1;while(st[i]>t)i--;const t0=st[i],t1=st[i+1]||99,e=1-ez(p(t,t1-.17,.17));
return `<svg width="1080" height="1920" style="position:absolute;inset:0"><defs><filter id="s" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="0" dy="18" stdDeviation="18" flood-color="#0b0640" flood-opacity=".25"/></filter></defs><rect width="1080" height="1920" fill="${C}"/>${SC[i][2](t,e,t0)}</svg>`+caption(t,SC[i],t0,t1)}
window.draw=t=>{document.body.innerHTML=scene(t)};
