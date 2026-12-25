from lib5 import *
import math
def SV(i,l,t,w,h,vb,inner,cl='',st=''): return f'<svg {"id="+chr(34)+i+chr(34) if i else ""} class="abs {cl}" style="left:{l}px;top:{t}px;overflow:visible;{st}" width="{w}" height="{h}" viewBox="{vb}">{inner}</svg>\n'
R=lambda x,y,w,h,r,f,e='':f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {e}/>'
C=lambda x,y,r,f,e='':f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {e}/>'
DEF='''<svg width="0" height="0" style="position:absolute"><defs>
<linearGradient id="gBe" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f1e8d2"/><stop offset="1" stop-color="#cbbd9c"/></linearGradient>
<linearGradient id="gSi" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fbfbfd"/><stop offset="1" stop-color="#b4b7c2"/></linearGradient>
<linearGradient id="gWh" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#dcdde4"/></linearGradient>
<linearGradient id="gDk" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4a4e5a"/><stop offset="1" stop-color="#1c1e25"/></linearGradient>
<linearGradient id="gOr" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffa06b"/><stop offset="1" stop-color="#e0591f"/></linearGradient>
<linearGradient id="gSc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8f86ff"/><stop offset=".55" stop-color="#4b3dff"/><stop offset="1" stop-color="#ff8a7a"/></linearGradient>
<radialGradient id="gLe" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#7d8cff"/><stop offset=".4" stop-color="#232a55"/><stop offset="1" stop-color="#07080d"/></radialGradient>
</defs></svg>'''
# ---- devices: (viewBox, inner)
def chips(seed=0): return ''.join(R(12+(k%8)*14,12+(k//8)*17,10,5.5,.8,'#15171c')+''.join(R(13+(k%8)*14+q*2.200,10.8+(k//8)*17,1,7.900,0,'#c9ccd6') for q in range(4))+R(12+(k%8)*14,12+(k//8)*17,10,5.5,.8,'#15171c') for k in range(32))
BOARD=('0 0 130 88',R(1,1,128,86,3,'#1c7a4a')+R(1,1,128,86,3,'none','stroke="#0f5a34" stroke-width="1.500"')+''.join(f'<path d="M{8+k*9} 4v{70+k%3*5}" stroke="#2f9c63" stroke-width=".6"/>' for k in range(14))+chips()+R(100,76,22,6,1,'#d9b24a')+C(12,80,3,'#c9ccd6')+C(24,80,3,'#c9ccd6'))
MAC84=('0 0 100 130',R(4,4,92,108,7,'url(#gBe)')+R(10,112,80,14,3,'#bfb08d')+R(14,14,72,56,5,'#8d815f')+R(18,18,64,48,4,'#dfe6e0')+'<path d="M38 34v5M62 34v5M40 50q10 8 20 0" stroke="#15171c" stroke-width="3" fill="none" stroke-linecap="round"/>'+R(52,86,34,4,2,'#6d6246')+R(14,84,14,7,1.500,'#a99b76'))
def LAPT(c='#ffd66b'): return ('0 0 160 104',R(18,2,124,82,6,c)+R(22,6,116,74,3,'#0b0c10')+R(24,8,112,70,2,'url(#gSc)')+R(4,84,152,12,5,c)+R(66,84,28,4,2,'rgba(0,0,0,.25)')+R(4,92,152,4,2,'rgba(0,0,0,.18)'))
PIPPIN=('0 0 160 130',R(10,10,140,58,8,'url(#gWh)')+R(24,20,96,14,3,'#c6c8d2')+R(28,25,88,4,2,'#15171c')+C(134,27,5,'#1f9d5b')+R(24,44,26,12,3,'#c6c8d2')+R(56,44,26,12,3,'#c6c8d2')+'<path d="M80 68v14" stroke="#8d8b84" stroke-width="3"/><path d="M34 96q46-26 92 0q12 8 8 22q-6 12-18 2q-10-10-36-10t-36 10q-12 10-18-2q-4-14 8-22z" fill="url(#gWh)" stroke="#b4b7c2" stroke-width="1.500"/>'+R(44,98,4,14,1,'#15171c')+R(39,103,14,4,1,'#15171c')+C(80,102,6,'#4b4e5a')+C(108,101,3.500,'#ff6b5e')+C(116,106,3.500,'#4b3dff')+C(108,111,3.500,'#1f9d5b')+C(100,106,3.500,'#ffb020'))
QTAKE=('0 0 150 100','<path d="M14 24q0-10 12-10h98q12 0 12 10v46q0 14-14 14H28q-14 0-14-14z" fill="url(#gDk)"/>'+R(14,24,122,8,0,'rgba(255,255,255,.12)')+C(48,54,22,'#0b0c10')+C(48,54,17,'url(#gLe)')+C(42,48,4,'#fff','opacity=".5"')+R(88,40,34,20,4,'#e8ecff','class="fl"')+R(92,68,24,7,3,'#8d8b84')+R(100,6,22,9,4,'#8d8b84'))
def NEWT(tx=''): return ('0 0 100 160',R(4,4,92,152,9,'#2c3a35')+R(4,4,92,152,9,'none','stroke="#1a2320" stroke-width="2"')+R(12,14,76,116,3,'#c4d2b4')+tx+''.join(R(16+k*18,136,13,9,2,'#46574f') for k in range(4)))
HIFI=('0 0 200 110',R(4,14,192,82,8,'url(#gWh)')+R(14,22,172,66,4,'#1c1e25')+C(52,55,24,'#2f323c')+C(52,55,10,'#0b0c10')+C(148,55,24,'#2f323c')+C(148,55,10,'#0b0c10')+C(100,55,14,'#2f323c')+R(88,-14,24,30,3,'#fff','stroke="#b4b7c2"')+R(91,-11,18,11,1,'#9fb4c9')+C(100,8,5,'#d5d7df'))
CLOTH=('0 0 100 100','<path d="M8 14q42-8 84 0q-6 38 0 74q-42 8-84 0q6-38 0-74z" fill="#c9ccd6"/><path d="M92 14q-6 38 0 74l-18-4q-4-34 0-66z" fill="#b1b4c0"/>'+R(18,74,20,7,2,'#a3a6b3'))
def IPOD(w='wh',scr='',body='url(#gWh)',wh='#d5d7df'): return ('0 0 100 164',R(2,2,96,160,11,body,'stroke="#b4b7c2" stroke-width="1.500"')+R(12,12,76,54,4,'#15171c')+R(14,14,72,50,3,'#c9dcea')+scr+C(50,112,34,wh)+f'<g class="{w}">'+'<path d="M50 84v8M50 132v8M22 112h8M70 112h8" stroke="#8d8b84" stroke-width="3" stroke-linecap="round"/></g>'+C(50,112,13,body))
NOTE='<path d="M8 18V5l10-3v12" fill="none" stroke="{c}" stroke-width="2.400"/><ellipse cx="5.500" cy="18" rx="3.500" ry="2.800" fill="{c}"/><ellipse cx="15.500" cy="14.500" rx="3.500" ry="2.800" fill="{c}"/>'
SHUF=('0 0 44 150',R(2,2,40,146,8,'url(#gWh)','stroke="#b4b7c2" stroke-width="1.500"')+C(22,52,15,'#d5d7df')+C(22,52,6,'#fff')+C(22,96,2.500,'#1f9d5b'))
NANO=('0 0 64 150',R(2,2,60,146,7,'#8f86ff')+R(9,10,46,38,3,'#c9dcea')+C(32,96,23,'#fff')+C(32,96,9,'#8f86ff'))
BUD=('0 0 90 130','<path d="M50 6c22 0 34 16 34 32 0 14-10 24-24 26l-4 2v52q0 8-9 8t-9-8V62C22 54 14 44 16 32 18 16 32 6 50 6z" fill="url(#gWh)" stroke="#c6c8d2" stroke-width="1.500"/><ellipse cx="30" cy="36" rx="8" ry="13" fill="#3a3e4a"/>'+R(41,112,12,10,4,'#b4b7c2')+R(52,20,14,5,2.500,'#3a3e4a'))
ICO=['#1f9d5b','#ffb020','#4b3dff','#ff6b5e','#a49dff','#5aa9e6','#8d8b84','#ff9e7a','#36c2a0','#e8c14b','#6f7bff','#c9ccd6']
IPH07=('0 0 100 188',R(1,1,98,186,16,'#c9ccd6')+R(4,4,92,180,13,'#0b0c10')+R(9,28,82,122,1,'#1a1c24')+''.join(R(14+(k%4)*19,36+(k//4)*22,14,14,3.500,ICO[k%12]) for k in range(16))+R(38,14,24,3,1.500,'#4a4e5a')+C(50,167,10,'#15171c','stroke="#4a4e5a" stroke-width="1"')+R(46,163,8,8,2,'none','stroke="#8d8b84" stroke-width="1.200"'))
IPH18=('0 0 100 208',R(1,1,98,206,19,'url(#gOr)')+R(3.500,3.500,93,201,16.500,'#0b0c10')+R(6,6,88,196,14,'url(#gSc)')+R(36,12,28,8,4,'#0b0c10')+''.join(R(13+(k%4)*19.500,122+(k//4)*21,14,14,4.500,'rgba(255,255,255,.85)') for k in range(8))+R(12,168,76,24,9,'rgba(255,255,255,.3)')+R(36,196,28,2,1,'#fff'))
LENS=lambda x,y,r:C(x,y,r,'#1c1e25')+C(x,y,r*.82,'url(#gLe)')+C(x-r*.25,y-r*.28,r*.16,'#fff','opacity=".6"')
IPH18B=('0 0 100 208',R(1,1,98,206,19,'url(#gOr)')+R(6,8,88,50,15,'#c94d18')+LENS(23,22,11)+LENS(23,45,11)+LENS(46,33.500,11)+C(80,20,4.500,'#fff5d8')+C(80,46,3,'#1c1e25')+R(14,76,72,110,9,'#ffb68d','opacity=".45"'))
IPH07B=('0 0 100 188',R(1,1,98,186,16,'url(#gSi)')+'<path d="M1 142h98v29a16 16 0 0 1-16 16H17a16 16 0 0 1-16-16z" fill="#1c1e25"/>'+LENS(20,18,7))
WATCH=('0 0 100 160',R(24,0,52,46,8,'#ff6b5e')+R(24,114,52,46,8,'#ff6b5e')+R(12,32,76,96,22,'url(#gDk)')+R(18,38,64,84,17,'#0b0c10')+C(50,80,24,'none','stroke="#1f9d5b" stroke-width="5" stroke-dasharray="110 151"')+C(50,80,16,'none','stroke="#ffb020" stroke-width="5" stroke-dasharray="70 101"')+R(88,66,6,18,3,'#8d8b84'))
IPAD=('0 0 130 170',R(1,1,128,168,10,'#b4b7c2')+R(4,4,122,162,8,'#0b0c10')+R(9,9,112,152,3,'url(#gSc)')+''.join(R(20+(k%4)*24,24+(k//4)*28,16,16,4,'rgba(255,255,255,.85)') for k in range(8)))
AIRTAG=('0 0 100 100',C(50,50,48,'url(#gSi)')+C(50,50,38,'#fff')+C(50,50,10,'#4b3dff')+C(50,50,22,'none','stroke="#a49dff" stroke-width="3"'))
HOMEPOD=('0 0 120 120','<path d="M16 34q4-26 44-26t44 26q8 34-6 66q-8 14-38 14t-38-14q-14-32-6-66z" fill="url(#gDk)"/>'+''.join(f'<path d="M{16-2*abs(3-k)*0} {30+k*12}q44 16 88 0" stroke="rgba(255,255,255,.1)" stroke-width="2" fill="none"/>' for k in range(7))+'<ellipse cx="60" cy="19" rx="30" ry="9" fill="url(#gSc)"/>')
ATV=('0 0 170 100',R(4,40,100,38,10,'url(#gDk)')+C(14,66,1.800,'#fff')+R(126,2,32,94,9,'url(#gSi)')+C(142,24,11,'#1c1e25')+C(142,24,5,'#3a3e4a')+C(135,48,4.500,'#1c1e25')+C(149,48,4.500,'#1c1e25')+C(135,62,4.500,'#1c1e25')+R(145,57,9,20,4.500,'#1c1e25'))
VISION=('0 0 200 110','<path d="M8 46Q-6 60 8 74" stroke="#b9bcc8" stroke-width="13" fill="none"/><path d="M192 46q14 14 0 28" stroke="#b9bcc8" stroke-width="13" fill="none"/><path d="M30 14h140q22 0 22 30v18q0 32-34 32-24 0-34-12-10-12-24-12t-24 12q-10 12-34 12-34 0-34-32V44q0-30 22-30z" fill="url(#gSi)"/><path d="M34 22h132q18 0 18 24v14q0 26-26 26-20 0-29-11-12-13-29-13t-29 13q-9 11-29 11-26 0-26-26V46q0-24 18-24z" fill="#15171c"/><path d="M40 28h120q14 0 16 16" stroke="#a49dff" stroke-width="3" fill="none" opacity=".7"/>')
MON=('0 0 160 130',R(4,4,152,96,8,'url(#gDk)')+R(12,12,136,80,3,'url(#gSc)')+R(68,100,24,16,0,'#8d8b84')+R(46,114,68,8,4,'#b4b7c2'))
KEYB=('0 0 200 60',R(2,2,196,56,8,'url(#gSi)')+''.join(R(10+k%12*15.200,9+k//12*15,12.500,11.500,2.500,'#fff') for k in range(36)))
def DV(i,l,t,w,d,cl='',st=''):
    a=[float(x) for x in d[0].split()]; return SV(i,l,t,w,round(w*a[3]/a[2]),d[0],d[1],cl,st)
SH='filter:drop-shadow(0 34px 34px rgba(10,10,30,.32));'
BADGE=lambda n:f'<div class="t" style="top:205px;font-size:54px;font-weight:700"><span id="bdg" style="background:rgba(140,140,160,.25);border-radius:40px;padding:0 40px 10px">حكاية أبل <b style="color:#ff8a7a">{n}</b> من 6</span></div>'
YR=lambda i,top,y,c='var(--acc)',fg='#fff':T(i,top,150,y,f'background:{c};color:{fg};border-radius:44px;padding:0 60px 10px;direction:ltr;line-height:1.25')
LT=lambda s:f'<span style="direction:ltr;unicode-bidi:isolate;display:inline-block">{s}</span>'
def SPLIT(a='زمان',b='اليوم'): # two halves; children placed by caller
    return f'<div class="abs" style="right:0;top:0;width:540px;height:1920px;background:#e6dcc3"></div><div class="abs" style="left:0;top:0;width:540px;height:1920px;background:#4b3dff"></div>'+f'<div class="t" style="left:540px;width:540px;top:470px;font-size:92px;color:#6d6246">{a}</div><div class="t" style="left:0;width:540px;top:470px;font-size:92px;color:#fff">{b}</div>'
HF=lambda i,side,top,size,text,st='':f'<div class="t" style="left:{540 if side=="r" else 0}px;width:540px;top:{top}px;font-size:{size}px;white-space:nowrap;color:{"#15171c" if side=="r" else "#fff"}"><span id="{i}" style="{st}">{text}</span></div>'
HEAD2=lambda i,top,size,text:f'<div class="t" style="top:{top}px;font-size:{size}px;white-space:nowrap"><span id="{i}" style="background:#15171c;color:#fff;border-radius:40px;padding:0 50px 18px">{text}</span></div>'
def TEASE(n,part,l1,l2,dev): return SC(n,'dark',PILL('q1',330,110,part,'#ffb020','var(--ink)')+B('q0','left:290px;top:560px;width:500px;height:500px;border-radius:250px;background:radial-gradient(circle,#4b3dff 0,#4b3dff55 45%,#4b3dff00 70%)')+dev+T('q2',1130,112,l1)+T('q3',1290,112,l2,'color:#a49dff'))
TJ=lambda n,w2,w3:f'''
up({n});pop("#q1",at("بالجزء"),{{scale:2}});tl.from("#q0",{{scale:0,duration:.5}},at("بالجزء"));tl.from("#qd",{{y:500,rotation:-25,opacity:0,duration:.45,ease:"back.out(1.5)"}},at("بالجزء")+.1);tl.fromTo("#qd",{{rotation:-4}},{{rotation:4,duration:.22,yoyo:true,repeat:9,ease:"sine.inOut",immediateRender:false}},at("بالجزء")+.6);rise("#q2",at("{w2}"));rise("#q3",at("{w3}"));
'''
EX='''const fly=(s,t,x,y,r=0,d=.4)=>tl.from(s,{x,y,rotation:r,duration:d,ease:"back.out(1.3)"},t);const out=(s,t,x,y,r=40)=>tl.to(s,{x,y,rotation:r,duration:.5,ease:"power3.in"},t);const flt=(s,t,n=6)=>tl.fromTo(s,{y:0},{y:-18,duration:.5,yoyo:true,repeat:n,ease:"sine.inOut",immediateRender:false},t);const stamp=(s,t)=>tl.from(s,{scale:3.2,opacity:0,duration:.22,ease:"power4.in"},t);const zoom=i=>tl.fromTo("#s"+i,{scale:1.6,opacity:0},{scale:1,opacity:1,duration:.3,ease:"power3.out"},starts[i-1]);
'''
FJ='rise("#bdg",.05);'
STAMP=lambda i,top,l,text,size=190:f'<div class="abs" id="{i}" style="left:{l}px;top:{top}px;font-size:{size}px;line-height:1.3;color:#d8392b;border:16px solid #d8392b;border-radius:44px;padding:0 50px 24px;rotate:-10deg;background:#fff;direction:rtl;white-space:nowrap">{text}</div>'
