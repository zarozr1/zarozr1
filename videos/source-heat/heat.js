const W=[0.0, 0.291, 0.873, 1.309, 2.255, 2.618, 2.982, 3.127, 3.927, 4.461, 5.382, 5.673, 5.818, 6.182, 6.909, 7.418, 8.327, 9.2, 9.673, 9.927, 10.982, 11.2, 11.927, 12.182, 12.545, 12.909, 13.673, 13.964, 14.364, 14.618, 15.273, 15.564, 15.927, 16.145, 17.091, 17.855, 18.255, 18.618, 19.091, 19.455, 20.12, 21.024, 21.372, 21.859, 22.346];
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

const cable=(x,y,t)=>`<path d="M${x} ${y}V1960" stroke="${K}" stroke-width="26"/><rect x="${x-42}" y="${y-6}" width="84" height="76" rx="18" fill="${K}"/>`+[0,1,2].map(i=>{const q=(t*.8+i/3)%1;return `<circle cx="${x}" cy="${1900-q*(1900-y-90)}" r="16" fill="${Y}"/>`}).join('');
const SC=[
[0,[[1,'ليش',0],[0,'تلفونك',1,'بيسخن',2],[0,'عالشاحن؟',3]],(t,e)=>{const k=.25+.75*io(p(t,.2,1.1)),j=t>1?Math.sin(t*70)*4:0;
 return cable(585,1500,t)+at(600+j,1190,e,phone(t,1,{frame:mix('#4636F5',R,k),inside:mix('#15141C','#5A1014',k),dx:0,dy:0,m:'wave'}))+`<g opacity="${e*k}">${steam(610,850,t)}</g>`+[0,1].map(i=>{const q=(t*.9+i*.5)%1;return `<path transform="translate(${885+i*45} ${1010+q*240}) scale(${.8*e})" opacity="${Math.sin(q*Math.PI)}" d="M0 -60Q46 0 46 30A46 46 0 0 1 -46 30Q-46 0 0 -60Z" fill="#58B7FF"/>`}).join('')}],
[4,[[0,'جزء',5,'من',6,'الكهربا',7],[0,'بيتحوّل',8],[1,'لحرارة',9]],(t,e,t0)=>{const L=(x,c,a)=>t<a?'':`<path d="M540 930Q540 1130 ${x} 1330" stroke="#DDD8CB" stroke-width="30" fill="none" stroke-linecap="round" opacity="${e}"/>`+[0,1,2].map(i=>{const q=(t*.9+i/3)%1,u=1-q;return `<circle cx="${u*u*540+2*u*q*540+q*q*x}" cy="${u*u*930+2*u*q*1130+q*q*1330}" r="${17*e}" fill="${c}"/>`}).join('');
 return L(290,Y,W[5])+L(800,R,W[8])+at(540,930,1.2*pop(t,t0+.05)*e,`<circle r="100" fill="${Y}" filter="url(#s)"/>${bolt}`)+at(280,1400,pop(t,W[5])*e,bat(330,190,.3+.4*p(t,W[5],2.6),G)+`<g transform="translate(5 -16)">${face(t,.38,0,0,'smile',K)}</g>`)+at(800,1380+Math.sin(t*9)*6,(1.25+.06*Math.sin(t*13))*pop(t,W[8]+.2)*e,flame+`<g transform="translate(0 20)">${face(t,.36,-12,0,'smile',K)}</g>`)}],
[10,[[0,'وإذا',10,'عم',11,'تلعب',12,'كمان',13],[1,'المعالج',14],[0,'بيزيدها!',15]],(t,e,t0)=>{const h=io(p(t,W[14],1.1)),pins=[-90,-30,30,90].map(o=>`<path d="M${o} -205V205M-205 ${o}H205" stroke="${K}" stroke-width="20" stroke-linecap="round"/>`).join('');
 return at(430+(h>.5?Math.sin(t*70)*5:0),1330,1.2*pop(t,t0+.1)*e,`<circle r="${230+20*Math.sin(t*8)}" fill="${R}" opacity="${.22*h}"/>${pins}<rect x="-160" y="-160" width="320" height="320" rx="50" fill="${mix('#4636F5',R,h)}"/><g transform="translate(0 -22)">${face(t,.62,0,h>.4?0:-25,h>.4?'wave':'smile')}</g>`)
 +at(430,990,1.05*pop(t,W[12])*e,ic(R,game),Math.sin(t*8)*6)
 +at(860,1230,pop(t,W[13])*e,`<rect x="-42" y="-280" width="84" height="480" rx="42" fill="#fff" stroke="${K}" stroke-width="18"/><circle cy="220" r="86" fill="${R}" stroke="${K}" stroke-width="18"/><rect x="-22" y="${150-(80+300*h)}" width="44" height="${120+300*h}" rx="22" fill="${R}"/>`)}],
[16,[[1,'الحرارة',16],[0,'بتقصّر',17,'عمر',18],[0,'البطارية',19]],(t,e,t0)=>{const c=io(p(t,W[17],1.7)),w=700-360*c;
 return at(515,1250,pop(t,t0+.05)*e,`<rect x="-350" y="-150" width="700" height="300" rx="60" fill="none" stroke="#CFCABD" stroke-width="14" stroke-dasharray="34 26"/><g transform="translate(${-(700-w)/2} 0)">${bat(w,300,.8,c<.35?G:c<.7?Y:R)}<g transform="translate(0 -26)">${face(t,.58,c>.1?24:0,0,c>.1?'wave':'smile',K)}</g></g>`)+at(760,1480+Math.sin(t*9)*6,.8*pop(t,t0+.2)*e,flame)}],
[20,[[1,'شو',20,'الحل؟',21]],(t,e,t0)=>at(540,1180,1.1*pop(t,t0+.05)*e,`<path d="M0 -265A265 265 0 0 1 150 218Q125 240 125 280H-125Q-125 240 -150 218A265 265 0 0 1 0 -265Z" fill="${Y}" filter="url(#s)"/><rect x="-125" y="305" width="250" height="44" rx="22" fill="${K}"/><rect x="-90" y="368" width="180" height="44" rx="22" fill="${K}"/>${face(t,.85,0,-20,'smile',K)}`)],
[22,[[1,'لا',22,'تلعب',23],[0,'وهو',24,'يشحن',25]],(t,e,t0)=>`<g opacity="${pop(t,t0)>0?e:0}">${cable(540,1410,t)}</g>`+at(540,1200,2.3*pop(t,t0+.05)*e,ic(R,game))+at(750,1000,1.4*pop(t,W[23]+.15)*e,badX)],
[26,[[1,'شيل',26,'الكفر',27],[0,'إذا',28,'سخن',29]],(t,e,t0)=>{const o=io(p(t,W[26]+.15,.8)),h=1-io(p(t,W[27]+.2,.8));
 return at(540-110*o,1200,.8*pop(t,t0+.05)*e,`<g transform="rotate(-5)"><rect x="-224" y="-354" width="448" height="708" rx="82" fill="${mix('#4636F5',R,h)}"/><rect x="-188" y="-318" width="376" height="636" rx="48" fill="${K}"/><g transform="translate(0 -60)">${face(t,.85,20*o,0,h>.5?'wave':'smile')}</g></g>`)+at(540+235*o,1200-30*o,.8*pop(t,t0+.05)*e,`<rect x="-250" y="-380" width="500" height="760" rx="104" fill="none" stroke="${Y}" stroke-width="52" filter="url(#s)"/>`,-5+17*o)}],
[30,[[1,'ولا',30,'تحطه',31],[0,'تحت',32,'المخدة',33]],(t,e,t0)=>{const d=io(p(t,W[32]-.1,.35));
 return at(540,1360,pop(t,t0+.05)*e,`<g transform="rotate(90) scale(.72)"><rect x="-224" y="-354" width="448" height="708" rx="82" fill="${mix('#4636F5',R,d)}"/><rect x="-188" y="-318" width="376" height="636" rx="48" fill="${K}"/></g><g transform="translate(0 0)">${face(t,.6,0,-20,'wave')}</g>`)
 +at(540,1000+190*d,pop(t,t0+.15)*e,`<path d="M-350 -140Q-390 -190 -330 -180Q0 -230 330 -180Q390 -190 350 -140Q385 0 350 140Q390 190 330 180Q0 215 -330 180Q-390 190 -350 140Q-385 0 -350 -140Z" fill="#fff" stroke="${B}" stroke-width="18" stroke-linejoin="round" filter="url(#s)"/><path d="M-250 -80Q-200 -60 -180 -20M250 80Q200 60 180 20" stroke="${B}" stroke-width="12" stroke-linecap="round" fill="none"/>`,3)
 +at(830,960,1.3*pop(t,W[33]+.1)*e,badX)}],
[34,[[1,'احفظه',34],[0,'وابعته',35,'لحدا',36],[0,'بيلعب',37,'وهو',38,'يشحن',39]],save],[40,followLines,follow]];
