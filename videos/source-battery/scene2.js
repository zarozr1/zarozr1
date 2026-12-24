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
function phone(t,open,{doorCol=Y,label='',lab=K,dx=0,dy=0,m='smile'}={}){const th=open*131*Math.PI/180,x=-184+372*Math.cos(th),e=66*Math.sin(th);
return `<g transform="rotate(5)"><rect x="-224" y="-354" width="448" height="708" rx="82" fill="${B}" filter="url(#s)"/><rect x="-188" y="-318" width="376" height="636" rx="48" fill="${K}"/>
<g transform="translate(5 -70)">${eyes(t,dx,dy)}${mouths[m]}</g>
<g filter="url(#s)"><path d="M-168 -298L${x+(x>-184?-20:20)} ${-298-e}V${298+e}L-168 298Z" fill="${doorCol}" stroke="${doorCol}" stroke-width="40" stroke-linejoin="round"/></g>
${label&&Math.cos(th)>.1?`<g transform="scale(${Math.cos(th)} 1)">${label}</g>`:''}
${open>.4?`<circle cx="${x+44}" cy="0" r="19" fill="${K}"/>`:''}</g>`}
const bat=(w,h,k,col,stroke=K)=>`<rect x="${-w/2}" y="${-h/2}" width="${w}" height="${h}" rx="${h*.2}" fill="#fff" stroke="${stroke}" stroke-width="22"/><rect x="${w/2+18}" y="${-h*.18}" width="26" height="${h*.36}" rx="10" fill="${stroke}"/><rect x="${-w/2+26}" y="${-h/2+26}" width="${Math.max(20,(w-52)*k)}" height="${h-52}" rx="${h*.11}" fill="${col}"/>`;
const W=[0.0, 0.25, 0.786, 1.357, 1.643, 2.036, 2.357, 3.214, 4.071, 4.5, 5.5, 5.953, 6.071, 6.607, 7.321, 7.5, 7.857, 8.5, 8.857, 9.214, 10.25, 10.643, 11.071, 11.214, 12.0, 12.357, 12.964, 13.071, 13.429, 14.071, 14.5, 15.143, 15.643, 16.286, 17.286, 18.286, 19.536, 19.75, 20.714, 21.0, 21.143, 21.5, 22.393, 22.643, 23.5, 24.321, 24.714, 25.179, 25.786, 26.25, 27.049, 27.953, 28.301, 28.788, 29.275];const END=30.6;
const caps=[
[0,3.2,[[1,'ليش',0],[0,'تلفونك',1,'بيطفي',2],[0,'وهو',3,'لسا',4,'\u200e20%؟',5]]],
[3.2,5.42,[[0,'الجواب',7,'جوّا',8,'التلفون',9]]],
[5.42,8.42,[[0,'النسبة',10,'اللي',11,'بتشوفها',12],[1,'تقدير',13],[0,'مش',14,'قياس',15,'دقيق',16]]],
[8.42,11.88,[[0,'لما',17,'تكبر',18,'البطارية',19],[1,'بيضعف',20,'جهدها',21],[0,'وقت',22,'الضغط',23]]],
[11.88,15.05,[[0,'تفتح',24,'الكاميرا',25],[0,'أو',26,'تلعب',27,'لعبة',28],[1,'وفجأة',29,'بيطفي!',30]]],
[15.05,23.42,[[1,'افحصها',31,'هلأ',32],[0,'بالآيفون:',33]]],
[23.42,27,[[1,'احفظه',44],[0,'وابعته',45,'لحدا',46],[0,'بطاريته',47,'دايمًا',48,'فاضية',49]]],
[27,99,[[1,'وتابعني!',50],[0,'كل',51,'يوم،',52],[0,'معلومة',53,'بتفيدك',54]]]];
function caption(t){const c=caps.find(c=>t>=c[0]&&t<c[1]);const out=1-p(t,c[1]-.14,.14);
return `<div class="cap" style="opacity:${out}">`+c[2].map(l=>{let h='',first=1;for(let i=1;i<l.length;i+=2){const k=c[0]===0?1:bk(p(t,W[l[i+1]]-.06,.26));if(i===1)first=k;h+=`<span style="transform:scale(${k})">${l[i]}</span> `}return `<div class="${l[0]?'h':'l'}" style="${l[0]?`transform:rotate(-2deg) scale(${first})`:''}">${h}</div>`}).join('')+'</div>'}
function scene(t){let g='';
if(t<5.42){const n=t<2.55?Math.round(20-19*Math.pow(p(t,.5,2),2)):1,dead=p(t,2.65,.12),o=io(p(t,3.45,.75));
 const sh=t>1.7&&t<2.65?Math.sin(t*75)*9:0;const lab=`<g opacity="${1-dead}">${T(0,-20,170,K,n+'%')}<g transform="translate(-12 90)">${bat(210,100,n/100,R)}</g></g>`;
 g=at(540+sh+60*o,1220+Math.sin(t*2.5)*8,1-ez(p(t,5.24,.18)),phone(t,o,{doorCol:mix('#FFC421','#2B2936',dead*(1-o)),label:lab,dx:-20+34*io(p(t,4.4,.3)),dy:8,m:t<4.45?'o':'smile'}))}
else if(t<8.42){const q=t-5.42,e=1-ez(p(t,8.24,.18)),j=Math.sin(q*3.1),v=20+Math.round(5*Math.sin(q*4.3));
 g=at(540,1180,bk(p(q,0,.4))*e,`<path d="M-330 130A330 330 0 0 1 330 130" fill="none" stroke="#DDD8CB" stroke-width="64" stroke-linecap="round"/><path d="M-330 130A330 330 0 0 1 -195 -136" fill="none" stroke="${R}" stroke-width="64" stroke-linecap="round"/><g transform="translate(0 130) rotate(${-50+16*j})"><path d="M-16 0L0 -270L16 0Z" fill="${K}"/></g><circle cy="130" r="38" fill="${K}"/>`)
 +at(540,1450,bk(p(q,.3,.35))*e,T(0,40,150,B,v+'%'))+[-265,265].map(x=>at(540+x,1450,bk(p(t,W[13],.3))*e,T(0,30,130,Y,'؟'))).join('')}
else if(t<15.05){const c1=W[25]+.25,c2=W[28]+.2,dd=W[30],e=1-ez(p(t,14.87,.18)),l1=p(t,c1-.35,.35),l2=p(t,c2-.35,.35),weak=p(t,W[20],.5),dead=p(t,dd,.12);
 const hit=a=>t>a&&t<a+.35?Math.sin((t-a)*60)*14*(1-(t-a)/.35):0;
 const k=(.9-.18*ez(weak)-.27*ez(p(t,c1,.4))-.33*ez(p(t,c2,.4)))*(1-dead),sq=1-.07*ez(p(t,c1,.2))-.09*ez(p(t,c2,.2));
 const ic=(c,i)=>`<g filter="url(#s)"><rect x="-90" y="-90" width="180" height="180" rx="46" fill="${c}"/>${i}</g>`;
 const cam=`<rect x="-54" y="-32" width="108" height="76" rx="18" fill="#fff"/><rect x="-22" y="-48" width="44" height="26" rx="8" fill="#fff"/><circle cy="6" r="25" fill="${B}"/>`;
 const game=`<rect x="-60" y="-34" width="120" height="70" rx="35" fill="#fff"/><path d="M-32 -16V18M-49 1H-15" stroke="${R}" stroke-width="11" stroke-linecap="round"/><circle cx="24" cy="10" r="8" fill="${R}"/><circle cx="42" cy="-8" r="8" fill="${R}"/>`;
 const top=1290-160*sq,z=bk(p(t,8.45,.4))*e;
 const X=[-89,89].map(x=>`<path d="M${x-45} -45l90 90m0 -90l-90 90" stroke="${K}" stroke-width="26" stroke-linecap="round"/>`).join('');
 const face=dead>.5?X+mouths.wave:eyes(t,0,t<W[25]?(weak>.5?20:0):-25)+(weak<.5?mouths.smile:t<c1?mouths.o:mouths.wave);
 g=`<g transform="translate(${515+hit(c1)+hit(c2)} 1290) scale(${z} ${z*sq})">${bat(620,320,k,k>.5?G:k>.25?Y:R)}<g transform="translate(20 -30) scale(.62)">${face.replaceAll(Y,K)}</g>${weak>.3?`<path d="M190 -150L160 -80L205 -40L170 30" fill="none" stroke="${K}" stroke-width="13" stroke-linejoin="round" stroke-linecap="round"/>`:''}</g>`
 +(l1>0?at(390,850+(top-84-850)*l1*l1,e*Math.min(1,l1*3),ic(B,cam),-6):'')+(l2>0?at(630,850+(top-84-850)*l2*l2,e*Math.min(1,l2*3),ic(R,game),7):'')}
else if(t<23.42){const e=1-ez(p(t,23.24,.18)),look=bk(p(t,15.2,.4))*(1-ez(p(t,W[34]-.35,.25)));
 g=at(600,1180,look,phone(t,1,{dx:-24,dy:-10}));
 [['الإعدادات',34],['البطارية',35],['صحة البطارية',36]].forEach(([s,i],n)=>{const k=bk(p(t,W[i]-.06,.35))*e;g+=at(540,880+n*165,k,`<rect x="-340" y="-66" width="680" height="132" rx="40" fill="#fff" filter="url(#s)"/><circle cx="270" r="40" fill="${B}"/>${T(270,17,48,'#fff',n+1)}${T(-40,22,64,K,s)}`)});
 g+=at(540,1420,bk(p(t,W[38]-.06,.35))*e,`<rect x="-400" y="-100" width="800" height="200" rx="56" fill="${K}"/>${T(0,-8,66,'#fff','أقل من \u200e80%؟')}${T(0,68,58,Y,'فكّر تبدّلها',p(t,W[42]-.05,.15))}`)}
else if(t<27){const e=1-ez(p(t,26.82,.18)),b2=p(t,W[45]-.05,.35),fly=p(t,W[45]+.9,.0001);
 g=at(400-0,1230,bk(p(t,W[44]-.05,.4))*e,`<path d="M-130 -200H130Q160 -200 160 -170V210L0 95L-160 210V-170Q-160 -200 -130 -200Z" fill="${B}" stroke="${B}" stroke-width="24" stroke-linejoin="round" filter="url(#s)"/><g transform="translate(0 -70) scale(.68)">${eyes(t,22,0)}${mouths.smile}</g>`,-4)
 +at(760+Math.sin(t*4)*14,1230-Math.sin(t*4)*18,bk(b2)*e,`<g filter="url(#s)"><path d="M-130 10L140 -120L60 140L10 40Z" fill="${Y}" stroke="${Y}" stroke-width="20" stroke-linejoin="round"/></g><path d="M10 40L140 -120" stroke="${K}" stroke-width="14" stroke-linecap="round"/>`)}
else{const q=t-27;g=at(600,1150+Math.sin(t*3)*10,.88*bk(p(q,0,.4)),phone(t,1,{dx:0,dy:5}))+at(540,1580,bk(p(q,.9,.35)),`<rect x="-240" y="-62" width="480" height="124" rx="62" fill="${B}"/>${T(0,24,70,'#fff','ليش تك')}`)}
return `<svg width="1080" height="1920" style="position:absolute;inset:0"><defs><filter id="s" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="0" dy="18" stdDeviation="18" flood-color="#0b0640" flood-opacity=".25"/></filter></defs><rect width="1080" height="1920" fill="${C}"/>${g}</svg>`+caption(t)}
window.draw=t=>{document.body.innerHTML=scene(t)}
