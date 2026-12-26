const W=[0, 0.4, 0.8, 1.4, 1.6, 2.08, 3.04, 3.88, 4.12, 4.6, 5.44, 6.24, 6.96, 7.52, 7.92, 8.8, 9.12, 9.56, 10.4, 10.64, 10.96, 11.92, 12.72, 13.36, 14.12, 14.453, 15.6, 16.72, 16.96, 17.52, 18.08];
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

// battery = parking lot, cars = charge. Cars enter through the battery terminal (right).
const car=(c,look=0)=>`<rect x="-46" y="-72" width="92" height="144" rx="32" fill="${c}" stroke="${K}" stroke-width="9"/><rect x="-32" y="12" width="64" height="34" rx="12" fill="${K}" opacity=".85"/>`+[-23,23].map(x=>`<circle cx="${x}" cy="-28" r="21" fill="#fff" stroke="${K}" stroke-width="6"/><circle cx="${x+look*7}" cy="-33" r="11" fill="${K}"/>`).join('');
const COL=[B,R,Y,G,'#58B7FF',B,Y,R,G,'#FF8A3D'],LX=525,LY=1240,slot=n=>[LX+300-150*(n>>1),n%2?1:-1];
const seg=(t,a,b)=>io(p(t,a,b-a));
const parkAt=n=>5.5+n*.35; // eight cars park between "بالأول" and "بسرعة"
const lot=(t,z)=>{let g=`<rect x="-430" y="-320" width="860" height="640" rx="84" fill="#fff" stroke="${K}" stroke-width="24"/><rect x="410" y="-92" width="92" height="184" fill="#fff"/><path d="M430 -92H492M430 92H492" stroke="${K}" stroke-width="24" stroke-linecap="round"/>`;
 const l=io(p(t,W[8]-.05,.5));for(const s of[-1,1])for(let i=0;i<6;i++)g+=`<path d="M${-375+150*i} ${s*285}V${s*(285-180*l)}" stroke="${K}" stroke-width="10" stroke-linecap="round" opacity="${l?.35:0}"/>`;
 g+=`<path d="M-370 0H390" stroke="${Y}" stroke-width="10" stroke-dasharray="36 30" opacity="${l}"/>`;
 if(t<W[8]+.1)g+=`<g opacity="${1-p(t,W[8]-.1,.2)}" transform="translate(0 -40)">${face(t,1.05,0,0,'smile',K)}</g>`;
 let done=0;for(let n=0;n<8;n++){const a=parkAt(n);if(t<a)continue;const [sx,s]=slot(n),x0=sx-LX,q1=1-Math.pow(1-p(t,a,.42),2),q2=seg(t,a+.32,a+.62);if(q2>=1)done++;
  g+=`<g transform="translate(${700+(x0-700)*q1} ${s*188*q2}) rotate(${s<0?-90+90*q2:-90-90*q2})">${car(COL[n])}</g>`}
 if(t>W[15]-.1){const u=t-W[15],x=720-330*seg(t,W[15]-.1,W[17])-690*seg(t,W[17]+.1,W[19]+.25),k=seg(t,W[19]+.2,W[20]+.45);if(k>=1)done++;
  g+=`<g transform="translate(${x} ${-188*k}) rotate(${-90+90*k})">${car(COL[8],Math.sin(u*7)*(1-k))}</g>`+(k<1?`<g transform="translate(${x+20} -125) scale(${pop(t,W[17])*(1-k)})"><circle r="62" fill="${Y}" stroke="${K}" stroke-width="9"/>${T(0,28,84,K,'؟')}</g>`:'')}
 return at(LX,LY,z,g)+at(LX,LY+425,pop(t,parkAt(0))*(z>.99?1:z),`<rect x="-150" y="-66" width="300" height="132" rx="60" fill="${done>7?R:K}"/>${T(0,30,88,'#fff','\u200e'+done*10+'%')}`)};
const flow=(x,y,ph)=>`<path d="M${x} ${y}V1960" stroke="${K}" stroke-width="26"/><rect x="${x-42}" y="${y-6}" width="84" height="76" rx="18" fill="${K}"/>`+[0,1,2].map(i=>{const q=(ph+i/3)%1;return `<circle cx="${x}" cy="${1900-q*(1900-y-90)}" r="16" fill="${Y}"/>`}).join('');
const SC=[
[0,[[1,'ليش',0],[0,'الشحن',1,'بيبطّئ',2],[0,'بعد',3,'\u200e80%؟',4]],(t,e)=>{const h=1.15,n=t<h?Math.round(24+56*io(p(t,-.25,h+.25))):Math.min(81,80+Math.floor((t-h)/1.1)),slow=t>=h,ph=slow?1.9*h+.22*(t-h):1.9*t;
 return `<g opacity="${e}">${flow(585,1500,ph)}</g>`+at(580+shake(t,h),1190,e,phone(t,0,{doorCol:slow?mix('#FFC421',R,ez(p(t,h,.25))):Y,label:T(0,-20,165,slow?'#fff':K,'\u200e'+n+'%')+`<g transform="translate(-12 90)">${bat(230,110,n/100,slow?Y:G)}</g>`}))}],
[6,[[0,'البطارية',6,'متل',7],[1,'موقف',8,'سيارات',9]],(t,e,t0)=>lot(t,pop(t,t0+.05))],
[10,[[0,'بالأول',10,'فاضي',11],[0,'الكل',12,'بيدخل',13],[1,'بسرعة',14]],t=>lot(t,1)],
[15,[[0,'ولما',15,'يقرّب',16,'يعبّي',17],[1,'صعب',18],[0,'تلاقي',19,'مكان!',20]],(t,e)=>lot(t,e)],
[21,[[0,'فالتلفون',21],[1,'بيخفّف',22],[0,'السرعة',23]],(t,e,t0)=>{const d=io(p(t,W[22]-.05,.9)),k=pop(t,t0+.05)*e,ph=t<W[22]?1.9*t:1.9*W[22]+.25*(t-W[22]);
 return `<g opacity="${Math.min(1,k)}">${flow(300,1500,ph)}</g>`+at(300,1210,.85*k,`<g transform="rotate(-4)"><rect x="-224" y="-354" width="448" height="708" rx="82" fill="${B}" filter="url(#s)"/><rect x="-188" y="-318" width="376" height="636" rx="48" fill="${K}"/><g transform="translate(0 -60)">${face(t,.9,24,4,d>.5?'smile':'o')}</g></g>`)
 +at(775,1300,pop(t,t0+.2)*e,`<path d="M-220 0A220 220 0 0 1 220 0" fill="none" stroke="#DDD8CB" stroke-width="58" stroke-linecap="round"/><path d="M-220 0A220 220 0 0 1 -110 -190.5" fill="none" stroke="${G}" stroke-width="58" stroke-linecap="round"/><path d="M110 -190.5A220 220 0 0 1 220 0" fill="none" stroke="${R}" stroke-width="58" stroke-linecap="round"/><g transform="rotate(${62-122*d+Math.sin(t*22)*2.5*(1-d)})"><path d="M-15 0L0 -185L15 0Z" fill="${K}"/></g><circle r="34" fill="${K}"/>${T(0,140,84,d>.5?G:R,d>.5?'عمهله':'سريع')}`)}],
[24,[[0,'ليحمي',24],[1,'البطارية',25]],(t,e,t0)=>at(540,1230,1.15*pop(t,t0+.05)*e,`<path d="M0 -340Q150 -260 300 -260V0Q300 230 0 350Q-300 230 -300 0V-260Q-150 -260 0 -340Z" fill="${B}" stroke="#fff" stroke-width="22" stroke-linejoin="round" filter="url(#s)"/>`)+at(530,1220,pop(t,W[25])*e,bat(470,270,.8,G)+`<g transform="translate(4 -24)">${face(t,.55,0,0,'smile',K)}</g>`)],
[26,[[1,'وتابعني!',26],[0,'كل',27,'يوم،',28],[0,'معلومة',29,'بتفيدك',30]],t=>at(600,1150+Math.sin(t*3)*10,.88*pop(t,W[26]),phone(t,1,{dx:0,dy:5}))+at(540,1580,pop(t,W[26]+.9),`<rect x="-240" y="-62" width="480" height="124" rx="62" fill="${B}"/>${T(0,24,70,'#fff','ليش تك')}`)]];
