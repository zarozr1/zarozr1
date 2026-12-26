// Photo background + phone "screen recording" look. Needs common.js, BG (name->data url) and SC=[[word,caption,bg,(t,e,t0)=>html],...]
const st=document.createElement('style');st.textContent=`.a{position:absolute}.ph{position:absolute;left:130px;width:820px;height:1330px;border-radius:104px;background:#0c0c10;box-shadow:0 0 0 3px #55555f,0 40px 90px rgba(0,0,0,.55)}
.sc{position:absolute;inset:20px;border-radius:86px;overflow:hidden;background:#EFEAE2;direction:rtl;color:${K}}
.sb{position:absolute;top:0;left:0;right:0;height:62px;color:#fff;font-size:28px;line-height:66px;direction:ltr;padding:0 56px;display:flex;justify-content:space-between}
.hd{position:absolute;top:0;left:0;right:0;height:176px;background:#1F2C34}.hd .n{position:absolute;right:166px;top:62px;color:#fff;font-size:44px;line-height:58px}.hd .s{position:absolute;right:166px;top:116px;color:#9fb0b8;font-size:27px;line-height:40px}
.b{position:absolute;border-radius:30px;padding:16px 28px;font-size:44px;line-height:1.42;box-shadow:0 2px 5px rgba(0,0,0,.18)}.me{left:26px;background:#D6F8C8;border-bottom-left-radius:6px;transform-origin:0 100%}.mu{right:26px;background:#fff;border-bottom-right-radius:6px;transform-origin:100% 100%}
.bt{border-radius:28px;text-align:center;font-size:44px;height:92px;line-height:90px}.sim{position:absolute;left:0;width:1080px;top:1650px;text-align:center;direction:rtl}.sim span{display:inline-block;background:rgba(0,0,0,.6);color:#fff;font-size:30px;line-height:48px;border-radius:24px;padding:4px 28px}
.st{position:absolute;top:168px;width:1080px;text-align:center;direction:rtl}.st span{display:inline-block;background:${B};color:#fff;font-size:40px;line-height:60px;padding:4px 34px;border-radius:34px}
.w .l{color:#fff;text-shadow:0 4px 22px rgba(0,0,0,.85),0 0 4px rgba(0,0,0,.6)}.w .h{color:${K}}.row{display:flex;align-items:center;justify-content:space-between}`;document.head.append(st);
const av=(s,t=1)=>`<svg width="${s}" height="${s}" viewBox="-100 -100 200 200" style="display:block"><circle r="100" fill="${B}"/><g transform="translate(0 -14) scale(.46)">${eyes(t,0,0)}${mouths.smile}</g></svg>`;
const sbar=(c='#fff')=>`<div class="sb" style="color:${c}"><span>9:41</span><span>●●●</span></div>`;
const head=(t,s='متصل الآن')=>`<div class="hd"></div>${sbar()}<div class="hd" style="background:none"><div class="a" style="right:44px;top:66px">${av(98,t)}</div><div class="n">ميوز</div><div class="s">${s}</div></div>`;
const ph=(y,inner,k=1)=>`<div class="ph" style="top:${y}px;transform:scale(${k})"><div class="sc">${inner}</div></div>`;
const bub=(c,top,k,html,x='')=>k<=.001?'':`<div class="b ${c}" style="top:${top}px;transform:scale(${k});${x}">${html}</div>`;
const dots=t=>[0,1,2].map(i=>`<span style="display:inline-block;width:18px;height:18px;border-radius:9px;background:#8a979d;margin:0 5px;transform:translateY(${Math.sin(t*10-i)*6}px)"></span>`).join('');
// fingertip: touch dot + ring at the tap time a
const tap=(t,a,x,y,x0=x+170,y0=y+330)=>{const m=ez(p(t,a-.5,.45)),r=p(t,a,.35),o=p(t,a-.5,.12)*(1-p(t,a+.35,.15));return o<=0?'':`<svg class="a" style="left:0;top:0;opacity:${o}" width="1080" height="1920"><circle cx="${x}" cy="${y}" r="${40+80*r}" fill="none" stroke="${B}" stroke-width="10" opacity="${r>0&&r<1?1-r:0}"/><circle cx="${x0+(x-x0)*m}" cy="${y0+(y-y0)*m}" r="${44-8*(r>0&&r<1)}" fill="rgba(70,54,245,.45)" stroke="#fff" stroke-width="7"/></svg>`};
const typed=(t,ws,a,b)=>ws.map((x,i)=>t>W[a+i]-.05?x:'').join(' ').trim();
const step=(s,k)=>`<div class="st"><span style="transform:scale(${k})">${s}</span></div>`;
const sim=s=>`<div class="sim"><span>${s}</span></div>`;
const btn=(s,bg,c,x='')=>`<div class="bt" style="background:${bg};color:${c};${x}">${s}</div>`;
const endS=t=>`<svg width="1080" height="1920" class="a" style="left:0;top:0"><defs><filter id="s" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="0" dy="18" stdDeviation="18" flood-color="#0b0640" flood-opacity=".25"/></filter></defs><rect width="1080" height="1920" fill="${C}"/>${at(600,1150+Math.sin(t*3)*10,.88*pop(t,W[EN]),phone(t,1,{dx:0,dy:5}))+at(540,1580,pop(t,W[EN]+.9),`<rect x="-240" y="-62" width="480" height="124" rx="62" fill="${B}"/>${T(0,24,70,'#fff','ليش تك')}`)}</svg>`;
const endL=[[1,'وتابعني!',EN],[0,'كل',EN+1,'يوم،',EN+2],[0,'معلومة',EN+3,'بتفيدك',EN+4]];
let L0;
window.draw=t=>{if(!L0){document.body.innerHTML='';window.IM={};for(const k in BG){const i=new Image();i.src=BG[k];i.className='a';i.style.cssText='left:0;top:0;width:1080px;height:1920px;opacity:0';document.body.append(i);IM[k]=i}L0=document.createElement('div');document.body.append(L0)}
const s=SC.map(x=>x[0]?W[x[0]]-.09:0);let i=s.length-1;while(s[i]>t)i--;const t0=s[i],t1=s[i+1]||99,x=SC[i];
let f=i;while(f&&SC[f-1][2]===x[2])f--;for(const k in IM){IM[k].style.opacity=k===x[2]?1:0;if(k===x[2])IM[k].style.transform=`scale(${1.06+.022*(t-s[f])})`}
L0.innerHTML=x[3](t,1,t0)+(x[2]?'<div class="w">':'<div>')+caption(t,x,t0,t1)+'</div>'};
