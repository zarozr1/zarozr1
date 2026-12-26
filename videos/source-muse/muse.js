const W=[0.0, 0.481, 0.778, 1.259, 1.593, 2.074, 2.889, 3.556, 4.222, 5.037, 5.407, 6.037, 6.63, 7.111, 7.778, 8.593, 9.444, 9.741, 10.074, 10.815, 11.222, 11.667, 12.074, 12.704, 13.481, 14.148, 14.444, 15.148, 15.481, 16.37, 17.333, 17.481, 17.963, 18.444];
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

const charm=(t,{m='smile',dx=0,dy=0,press=0,swing=Math.sin(t*2.6)*5}={})=>`<g transform="translate(0 292) rotate(${swing})"><path d="M0 0C-70 90 -60 190 0 210C60 190 70 90 0 0" fill="none" stroke="${Y}" stroke-width="26" stroke-linecap="round"/></g><rect x="-290" y="-290" width="580" height="580" rx="150" fill="#2B2936" stroke="${B}" stroke-width="20" filter="url(#s)"/><rect x="-215" y="-232" width="430" height="370" rx="70" fill="${K}"/><g transform="translate(0 -75)">${face(t,.95,dx,dy,m)}</g><circle cy="212" r="${46-5*press}" fill="${press>.5?Y:'#fff'}" stroke="${K}" stroke-width="10"/>`;
const tick=`<circle r="50" fill="${G}"/><path d="M-22 2L-5 20L24 -16" fill="none" stroke="#fff" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>`;
const row=(s,i,c,k)=>`<rect x="-410" y="-105" width="820" height="210" rx="60" fill="#fff" filter="url(#s)"/><g transform="translate(290 0) scale(.85)">${ic(c,i)}</g>${T(-30,22,64,K,s)}<g transform="translate(-320 0) scale(${k})">${tick}</g>`;
const bag=`<path d="M-48 -20H48L38 56H-38Z" fill="#fff" stroke="#fff" stroke-width="12" stroke-linejoin="round"/><path d="M-26 -20C-26 -70 26 -70 26 -20" fill="none" stroke="#fff" stroke-width="13"/>`;
const taxi=`<path d="M-62 28V0Q-62 -10 -48 -12L-30 -42Q-26 -48 -18 -48H18Q26 -48 30 -42L48 -12Q62 -10 62 0V28Z" fill="${K}"/><circle cx="-34" cy="32" r="17" fill="#fff" stroke="${K}" stroke-width="8"/><circle cx="34" cy="32" r="17" fill="#fff" stroke="${K}" stroke-width="8"/>`;
const waves=(t,x,s)=>[0,1,2].map(i=>`<path d="M${s*(i*48)} ${-50-i*30}Q${s*(i*48+40+i*10)} 0 ${s*(i*48)} ${50+i*30}" transform="translate(${x} 0)" fill="none" stroke="${B}" stroke-width="22" stroke-linecap="round" opacity="${.35+.65*Math.max(0,Math.sin(t*9-i))}"/>`).join('');
const flag=`<clipPath id="fl"><rect x="-190" y="-120" width="380" height="240" rx="34"/></clipPath><g filter="url(#s)"><g clip-path="url(#fl)"><rect x="-190" y="-120" width="380" height="240" fill="#fff"/>${[0,2,4,6].map(i=>`<rect x="-190" y="${-120+i*34.3}" width="380" height="34.3" fill="${R}"/>`).join('')}<rect x="-190" y="-120" width="170" height="137" fill="${B}"/>${[0,1,2,3,4,5].map(i=>`<circle cx="${-155+(i%3)*50}" cy="${-82+(i>2?60:0)}" r="11" fill="#fff"/>`).join('')}</g></g>`;
const GCC=['الإمارات','السعودية','قطر','الكويت','عُمان','البحرين'];
const SC=[
[0,[[1,'ليش',0],[0,'شركة',1,'فيسبوك',2,'عملت',3],[0,'هالجهاز',4,'الصغير؟',5]],(t,e)=>at(540,1230+Math.sin(t*3)*10,1.05*e,charm(t,{m:'o',dx:Math.sin(t*2.4)*26}),Math.sin(t*2)*3)+[[165,900,-14],[915,900,12]].map(([x,y,r],i)=>at(x,y+Math.sin(t*4+i)*12,e,T(0,60,210,i?Y:B,'؟'),r)).join('')],
[6,[[0,'لمساعدها',6,'الجديد',7],[1,'ميوز!',8]],(t,e,t0)=>at(540,1210,1.05*pop(t,t0+.05)*e,charm(t,{dy:-6}))+at(540,1560,pop(t,W[8])*e,`<rect x="-230" y="-85" width="460" height="170" rx="80" fill="${B}" stroke="#fff" stroke-width="14"/>${T(0,38,112,'#fff','Muse')}`,-3)],
[9,[[1,'بيطلب',9],[0,'غراضك',10],[0,'وبيحجز',11,'مشوارك',12,'عنك',13]],(t,e)=>at(540,1000,pop(t,W[9])*e,row('غراض البيت',bag,R,pop(t,W[10]+.35)))+at(540,1260,pop(t,W[11])*e,row('مشوار المطار',taxi,Y,pop(t,W[12]+.35)))+at(540,1510,.8*pop(t,W[9]+.15)*e,`<rect x="-200" y="-130" width="400" height="320" rx="90" fill="${K}"/><g transform="translate(0 0)">${face(t,.8,0,t>W[11]?-22:-30,'smile')}</g>`)],
[14,[[1,'بتكبس',14],[0,'بتحكي',15],[0,'وما',16,'بدك',17,'تلفون!',18]],(t,e,t0)=>{const a=p(t,W[14]-.05,.2)-p(t,W[14]+.45,.2),mv=io(p(t,W[16]-.1,.4)),x=540-170*mv,s=(1-.22*mv);
 return at(x,1220,s*pop(t,t0+.05)*e,charm(t,{press:a,m:t>W[15]?'o':'smile',dx:20*mv})+(t>W[15]&&t<W[16]?waves(t,335,1)+waves(t,-335,-1):''))
 +(t<W[15]?at(556,1600-90*a,e*pop(t,t0+.1),`<path d="M-46 -96Q0 -150 46 -96V230H-46Z" fill="#FFD9B0" stroke="${K}" stroke-width="12" stroke-linejoin="round"/><path d="M-24 -92Q0 -118 24 -92V-58H-24Z" fill="#fff"/>`):'')
 +at(850,1230,.6*pop(t,W[17])*e,`<rect x="-224" y="-354" width="448" height="708" rx="82" fill="#B9B5AA"/><rect x="-188" y="-318" width="376" height="636" rx="48" fill="${K}"/><g transform="translate(0 -40)">${face(t,.9,0,20,'wave')}</g>`,6)+at(850,1230,1.7*pop(t,W[18]+.1)*e,badX)}],
[19,[[0,'سعره',19,'حوالي',20],[1,'300',21,'دولار',22],[0,'وبأمريكا',23,'بس',24]],(t,e,t0)=>at(540,1060+Math.sin(t*3)*8,1.05*pop(t,t0+.1)*e,`<g filter="url(#s)"><path d="M-330 0L-220 -140H300Q340 -140 340 -100V100Q340 140 300 140H-220Z" fill="${Y}" stroke="${Y}" stroke-width="20" stroke-linejoin="round"/></g><circle cx="-235" r="30" fill="${C}"/>${T(55,68,190,K,'\u200e$299')}`,-4)+at(540,1430,1.15*pop(t,W[23])*e,flag,3)],
[25,[[0,'أما',25,'ميوز',26],[1,'وصل',27,'عالخليج',28]],(t,e,t0)=>at(540,1010,.95*pop(t,t0+.05)*e,`<rect x="-200" y="-140" width="400" height="330" rx="95" fill="${K}" stroke="${B}" stroke-width="20"/>${face(t,.85,0,t>W[27]?28:0,'smile')}`)+GCC.map((s,i)=>at(i%2?300:780,1320+130*(i>>1),pop(t,W[27]+i*.11)*e,`<rect x="-215" y="-55" width="430" height="110" rx="55" fill="${[B,G,R][(i>>1)]}"/>${T(0,22,64,'#fff',s)}`)).join('')],
[29,[[1,'وتابعني!',29],[0,'كل',30,'يوم،',31],[0,'معلومة',32,'بتفيدك',33]],t=>at(600,1150+Math.sin(t*3)*10,.88*pop(t,W[29]),phone(t,1,{dx:0,dy:5}))+at(540,1580,pop(t,W[29]+.9),`<rect x="-240" y="-62" width="480" height="124" rx="62" fill="${B}"/>${T(0,24,70,'#fff','ليش تك')}`)]];
