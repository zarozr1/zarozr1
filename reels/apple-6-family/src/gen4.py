import re
S='/tmp/claude-0/s/355067940433/scratchpad/'
ca=open(S+'ca.html',encoding='utf8').read()
FOL=ca[ca.index('<div class="s blue clip" id="s10">'):]
def T(i,top,size,text,st='',cl=''):
    return f'<div class="t {cl}" style="top:{top}px;font-size:{size}px;white-space:nowrap"><span id="{i}" style="{st}">{text}</span></div>\n'
def PILL(i,top,size,text,bg,fg): return T(i,top,size,text,f'background:{bg};color:{fg};border-radius:40px;padding:0 56px 22px')
def P(c='#fff',b=''): # person
    return f'<svg viewBox="0 0 20 20" width="100%" height="100%"><circle cx="10" cy="7" r="4" fill="{c}"/><path d="M2 20c0-5 3.500-8 8-8s8 3 8 8z" fill="{c}"/>{b}</svg>'
def WV(i,l,top,n,h,col,seed=1):
    import math
    return f'<div class="wv" id="{i}" style="left:{l}px;top:{top}px;height:{h}px;color:{col}">'+''.join(f'<i style="height:{round(h*(.25+.75*abs(math.sin(k*1.7+seed)*math.cos(k*.6+seed*2))))}px"></i>' for k in range(n))+'</div>'
def SC(n,cl,body): return f'<div class="s {cl} clip" id="s{n}"><div class="in">\n{body}</div></div>\n'
def B(i,st,inner='',cl=''): return f'<div class="abs {cl}" id="{i}" style="{st}">{inner}</div>\n'
CALL='<path d="M5 2c-1.500 0-3 1.500-3 3 0 7 6 13 13 13 1.500 0 3-1.500 3-3l-4-3-2.200 1.800C10 13 7 10 6.200 8.200L8 6z" fill="#fff"/>'
HAND='<path d="M6 1.500c1.500 0 2 1 2 2V10l6.500 1.200c1.700.3 2.500 1.300 2.300 3L16 20c-.2 1.200-1 2-2.200 2H8c-1 0-1.800-.4-2.400-1.200L1.500 15c-.8-1.200.7-2.700 2-1.800L4 13.500v-10c0-1 .5-2 2-2z" fill="#15171c" stroke="#fff" stroke-width="1" stroke-linejoin="round"/>'
def HD(i,l,top): return f'<svg id="{i}" class="abs" style="left:{l}px;top:{top}px" width="170" height="206" viewBox="0 0 19 23">{HAND}</svg>\n'
def LIST(rows,ids): return ''.join(B(f'{ids}{k}',f'left:80px;top:{560+k*190}px;width:920px;height:160px;border-radius:44px;background:#fff;color:var(--ink);font-size:72px;line-height:142px;text-align:right;direction:rtl;padding-right:170px;white-space:nowrap',f'<div class="abs" style="right:28px;top:28px;width:104px;height:104px;border-radius:52px;background:var(--acc);color:#fff;font-size:66px;line-height:98px;text-align:center">{k+1}</div>{t}') for k,t in enumerate(rows))
RED='#ff6b5e';GR='#1f9d5b'
# ---------------- mom-voice
m=SC(1,'',T('a1',300,150,'أمك بتتصل')+
 B('ap','left:310px;top:540px;width:460px;height:700px',f'<div class="ph" style="inset:0"><div style="background:#2b2e37"><div class="abs rg" style="left:114px;top:80px;width:200px;height:200px;border-radius:100px;background:#a49dff"></div><div class="abs" style="left:114px;top:80px;width:200px;height:200px;border-radius:100px;background:var(--acc);padding:30px 30px 0;overflow:hidden">{P()}</div><div class="t" style="left:0;width:428px;top:290px;font-size:110px;color:#fff">أمي</div><div class="abs" style="left:50px;top:510px;width:120px;height:120px;border-radius:60px;background:{RED}"></div><div class="abs" id="ok" style="left:258px;top:510px;width:120px;height:120px;border-radius:60px;background:{GR};padding:26px"><svg viewBox="0 0 20 20" width="68" height="68">{CALL}</svg></div></div></div>')+
 f'<svg id="a4" class="abs" style="left:150px;top:640px" width="130" height="170" viewBox="0 0 13 17"><path d="M6.500 1C9 5 12 8 12 11a5.500 5.500 0 0 1-11 0C1 8 4 5 6.500 1z" fill="#4b3dff"/></svg>'
 f'<svg id="a5" class="abs" style="left:810px;top:830px" width="110" height="144" viewBox="0 0 13 17"><path d="M6.500 1C9 5 12 8 12 11a5.500 5.500 0 0 1-11 0C1 8 4 5 6.500 1z" fill="#a49dff"/></svg>'+
 PILL('a2',1280,112,'بدها مصاري هلأ',RED,'var(--ink)'))
m+=SC(2,'dark',B('b0','left:340px;top:380px;width:400px;height:400px;border-radius:200px;background:#2b2e37;padding:70px 60px 0;overflow:hidden',P(RED))+
 T('b1',880,205,'مش أمك!',f'color:{RED}'))
m+=SC(3,'',T('c1',310,130,'هاد صوتها')+B('c2','left:90px;top:540px;width:900px;height:250px;border-radius:50px;background:#fff',WV('w1',60,45,38,160,'var(--ink)'))+
 T('c4',800,100,'↓','color:var(--acc)')+B('c3','left:90px;top:970px;width:900px;height:250px;border-radius:50px;background:var(--acc);overflow:hidden',WV('w2',60,45,38,160,'#fff'))+
 PILL('c5',1270,110,'منسوخ','var(--ink)','#fff'))
fr=''.join(f'<div class="abs" style="left:{20+k*172}px;top:20px;width:160px;height:260px;border-radius:20px;background:{"#3d414c" if k%2 else "#4d525f"}"></div>' for k in range(5))
m+=SC(4,'dark',T('d1',330,106,'بيكفيهم مقطع قصير')+B('d2','left:90px;top:640px;width:900px;height:300px;border-radius:36px;background:#2b2e37;overflow:hidden',fr)+
 B('d3','left:360px;top:610px;width:360px;height:360px;border-radius:36px;border:14px solid #a49dff;background:rgba(75,61,255,.35)','<svg class="abs" style="left:106px;top:96px" width="140" height="140" viewBox="0 0 10 10"><path d="M2 1l7 4-7 4z" fill="#fff"/></svg>')+
 PILL('d4',1100,110,'من فيديو منشور','#fff','var(--acc)'))
m+=SC(5,'blue',T('e1',320,130,'وبيحكوا فيه')+B('e2','left:90px;top:600px;width:900px;height:520px;border-radius:60px 60px 60px 12px;background:#fff;color:var(--ink)','<div class="t" id="e3" style="left:20px;width:860px;top:50px;font-size:100px;line-height:1.45;direction:rtl"></div>'+WV('w3',90,390,36,90,'var(--acc)',3))+
 PILL('e4',1200,120,'اللي بدهم إياه','var(--ink)','#fff'))
m+=SC(6,'',T('f1',320,190,'شو تعمل؟')+B('f2',f'left:340px;top:690px;width:400px;height:400px;border-radius:200px;background:{RED}',f'<svg class="abs" id="f3" style="left:95px;top:95px" width="210" height="210" viewBox="0 0 20 20">{CALL}</svg>')+HD('f5',600,960)+PILL('f4',1180,150,'سكّر الخط','var(--ink)','#fff'))
m+=SC(7,'dark',T('g1',320,140,'اتصل إنت عليها')+B('g2','left:90px;top:600px;width:900px;height:440px;border-radius:60px;background:#fff;color:var(--ink)',f'<div class="abs" style="left:640px;top:90px;width:200px;height:200px;border-radius:100px;background:var(--acc);padding:30px 30px 0;overflow:hidden">{P()}</div><div class="t" style="left:220px;width:390px;top:60px;font-size:130px;text-align:right">أمي</div><div class="t" style="left:220px;width:390px;top:240px;font-size:64px;text-align:right;color:var(--mid);direction:ltr">07•••••••</div><div class="abs" id="g3" style="left:50px;top:110px;width:180px;height:180px;border-radius:90px;background:{GR};padding:42px"><svg viewBox="0 0 20 20" width="96" height="96">{CALL}</svg></div>')+
 PILL('g4',1150,120,'رقمها المحفوظ','var(--acc)','#fff'))
fam=''.join(f'<div class="abs fm" style="left:{l}px;top:{t}px;width:200px;height:200px;border-radius:100px;background:{c};padding:30px 30px 0;overflow:hidden">{P(x)}</div>' for l,t,c,x in [(110,600,'#fff','var(--acc)'),(770,600,'#fff','var(--acc)'),(110,1010,'var(--ink)','#fff'),(770,1010,'var(--ink)','#fff')])
m+=SC(8,'blue',T('h1',320,150,'كلمة سر للعيلة')+fam+B('h2','left:380px;top:750px;width:320px;height:360px','<svg width="320" height="360" viewBox="0 0 16 18"><path d="M4 8V5a4 4 0 0 1 8 0v3" fill="none" stroke="#fff" stroke-width="2"/><rect x="1" y="7.500" width="14" height="10" rx="2.500" fill="#fff"/><circle cx="8" cy="11.500" r="1.500" fill="#4b3dff"/><path d="M8 12v3" stroke="#4b3dff" stroke-width="1.400" stroke-linecap="round"/></svg>')+T('h3',1250,96,'اتفقوا عليها اليوم'))
m+=SC(9,'',B('i1','left:200px;top:330px;width:800px;height:220px;border-radius:60px 60px 12px 60px;background:var(--acc);color:#fff;font-size:100px;line-height:200px;text-align:center;direction:rtl','شو كلمة السر؟')+
 B('i2','left:80px;top:610px;width:480px;height:220px;border-radius:60px 60px 60px 12px;background:#fff;font-size:120px;line-height:190px;text-align:center;direction:rtl','أأأ...')+
 T('i3',910,200,'ولا قرش',f'background:{RED};border-radius:50px;padding:0 70px 50px'))
m+=SC(10,'dark',T('z1',330,150,'احفظه')+LIST(['سكّر الخط','اتصل إنت على رقمها','اسأل عن كلمة السر'],'zl')+PILL('z2',1200,104,'ابعته لجروب العيلة','var(--acc)','#fff'))
m+=FOL.replace('id="s10"','id="s11"')
mj='''const $$=s=>document.querySelectorAll(s);const press=(s,t)=>tl.fromTo(s,{scale:1},{scale:.82,duration:.1,yoyo:true,repeat:1,immediateRender:false},t);
// 1
tl.fromTo("#ap",{rotation:-3},{rotation:3,duration:.09,yoyo:true,repeat:Math.round((starts[1]-.1)/.09),ease:"sine.inOut"},0);tl.fromTo(".rg",{scale:1,opacity:.7},{scale:1.7,opacity:0,duration:.7,repeat:4,ease:"power1.out"},0);tl.from("#a4",{y:-160,opacity:0,duration:.4,ease:"power2.in"},at("وبتبكي"));tl.to("#a4",{y:230,opacity:0,duration:.9,ease:"power1.in"},at("وبتبكي")+.6);tl.from("#a5",{y:-160,opacity:0,duration:.4,ease:"power2.in"},at("وبتبكي")+.3);tl.to("#a5",{y:200,opacity:0,duration:.9,ease:"power1.in"},at("وبتبكي")+1);pop("#a2",at("وبدها"));
// 2
circ(2,540,600);pop("#b0",at("بس"));pop("#b1",at("مش"),{scale:2.4});tl.fromTo("#b0",{x:0},{x:16,duration:.05,yoyo:true,repeat:7,ease:"none"},at("أمك",2));
// 3
side(3);rise("#c1",at("هاد"));pop("#c2",at("هاد")+.05);tl.from("#w1 i",{scaleY:.15,duration:.25,stagger:.015},at("صوتها"));rise("#c4",at("منسوخ")-.2);tl.set("#c3",{opacity:0},0);tl.set("#c3",{opacity:1},at("منسوخ")-.1);tl.fromTo("#c3",{y:-430},{y:0,duration:.45,ease:"power3.inOut"},at("منسوخ")-.1);tl.fromTo("#w2 i",{scaleY:.2},{scaleY:1,duration:.25,stagger:.015},at("بالذكاء"));pop("#c5",at("منسوخ")+.2,{rotation:-8});
// 4
up(4);rise("#d1",at("بيكفيهم"));tl.from("#d2",{x:1100,duration:.45,ease:"power4.out"},at("بيكفيهم")+.05);tl.from("#d3",{scale:2.4,opacity:0,duration:.35,ease:"power3.out"},at("قصير"));pop("#d4",at("فيديو"));
// 5
side(5,-1);rise("#e1",at("وبيحكوا"));pop("#e2",at("وبيحكوا")+.05);type("#e3","يمّا، أنا بالمستشفى، ابعتلي مصاري!",at("وبيحكوا")+.15,1.1);tl.fromTo("#w3 i",{scaleY:.25},{scaleY:1,duration:.12,stagger:{each:.03,repeat:1,yoyo:true}},at("وبيحكوا")+.2);pop("#e4",at("بدهم"));
// 6
up(6);rise("#f1",at("شو"));pop("#f2",at("شو")+.15);tl.from("#f5",{x:250,y:400,duration:.4,ease:"power3.out"},at("سكّر")-.4);press("#f2",at("سكّر"));tl.to("#f3",{rotation:135,transformOrigin:"50% 50%",duration:.25},at("سكّر")+.1);pop("#f4",at("سكّر")+.1);
// 7
side(7);rise("#g1",at("واتصل"));pop("#g2",at("واتصل")+.05);tl.fromTo("#g3",{scale:1},{scale:1.15,duration:.16,yoyo:true,repeat:5},at("إنت"));pop("#g4",at("رقمها"));
// 8
circ(8,540,900);pop("#h2",at("واتفقوا"));tl.from(".fm",{scale:0,duration:.35,stagger:.1,ease:"back.out(2)"},at("واتفقوا")+.1);rise("#h3",at("اليوم")-.1);rise("#h1",at("كلمة"),{y:-60});tl.fromTo("#h2",{rotation:0},{rotation:6,duration:.1,yoyo:true,repeat:3,immediateRender:false},at("سر"));
// 9
up(9);pop("#i1",at("اللي",2));pop("#i2",at("بيعرفها")-.1);pop("#i3",at("ولا"),{scale:2.2,rotation:-8});
// 10
side(10,-1);rise("#z1",at("واحفظه"));[0,1,2].forEach(k=>tl.from("#zl"+k,{x:1100,duration:.32,ease:"power4.out"},at("واحفظه")+.08+k*.13));pop("#z2",at("وابعته"));
'''
fol=open(S+'follow.js').read()
# ---------------- whatsapp-check
EYE='<svg width="100%" viewBox="0 0 24 14"><path d="M1 7c3-4 7-6 11-6s8 2 11 6c-3 4-7 6-11 6S4 11 1 7z" fill="#fff" stroke="#15171c" stroke-width="1.200"/><g class="iris"><circle cx="12" cy="7" r="4" fill="#ff6b5e"/><circle cx="12" cy="7" r="1.800" fill="#15171c"/></g></svg>'
bub=lambda l,t,w,c:f'<div class="abs bb" style="left:{l}px;top:{t}px;width:{w}px;height:86px;border-radius:43px;background:{c}"></div>'
CHAT='<svg viewBox="0 0 20 20" width="100%" height="100%"><path d="M10 2a8 7.500 0 0 1 0 15c-1.200 0-2.500-.3-3.500-.7L2.500 18l1-3.500A7.500 7.500 0 0 1 10 2z" fill="#fff"/><path d="M6.500 8h7M6.500 11h4.500" stroke="#1f9d5b" stroke-width="1.400" stroke-linecap="round"/></svg>'
import math
gp=''.join(f'<rect x="8.700" y="0.500" width="2.600" height="4" rx="1" transform="rotate({k*45} 10 10)" fill="#15171c"/>' for k in range(8))
GEAR=f'<svg id="gr" class="abs" style="left:300px;top:30px" width="260" height="260" viewBox="0 0 20 20">{gp}<circle cx="10" cy="10" r="6.500" fill="#15171c"/><circle cx="10" cy="10" r="2.600" fill="#fff"/></svg>'
LAP='<svg viewBox="0 0 20 20" width="100%" height="100%"><rect x="3" y="4" width="14" height="9" rx="1.500" fill="none" stroke="{c}" stroke-width="1.600"/><path d="M1 16h18" stroke="{c}" stroke-width="1.800" stroke-linecap="round"/></svg>'
def DEV(i,top,name,sub,bad=0):
    c=RED if bad else '#4b3dff'
    return B(i,f'left:80px;top:{top}px;width:920px;height:230px;border-radius:50px;background:#fff;color:var(--ink)',f'<div class="abs" style="right:40px;top:45px;width:140px;height:140px;border-radius:40px;background:{"#ffe1de" if bad else "var(--soft)"};padding:22px">{LAP.replace("{c}",c)}</div><div class="t" style="left:40px;width:670px;top:18px;font-size:84px;text-align:right">{name}</div><div class="t" style="left:40px;width:670px;top:130px;font-size:50px;font-weight:500;text-align:right;color:#6f6d67">{sub}</div>')
w=SC(1,'dark',T('a1',300,124,'حدا بيقرأ واتسابك؟')+B('ap','left:330px;top:560px;width:420px;height:640px','<div class="ph" style="inset:0;box-shadow:0 0 0 8px #3d414c"><div style="background:#e9e5da">'+bub(24,60,220,'#fff')+bub(140,175,224,'#a49dff')+bub(24,290,260,'#fff')+bub(110,405,254,'#a49dff')+bub(24,520,180,'#fff')+'</div></div>')+
 B('ey','left:610px;top:480px;width:380px',EYE)+PILL('a2',1250,120,'هلأ؟',RED,'var(--ink)'))
w+=SC(2,'blue',T('b1',340,170,'افحص')+B('b0','left:290px;top:640px;width:500px;height:500px;border-radius:250px;border:26px solid #ffffff44')+
 '<svg class="abs" style="left:290px;top:640px" width="500" height="500" viewBox="0 0 100 100"><circle id="rn" cx="50" cy="50" r="47.400" fill="none" stroke="#fff" stroke-width="5.200" transform="rotate(-90 50 50)"/></svg>'+T('b2',690,290,'10')+T('b3',1220,130,'ثواني بس'))
w+=SC(3,'',T('c1',340,150,'افتح واتساب')+B('c2',f'left:340px;top:680px;width:400px;height:400px;border-radius:100px;background:{GR};padding:60px',CHAT)+HD('c3',620,960))
w+=SC(4,'dark',PILL('d1',320,130,'على الآيفون','var(--acc)','#fff')+'<div class="card" id="d2" style="color:var(--ink);left:110px;top:640px;width:860px;height:520px;border-radius:60px">'+GEAR+'<div class="t" style="left:0;width:860px;top:310px;font-size:120px">الإعدادات</div></div>'+HD('d3',640,770))
w+=SC(5,'blue',PILL('e1',320,130,'على الأندرويد','var(--ink)','#fff')+'<div class="card" id="e2" style="left:110px;top:640px;width:860px;height:520px;border-radius:60px;color:var(--ink)">'+''.join(f'<div class="abs dt" style="left:394px;top:{50+k*88}px;width:64px;height:64px;border-radius:32px;background:var(--acc)"></div>' for k in range(3))+'<div class="t" style="left:0;width:860px;top:320px;font-size:110px">الثلاث نقاط</div></div>'+HD('e3',560,760))
w+=SC(6,'dark',T('f1',330,150,'وافتح')+B('f0','left:80px;top:600px;width:920px;height:180px;border-radius:44px;background:#2b2e37')+B('f2','left:80px;top:810px;width:920px;height:220px;border-radius:50px;background:#fff;color:var(--ink);font-size:104px;line-height:195px;text-align:center;direction:rtl;white-space:nowrap','الأجهزة المرتبطة')+B('f9','left:80px;top:1060px;width:920px;height:180px;border-radius:44px;background:#2b2e37')+HD('f3',110,940))
w+=SC(7,'',T('g1',310,112,'كل جهاز عليه حسابك')+DEV('g2',540,'لابتوب الشغل','نشط اليوم')+DEV('g3',810,'كمبيوتر البيت','نشط مبارح')+DEV('g4',1080,'متصفح غريب','نشط هلأ',1))
w+=SC(8,'dark',T('h1',340,140,'جهاز ما بتعرفه؟')+DEV('h2',680,'متصفح غريب','نشط هلأ',1)+T('h3',940,330,'؟',f'color:{RED}'))
w+=SC(9,'blue',DEV('i1',380,'متصفح غريب','نشط هلأ',1)+B('i3',f'left:140px;top:760px;width:800px;height:240px;border-radius:60px;background:{RED};color:var(--ink);font-size:120px;line-height:215px;text-align:center;direction:rtl;white-space:nowrap','تسجيل الخروج')+HD('i2',560,500)+T('i4',1130,170,'طلع!'))
q=''.join(f'<div class="abs qd" style="left:{l}px;top:{t}px;width:410px;height:340px;border-radius:56px;background:#fff;padding:40px 105px"><div style="width:200px;height:200px">{LAP.replace("{c}","#15171c")}</div><svg class="abs qk" style="left:155px;top:210px" width="100" height="100" viewBox="0 0 10 10"><circle cx="5" cy="5" r="5" fill="{GR}"/><path d="M2.700 5.200l1.700 1.700L7.500 3.600" fill="none" stroke="#fff" stroke-width="1.200" stroke-linecap="round" stroke-linejoin="round"/></svg></div>' for l,t in [(560,570),(110,570),(560,940),(110,940)])
w+=SC(10,'',T('j1',320,140,'ممكن يكونوا 4')+q+T('j2',1310,100,'افحصهم كلهم','color:var(--acc)'))
w+=SC(11,'dark',T('z1',330,150,'احفظه')+LIST(['آيفون: الإعدادات','أندرويد: الثلاث نقاط','الأجهزة المرتبطة'],'zl')+PILL('z2',1200,104,'ابعته للي بتحبهم','var(--acc)','#fff'))
w+=FOL.replace('id="s10"','id="s12"')
wj='''const $$=s=>document.querySelectorAll(s);const press=(s,t)=>tl.fromTo(s,{scale:1},{scale:.88,duration:.1,yoyo:true,repeat:1,immediateRender:false},t);const hand=(s,t)=>tl.from(s,{x:250,y:450,duration:.38,ease:"power3.out"},t-.38);
// 1
tl.from(".bb",{scale:.3,opacity:0,duration:.25,stagger:.2,ease:"back.out(2)"},.1);tl.from("#ey",{x:480,duration:.4,ease:"back.out(1.4)"},at("بيقرأ")-.1);tl.fromTo(".iris",{x:3},{x:-4,duration:.3,yoyo:true,repeat:5,ease:"sine.inOut"},at("بيقرأ")+.2);pop("#a2",at("هلأ"),{scale:2});
// 2
circ(2,540,890);rise("#b1",at("افحص"));tl.fromTo("#rn",{strokeDasharray:298,strokeDashoffset:0},{strokeDashoffset:298,duration:starts[2]-at("افحص"),ease:"none"},at("افحص"));pop("#b2",at("بعشر"),{scale:1.8});rise("#b3",at("ثواني"));
// 3
up(3);rise("#c1",at("افتح"));pop("#c2",at("افتح")+.05);hand("#c3",at("واتساب"));press("#c2",at("واتساب"));tl.to("#c2",{scale:7,duration:.35,ease:"power2.in"},starts[3]-.12);
// 4
side(4);pop("#d1",at("على"));pop("#d2",at("الآيفون"));tl.to("#gr",{rotation:180,transformOrigin:"50% 50%",duration:1.4,ease:"power1.inOut"},at("ادخل")-.2);hand("#d3",at("الإعدادات"));press("#d2",at("الإعدادات"));
// 5
side(5,-1);pop("#e1",at("وعلى"));pop("#e2",at("الأندرويد"));tl.fromTo(".dt",{scale:1},{scale:1.35,duration:.15,stagger:.14,yoyo:true,repeat:1},at("الثلاث"));hand("#e3",at("نقاط"));press("#e2",at("نقاط"));
// 6
up(6);rise("#f1",at("وافتح"));["#f0","#f2","#f9"].forEach((s,i)=>rise(s,at("وافتح")+i*.07));hand("#f3",at("المرتبطة"));press("#f2",at("المرتبطة"));tl.to("#f2",{backgroundColor:"#a49dff",duration:.15},at("المرتبطة")+.05);
// 7
side(7);rise("#g1",at("هون"));["بتشوف","جهاز","مفتوح"].forEach((x,i)=>tl.from("#g"+(i+2),{x:1100,duration:.34,ease:"power4.out"},at(x)));
// 8
circ(8,540,800);rise("#h1",at("في",2));pop("#h2",at("جهاز",2));pop("#h3",at("بتعرفه"),{scale:2});tl.fromTo("#h2",{rotation:0},{rotation:2,duration:.07,yoyo:true,repeat:5,immediateRender:false},at("بتعرفه"));
// 9
side(9,-1);hand("#i2",at("اكبس",2)+.1);press("#i1",at("اكبس",2)+.1);pop("#i3",at("عليه",2));tl.to("#i2",{x:250,y:430,duration:.3,ease:"power2.inOut"},at("وسجّل")-.15);press("#i3",at("خروج"));tl.to("#i1",{x:-1200,rotation:-12,duration:.4,ease:"power3.in"},at("خروج")+.12);pop("#i4",at("خروج")+.35,{scale:2});
// 10
up(10);tl.from(".qd",{scale:.3,opacity:0,duration:.32,stagger:.12,ease:"back.out(2)"},at("وانتبه"));rise("#j1",at("ممكن"));tl.from(".qk",{scale:0,transformOrigin:"50% 50%",duration:.25,stagger:.16,ease:"back.out(3)"},at("فافحصهم"));rise("#j2",at("فافحصهم"));
// 11
side(11);rise("#z1",at("واحفظه"));[0,1,2].forEach(k=>tl.from("#zl"+k,{x:1100,duration:.32,ease:"power4.out"},at("واحفظه")+.08+k*.13));pop("#z2",at("وابعته"));
'''
def out(b,h,j,n):
    open(S+b+'.html','w',encoding='utf8').write(h+'</div>' if not h.rstrip().endswith('</div>\n</div>') and h.count('<div')-h.count('</div>')<0 else h)
    f=re.sub(r'up\(12\)',f'up({n})',fol).replace('// 12',f'// {n}').rstrip()+'\n'
    open(S+b+'.js','w',encoding='utf8').write(j+f); print(b,h.count('<div'),h.count('</div>'))
if __name__=='__main__':
    out('mv',m,mj,11); out('wc',w,wj,12)
