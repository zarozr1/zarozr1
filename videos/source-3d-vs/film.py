from mascot import *
import mascot,os
from phones import *
SETS=[int(x) for x in os.environ['SETS'].split(',')];POSE={}
SB='#1428A0';BU='#6B353B';VI='#77749A'
wh=mat('#F7F8FB',.4,coat=.2);blk=mat('#101017',.25,coat=.6);ye=mat('#FFC421',.4,coat=.3);cream=mat('#F6F1E9',.4,coat=.3);chm=mat('#CDD2DB',.22,1)
sb=mat(SB,.35,coat=.4);ink=mat('#1D1D1F',.3,coat=.5);gr=mat('#2FC25B',.4,emit=.55);red=mat('#FF4B3E',.4,emit=.35);dk=mat('#0E1016',.35,coat=.5);cu_=mat('#5b1f28',.3,.4)
for k in('wh','blk','ye','cream','chm'):setattr(mascot,k,globals()[k])
SETX=[13*i for i in range(9)]
R=lambda n:wt('round',n)
# ---- timing
CUTS=[R(0)-.14,R(1)-.14,R(2)-.14,R(3)-.14,wt('but',1)-.12,R(4)-.14,wt('galaxy',4)-.24,wt('two',1)-.16]
DUR=54.3
def lerp3(a,b,k):return tuple(lp(a[i],b[i],k) for i in range(3))
def wall(i):
    x=SETX[i];box(13,14,.3,mat('#EEF0F6',.85),None,(x,1.6,5),r=0)
    sd={4:(0,0),6:(0,0),5:(1,1),7:(1,1)}.get(i,(0,1))
    for c,q in zip(sd,(-3.25,3.25)):
        box(6.5,.5,5.4,mat((SB,'#D4D6DD')[1-c],.35,coat=.5),None,(x+q,-1.2,-.25),r=0);box(6.5,.22,.2,mat(('#1D1D1F','#5B78FF')[c],.45),None,(x+q,-3.85,-.12),r=.06)
def split(X,logos=True,z=5.12,lit=False):
    box(2.26,5.75,.16,mat('#C9CBD3',.5),None,(X-1.16,1.36,2.78),r=.04,round2=.16);box(2.26,5.75,.16,sb,None,(X+1.16,1.36,2.78),r=.04,round2=.16)
    a=mat('#1D1D1F',.3,coat=.5) if not lit else mat('#1D1D1F',.3,name='apl')
    s=mat('#FFFFFF',.35,emit=.25) if not lit else mat('#FFFFFF',.35,name='sml')
    if lit:M['sml']=emat(s)
    A_=anim(empty(None,(X-1.16,1.2,z)));svg(APPLE,.62,a,A_,(0,0,0),depth=.1,bev=.01)
    S_=anim(empty(None,(X+1.16,1.2,z)));svg(SAMS,1.72,s,S_,(0,0,0),depth=.08,bev=.006)
    return A_,S_
def solo(X,side):
    """one-brand backdrop"""
    m=mat('#C9CBD3',.5) if side==0 else sb;box(4.5,5.75,.16,m,None,(X,1.36,2.78),r=.04,round2=.2)
    o=anim(empty(None,(X,1.2,5.33 if side==0 else 5.2)))
    if side==0:svg(APPLE,.62,mat('#1D1D1F',.3,coat=.5),o,(0,0,0),depth=.1,bev=.01)
    else:svg(SAMS,2.3,mat('#FFFFFF',.35,emit=.25),o,(0,0,0),depth=.08,bev=.006)
    return o
def simg(name,key,e=1.0):m=img(f'tex/{name}.png',e,key);M[key]=emat(m);return m
def front(g):q=empty(g);q.rotation_euler=(0,0,math.pi);return q
def badge(s,w,h,z,m=ye,tm=blk,p=None):
    o=anim(empty(p));box(w,h,.14,m,o,r=.05,round2=min(w,h)*.3);text(s,z,tm,o,(0,-.08,0),depth=.03,bev=.003);return o
def plus1():
    o=anim(empty(None));cyl(.42,.14,ye,o,(0,0,0),bev=.04);text('+1',.46,blk,o,(-.02,-.08,0),depth=.03,bev=.003);return o
def pose_plus(o,t,t0,x,z,y=-1.0):
    u=P(t,t0,t0+.3);k=back(u,2.2) if u>0 else 0;o.location=(x,y,z+.25*out(u)+.04*math.sin(t*6));o.scale=(max(0,k),)*3;o.rotation_euler=(0,0,(1-io(P(t,t0,t0+.5)))*6.28+.15*math.sin(t*3))
PT=[wt('point',i) for i in range(3)]
def pop(o,t,t0,d=.28,s=1.7):
    u=P(t,t0,t0+d);o.scale=(max(0,back(u,s)) if u>0 else 0,)*3
def hopto(t,ts,a,b,d=.45,h=.9):
    u=P(t,ts,ts+d);return lp(a,b,ss(u)),h*math.sin(math.pi*u)
def set0():
    X=SETX[0];A_,S_=split(X,lit=True)
    for s,m in((-1,mat('#F4F5F8',.35,coat=.4)),(1,mat('#3D57D8',.35,coat=.4))):cyl(.98,.3,m,None,(X+s*1.14,-.1,.15),'z',.05,64)
    ip=anim(empty(None));iphone18(ip,scr=simg('ipw','i0')).scale=(1.12,)*3
    ga=anim(empty(None));s26(ga,scr=simg('gaw','g0')).scale=(1.12,)*3
    vs=anim(empty(None));cyl(.5,.16,ye,vs,(0,0,0),bev=.05,n=64);text('VS',.52,blk,vs,(0,-.09,0),depth=.04,bev=.004)
    fr_=badge('5 ROUNDS',2.5,.72,.46);m=Mascot(X)
    tO,tG,t5,tL=wt('or'),wt('galaxy'),wt('five'),wt("let's")
    def pose(t):
        M['i0'].default_value=.95;M['g0'].default_value=.95
        A_.scale=(1+.12*kick(t,.02,4,6)+.05*kick(t,tL,5,7),)*3;S_.scale=(1+.12*kick(t,tG+.1,4,6)+.05*kick(t,tL,5,7),)*3
        M['sml'].default_value=.0 if t<tG else .3+1.4*math.exp(-5*(t-tG))
        sp=lambda t0:2*math.pi*(1-out(P(t,t0,t0+1.5)))
        hop=.35*abs(math.sin((t-tL)*8))*(t>tL)*(1-P(t,tL+.7,tL+.8))
        ip.location=(X-1.14,-.1,lp(1.4,2.17,back(P(t,-.25,.25),1.5))+hop);ip.rotation_euler=(0,0,.24+.1*math.sin(t*1.5)+sp(-.35)*1.0+math.pi*2*io(P(t,t5,t5+.8)))
        k=P(t,tG-.12,tG+.22);ga.location=(X+1.14,-.1,lp(9,2.17,k*k)+.25*abs(kick(t,tG+.22,2.5,7))+hop);ga.rotation_euler=(0,0,-.24-.1*math.sin(t*1.5)-sp(tG)-math.pi*2*io(P(t,t5,t5+.8)))
        vs.location=(X,-1.15,3.35);pop(vs,t,tO-.02,.25,3);vs.rotation_euler=(0,.12*math.sin(t*4)+(1-P(t,tO,tO+.3))*3,0);vs.scale=tuple(q*(1+.25*kick(t,tL,4,6)) for q in vs.scale)
        fr_.location=(X,-1.5,2.28);pop(fr_,t,t5-.03,.25,2.2);fr_.rotation_euler=(0,.05*math.sin(t*5),0)
        m.pose(x=X,y=-2.0,z=.5*math.sin(math.pi*P(t,tO-.2,tO+.15))+.45*abs(math.sin((t-tL)*7))*(t>tL),sc=.62,look=(lp(-.9,.9,ss(P(t,tO,tG)))*(1-P(t,t5-.2,t5)),.8*(1-P(t,t5-.2,t5))),arm=(.9+.3*math.sin(t*7) if t<tO else .3+.9*P(t,t5-.1,t5+.1)+.3*math.sin(t*12)*(t>tL),.2+.9*P(t,tG-.1,tG+.1)+.3*math.sin(t*12)*(t>tL)),blink=1 if .9<t<.97 or 3.2<t<3.27 else 0,sq=.15*kick(t,tG+.22,3,8))
    return pose
def set1():
    X=SETX[1];split(X,z=5.34);H=(2.78,2.78*11566/12794);bars=[];pn=[]
    for i,s in enumerate((-1,1)):
        x=X+s*1.14;box(1.5,.5,1.2,wh if s<0 else mat('#3D57D8',.35,coat=.4),None,(x,.1,.2),r=.06)
        b=anim(empty(None,(x,.1,.42)));box(1.12,1,.7,cu_ if s<0 else mat('#8E8AD0',.35,coat=.3),b,(0,0,.5),r=.02);bars.append(b)
        p=anim(empty(None));q=empty(p);q.scale=(.5,)*3;(iphone18 if s<0 else s26)(q);pn.append(p)
        fl=[]
    fl=[]
    for i in(0,1):
        f=anim(empty(None));cyl(.02,.75,mat('#FF5A00',.5,emit=1.1),f,(0,0,-.37),'z',0,24,.2);cyl(.02,.45,mat('#FFC421',.5,emit=1.3),f,(0,-.06,-.22),'z',0,24,.12);fl.append(f)
    sc_=[anim(text(a,.42,wh,None,depth=.03,bev=.003)) for a in('12,794','11,566')]
    ttl=badge('GEEKBENCH 6',2.7,.52,.32,wh,ink);tag=badge('+10%',1.22,.56,.42);pl=plus1();m=Mascot(X)
    tS,tG,tH,tT=wt('speed'),wt('geekbench'),wt('higher'),wt('ten')
    go=tG+.55;end=tT+.05
    def pose(t):
        u=P(t,go,end)
        for i in(0,1):
            h=max(.012,H[i]*ss(min(1,u*1.0)));x=X+(-1.14,1.14)[i];bars[i].scale=(1,1,h);j=.02*math.sin(t*70+i)*(0<u<1)
            gp=.55*min(1,u*6)*(1-ss(P(t,end-.15,end+.1)));pn[i].location=(x+j,.05,.42+h+.84+gp);pn[i].rotation_euler=(0,.03*math.sin(t*3+i),.35*math.sin(t*1.3+i*3)*(1-u)+(2*math.pi*io(P(t,PT[0],PT[0]+.6)) if i==0 else 0))
            z=1.0+.25*math.sin(t*60+i);fl[i].location=(x+j,.05,.42+h+gp+.06);fl[i].scale=(1.5,1.5,z*gp/.55) if 0<u<1 else (0,0,0)
            sc_[i].location=(x,-.28,.42+h-.35);pop(sc_[i],t,end-.05,.22);sc_[i].rotation_euler=(math.pi/2,0,0)
        ttl.location=(X,-1.5,.3);pop(ttl,t,tG-.05)
        tag.location=(X,-.75,4.3);pop(tag,t,tT,.25,2.6);tag.rotation_euler=(0,-.12+.05*math.sin(t*5),0)
        pose_plus(pl,t,PT[0]+.05,X-1.6,3.62,-.9)
        mx,mz=hopto(t,PT[0]-.1,0,-.35)
        m.pose(x=X+mx,y=-1.75,z=mz*.5+.55,sc=.55,look=(.8*math.sin(t*5)*(u<1),.95),arm=(1.0+.3*math.sin(t*9),.5+.4*math.sin(t*8)) if t<PT[0] else (1.35,.2),blink=1 if tS<t<tS+.07 else 0,smile=1)
    return pose
def screenphones(X,sc_=1.18,z=2.35):
    r=[]
    for s in(-1,1):
        p=anim(empty(None,(X+s*1.14,-.1,z)));q=empty(p);q.scale=(sc_,)*3;g=(iphone18 if s<0 else s26)(q);f=front(g);q2=empty(q);q2.rotation_euler=(0,0,0)
        g.rotation_euler=(0,0,math.pi);r.append((p,q))
    return r
def set2():
    X=SETX[2];split(X,z=5.2);ph=screenphones(X);cells=[];nm=[];lab=[]
    sb2=[];LIFE=(19.333,16.367)
    for i,(p,q) in enumerate(ph):
        box(1.0,.1,.02,mat('#3B3F4C',.4,emit=.2),q,(0,-.11,1.13),r=.005,round2=.04).scale=(.35,1,1)
        fr=mat('#E9ECF2',.4,emit=.35);
        for a,b,w,h in((0,1.05,1.12,.05),(0,-1.1,1.12,.05),(-.55,-.02,.05,2.2),(.55,-.02,.05,2.2)):box(w,h,.03,fr,q,(a,-.11,b),r=.01)
        cs=[]
        for k in range(8):o=anim(empty(q,(0,-.115,-.95+k*.265)));box(.94,.21,.05,gr if k>1 else red if k==0 else mat('#FFB020',.4,emit=.4),o,r=.02,round2=.04);cs.append(o)
        cells.append(cs)
    off=anim(empty(ph[1][1],(0,-.12,0)));svg('M50 10v34M0 0',.01,wh,off) if 0 else None
    zz=text('0%',.6,mat('#FF4B3E',.4,emit=.9),off,(0,-.02,0),depth=.02,bev=0)
    a1=badge('19h 20m',1.75,.6,.38);a2=badge('16h 22m',1.75,.6,.38,wh,blk);
    ck=anim(empty(None,(X,-1.4,5.0)));pl=plus1();m=Mascot(X)
    # stopwatch between phones
    w=anim(empty(None));cyl(.42,.16,chm,w,bev=.04,n=48);cyl(.36,.02,wh,w,(0,-.085,0),bev=0,n=48);hd=anim(empty(w,(0,-.11,0)));box(.05,.3,.02,red,hd,(0,0,.13),r=.005);cyl(.07,.14,chm,w,(0,0,.48),'z')
    tB,tL,tN_,t16=wt('battery'),wt('lasted'),wt('nineteen'),wt('sixteen')
    def pose(t):
        h=LIFE[1]*P(t,tB,t16+.02)+1.7*P(t,t16+.02,t16+1.4)
        for i in(0,1):
            lv=max(0,1-h/LIFE[i])*8
            for k,o in enumerate(cells[i]):
                f=cl(lv-k);o.scale=(max(0,f) if f<.999 else 1,1,1) if f>.02 else (0,0,0)
            ph[i][0].rotation_euler=(0,0,(-.12,.12)[i]+.05*math.sin(t*1.5+i))
        dead=t>=t16+.02;off.scale=(1+.1*math.sin(t*12),)*3 if dead else (0,0,0)
        ph[1][0].rotation_euler=(0,.06*kick(t,t16,4,5),.12);ph[1][0].location.z=2.35
        ph[0][0].location.z=2.35+.25*abs(math.sin((t-wt('iphone',4))*8))*(t>wt('iphone',4))
        a1.location=(X-1.15,-.9,.74);pop(a1,t,tN_-.05,.25,2.4);a2.location=(X+1.15,-.9,.74);pop(a2,t,t16-.05,.25,2.4)
        w.location=(X,-.95,4.4);w.rotation_euler=(0,.1*math.sin(t*20)*(tB<t<t16),0);pop(w,t,R(1)+.1);w.scale=tuple(.72*q for q in w.scale);hd.rotation_euler=(0,h*2.2,0)
        pose_plus(pl,t,wt('iphone',4)+.05,X-1.6,3.62,-.9)
        m.pose(x=X+.07,y=-1.85,z=-.0+.12*abs(math.sin(t*8)),sc=.55,look=(lp(-.8,.8,ss(P(t,wt('galaxy',1)-.2,wt('galaxy',1)))) if t<wt('iphone',4) else -.8,.8),arm=(.3+.4*math.sin(t*9),.3-.4*math.sin(t*9)),blink=1 if tL<t<tL+.07 else 0,smile=1 if t<t16 or t>wt('iphone',4) else -.6)
    return pose
def set3():
    X=SETX[3];split(X,z=5.2);ph=screenphones(X);fil=[];cabs=[]
    for i,(p,q) in enumerate(ph):
        c=anim(empty(q,(0,-.105,-1.5)));box(1.36,1,.03,gr,c,(0,0,.5),r=.006);fil.append(c)
        bx=empty(None,(X+(-1.14,1.14)[i],-.1,.0));box(.36,.3,.2,wh,bx,(0,0,.42),r=.04);cyl(.05,.5,wh,bx,(0,0,.2),'z')
    P0=[anim(text(s,.5,wh,ph[i][1],(0,-.15,-.1),depth=.03,bev=.002)) for i,s in enumerate(('80%+','80%+'))]
    fu=anim(text('FULL',.52,wh,ph[1][1],(0,-.15,-.1),depth=.03,bev=.002));wa=anim(text('...',.6,wh,ph[0][1],(0,-.15,-.05),depth=.03,bev=.002))
    bolt=[]
    BD='M13 0L2 14h8l-2 12L20 10h-8z'
    for i in(0,1):
        o=anim(empty(ph[i][1],(0,-.16,.75)));svg(BD,.5,mat('#FFC421',.4,emit=.8),o,depth=.05,bev=.004);bolt.append(o)
    mn=badge('30 MIN',1.7,.6,.42,wh,ink);tw=badge('12 MIN SOONER',2.9,.62,.38);pl=plus1();m=Mascot(X)
    tc,t3,te,tg,tf,t12=wt('charging'),wt('thirty'),wt('even'),wt('galaxy',2),wt('full'),wt('twelve')
    def pose(t):
        a=.82*out(P(t,tc-.1,te))
        lv=(a+.09*P(t,te+.3,PT[1]+1),a+.18*ss(P(t,tg,tf+.05)))
        for i in(0,1):
            fil[i].scale=(1,1,3.02*max(.01,lv[i]));ph[i][0].rotation_euler=(0,0,(-.1,.1)[i]+.05*math.sin(t*1.5+i));ph[i][0].location.z=2.35+(.3*abs(math.sin((t-PT[1])*8))*(t>PT[1]) if i else 0)
            b=1+.12*math.sin(t*14+i);bolt[i].scale=(b,)*3 if t>tc-.1 else (0,0,0)
        done=t>=tf
        pop(P0[0],t,te-.1);pop(P0[1],t,te-.1)
        if done:P0[1].scale=(0,0,0)
        pop(fu,t,tf,.25,2.6)
        wa.scale=(0,0,0)
        mn.location=(X,-1.2,1.45);pop(mn,t,t3-.05);
        if t>tf:mn.scale=(1-P(t,tf,tf+.12),)*3
        tw.location=(X-.35,-1.2,1.45);pop(tw,t,t12-.03,.25,2.2);tw.rotation_euler=(0,.04*math.sin(t*5),0)
        pose_plus(pl,t,PT[1]+.05,X+1.6,4.1,-.9)
        m.pose(x=X+lp(0,.0,0),y=-1.75,z=.1+.35*abs(math.sin((t-tf)*8))*(tf<t<tf+.8),sc=.55,look=(lp(-.8,.8,ss(P(t,tg-.2,tg))) if t>te else .7*math.sin(t*4),.8),arm=(.3+.2*math.sin(t*8),.4+.2*math.sin(t*7)+.8*P(t,tf-.1,tf)),blink=1 if te<t<te+.07 else 0)
    return pose
def lathe(prof,m,p,loc=(0,0,0),n=96):
    vs=[];fs=[];k=len(prof)
    for i in range(n):
        a=2*math.pi*i/n
        for r,y in prof:vs.append((r*math.cos(a),y,r*math.sin(a)))
    for i in range(n):
        for j in range(k):a,b=i*k+j,i*k+(j+1)%k;c,d=((i+1)%n)*k+(j+1)%k,((i+1)%n)*k+j;fs.append((a,b,c,d))
    me=bpy.data.meshes.new('l');me.from_pydata(vs,[],fs);me.update();o=add(me,m,p,loc)
    import bmesh
    bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
    b=o.modifiers.new('b','BEVEL');b.width=.03;b.segments=3;b.limit_method='ANGLE';return o
def card(X,name,w,h,key):
    o=anim(empty(None));box(w+.16,h+.16,.12,mat('#101014',.3,coat=.5),o,(0,.07,0),r=.03,round2=.14);plane(w,h,simg(name,key,.95),o,(0,-.0,0),rc=.09);return o
def set4():
    X=SETX[4];solo(X,0);ln=anim(empty(None,(X,.1,2.98)))
    lathe([(2.0,.3),(2.0,-.2),(1.86,-.3),(1.62,-.3),(1.62,.3)],mat(BU,.22,.8),ln);lathe([(1.63,.3),(1.63,-.24),(1.3,-.12),(1.3,.3)],mat('#08080B',.25,coat=1),ln)
    cyl(1.6,.1,mat('#0B0D1C',.08,coat=1),ln,(0,.42,0),bev=0,n=64);ball(.95,mat('#2A2F7E',.05,emit=.25,coat=1),ln,(0,.42,0),(1,.12,1));ball(.55,mat('#5B63E0',.05,emit=.7,coat=1),ln,(0,.36,0),(1,.12,1));ball(.13,mat('#FFFFFF',.2,emit=2),ln,(-.24,.3,.26),(1,.3,1))
    bl=[]
    for k in range(8):
        a=anim(empty(ln,(0,.14+.008*k,0)));b=anim(empty(a));box(.8,1.35,.02,mat('#A3A7B5' if k%2 else '#7C808E',.3,.55),b,(.4,0,0),r=.004,rot=(0,0,.03));bl.append((a,b,k*math.pi/4))
    f1=badge('f/1.48',1.7,.66,.48);f4=badge('f/4.0',1.7,.66,.48);rec=anim(empty(None));box(2.0,.7,.14,ink,rec,r=.05,round2=.2);cyl(.13,.05,mat('#FF3B30',.4,emit=1.2),rec,(-.62,-.08,0));text('VIDEO',.36,wh,rec,(.22,-.08,0),depth=.03,bev=.003)
    ph=card(X,'c_ip',3.85,2.54,'cip');m=Mascot(X)
    to,tc,tr,tv=wt('opens'),wt('closes'),wt('real'),wt('video')
    tl=wt("lens")
    def pose(t):
        u=ss(P(t,tl-.12,tl+.28));ph.location=(X,lp(-.9,-1.4,u),lp(3.1,9.2,u*u));ph.rotation_euler=(-.35*u,.02*math.sin(t*2),0);ph.scale=(lp(.9,1,back(P(t,R(3)-.2,R(3)+.2))),)*3
        d=.42;d=lp(d,.98,ss(P(t,to-.05,to+.28)));d=lp(d,.34,ss(P(t,tc,tc+.3)));d=lp(d,.98,ss(P(t,tr,tr+.28)));d=lp(d,.55,ss(P(t,tv,tv+.3)))
        for a,b,an in bl:a.rotation_euler=(0,an+(1-d)*.9,0);b.location=(d,0,0)
        ln.rotation_euler=(.03*math.sin(t*1.7),0,.12*math.sin(t*1.2));ln.scale=(.9+.02*math.sin(t*2),)*3
        f1.location=(X+1.0,-1.2,1.0);f4.location=f1.location
        op=(to<t<tc) or t>tr;pop(f1,t,to if t<tc else tr,.2,2.2);pop(f4,t,tc,.2,2.2)
        if not op:f1.scale=(0,0,0)
        if t>tr:f4.scale=(0,0,0)
        rec.location=(X+1.0,-1.2,4.75);pop(rec,t,tv-.25);rec.rotation_euler=(0,.04*math.sin(t*5),0)
        m.pose(x=X-1.15,y=-1.6,z=.0+.4*math.sin(math.pi*P(t,to,to+.4)),sc=.68,look=(.7,.8),arm=(.3,.8+.4*math.sin(t*6)),blink=1 if tc+.1<t<tc+.2 else 0,smile=1)
    return pose
def set5():
    X=SETX[5];solo(X,1);p=anim(empty(None));q=empty(p);q.scale=(1.32,)*3;g=s26(q,scr=simg('cam','cam5'));g.rotation_euler=(0,0,math.pi)
    mo=anim(empty(q,(0,-.1,.45)));plane(1,1,simg('moon','moon'),mo,rc=.499)
    Z=[1,3,5,10,30,100];zl=[anim(text(f'{z}x',.34,mat('#FFC421',.4,emit=.7),q,(0,-.12,-.98),depth=.015,bev=0)) for z in Z]
    mp=badge('200 MP',2.6,.95,.72);tie=badge("IT'S A TIE!",3.6,1.0,.66);ph=card(X,'c_ga',3.85,2.54,'cga');m=Mascot(X)
    t2,tz,th,tt=wt('200'),wt('zooms'),wt('hundred'),wt("that's");tm=wt('and',wt_and)
    def pose(t):
        u=ss(P(t,tm-.1,tm+.25));ph.location=(X,-1.1,lp(3.25,9.4,u*u));ph.rotation_euler=(-.35*u,.02*math.sin(t*2),0);ph.scale=(1,)*3
        mp.location=(X,-1.45,1.45);pop(mp,t,t2,.25,2.6)
        if t>tm-.05:mp.scale=(1-P(t,tm-.05,tm+.1),)*3
        p.location=(X+.5,-.1,2.55);p.rotation_euler=(0,.02*math.sin(t*2),.06*math.sin(t*1.3))
        k=ss(P(t,tz-.05,th+.12));z=100**k;mo.scale=(lp(.035,1.28,k**2.2),)*3
        c=min(range(6),key=lambda i:abs(math.log(Z[i])-math.log(z)))
        for i,o in enumerate(zl):o.scale=(1+(.45*math.exp(-6*max(0,t-th-.1)) if i==5 else 0),)*3 if i==c else (0,0,0)
        tie.location=(X,-1.9,lp(8,2.6,spr(t-tt+.1,1.8,6)) if t>tt-.1 else 30);tie.rotation_euler=(0,.12*kick(t,tt+.1,2,3),0)
        m.pose(x=X-1.22,y=-1.6,z=.35*abs(math.sin((t-tt)*8))*(t>tt),sc=.66,look=(.9,.8),arm=(.3+.9*(t>tt),.9+.3*math.sin(t*7)),blink=1 if tz<t<tz+.07 else 0)
    return pose
def set6():
    X=SETX[6];solo(X,0);ph=card(X,'c_siri',3.5,3.69,'csi');tag=badge('NEW SIRI',2.7,.78,.54);be=badge('BETA',1.6,.66,.48,mat('#FF9500',.4,coat=.3),blk);m=Mascot(X)
    tn,tb=wt('siri'),wt('beta')
    orb=[]
    for k,c in enumerate(('#FF4FA3','#5AA8FF','#A86BFF','#FFB84F')):o=anim(ball(.2,mat(c,.3,emit=1.5),None));orb.append(o)
    def pose(t):
        ph.location=(X,-.1,2.85);ph.scale=(1+.03*kick(t,tn,4,6),)*3;ph.rotation_euler=(0,0,.05*math.sin(t*1.4))
        for k,o in enumerate(orb):
            a=t*3.2+k*1.57;r=lp(.0,2.35,back(P(t,wt('brand')-.1,wt('brand')+.4),1));o.location=(X+r*math.cos(a),-.6+.35*math.sin(a),2.95+.95*r*math.sin(a));o.scale=(.75+.25*math.sin(t*9+k),)*3 if r>.05 else (0,0,0)
        tag.location=(X+.55,-1.3,1.05);pop(tag,t,wt('new')-.03,.25,2.4);tag.rotation_euler=(0,-.05,0)
        be.location=(X+1.25,-1.45,4.55);pop(be,t,tb-.02,.22,3);be.rotation_euler=(0,.18+.04*math.sin(t*6),0)
        m.pose(x=X-1.2,y=-1.7,z=.4*math.sin(math.pi*P(t,tn-.1,tn+.3)),sc=.68,look=(.7,.8) if t<tb else (.8,1),arm=(.3,1.0+.35*math.sin(t*9)),blink=1 if tn+.5<t<tn+.57 else 0,smile=1 if t<tb else -.3)
    return pose
def set7():
    X=SETX[7];solo(X,1);p=anim(empty(None));q=empty(p);q.scale=(1.3,)*3;g=s26(q,scr=simg('chat','chat'));g.rotation_euler=(0,0,math.pi)
    lk=anim(empty(q,(0,-.12,.05)));wl=mat('#FFFFFF',.4,emit=.8);box(.62,.48,.05,wl,lk,(0,0,-.12),r=.015,round2=.08);lathe([(.24,.02),(.24,-.02),(.17,-.02),(.17,.02)],wl,lk,(0,0,.14))
    t7o=badge('7 YEARS',2.9,.98,.74);cal=[]
    for k in range(7):
        o=anim(empty(None));box(.5,.52,.1,wh,o,r=.02,round2=.07);box(.5,.14,.11,red,o,(0,-.005,.19),r=.02,round2=.04);text(str(k+1),.3,ink,o,(0,-.06,-.07),depth=.01,bev=0);cal.append(o)
    pl=plus1();m=Mascot(X);th,tp,ts,ty=wt('hides'),wt('promises'),wt('seven'),wt('years')
    def pose(t):
        k=ss(P(t,th+.02,th+.3));M['chat'].default_value=lp(.95,.012,k);p.location=(X-.35,-.1,2.55);p.rotation_euler=(0,0,-.1+.05*math.sin(t*1.5))
        lk.scale=(back(P(t,th+.2,th+.45),2.4)*(1-P(t,ts-.12,ts)) if t>th+.2 else 0,)*3
        t7o.location=(X-.35,-1.2,2.95);pop(t7o,t,ts-.03,.25,2.4)
        for j,o in enumerate(cal):
            pop(o,t,ts+.05+j*.07);o.scale=tuple(.92*q for q in o.scale);o.location=(X-1.62+j*.54,-1.75,.42+.12*abs(math.sin(t*5-j*.6))*(t>ts+.6));o.rotation_euler=(0,0,.15*math.sin(t*3+j))
        pose_plus(pl,t,PT[2]+.05,X+1.6,4.3,-.9)
        # mascot peeks from the right, then is annoyed
        pk=ss(P(t,CUTS[6]+.1,CUTS[6]+.55));an=P(t,th+.2,th+.4)
        m.pose(x=X+lp(2.9,1.45,pk),y=-1.3,z=.75+.05*math.sin(t*6) if t<tp else .75+.3*abs(math.sin((t-PT[2])*8))*(t>PT[2]),sc=.66,ry=-.16*pk*(1-P(t,tp,tp+.3)),rz=-.35,look=(-.95,.2 if t<tp else -.4),arm=(.2+.9*an*(1-P(t,tp,tp+.2)),.2+.9*an*(1-P(t,tp,tp+.2))+(1.0+.3*math.sin(t*10))*(t>PT[2])),smile=1-1.8*an*(1-P(t,tp,tp+.2)),blink=1 if tp<t<tp+.07 else 0)
    box(1.1,.72,.9,mat('#3D57D8',.35,coat=.4),None,(X+1.45,-1.3,.32),r=.05)
    return pose
def set8():
    X=SETX[8];A_,S_=split(X,z=5.32)
    for s,m_ in((-1,mat('#F4F5F8',.35,coat=.4)),(1,mat('#3D57D8',.35,coat=.4))):cyl(.98,.3,m_,None,(X+s*1.14,-.1,.15),'z',.05,64)
    ip=anim(empty(None));iphone18(ip,scr=simg('ipw','i8')).scale=(1.0,)*3;ga=anim(empty(None));s26(ga,scr=simg('gaw','g8')).scale=(1.0,)*3
    n1=badge('2',.95,.95,.8);n2=badge('2',.95,.95,.8);tie=badge('TIE',1.3,.62,.46,wh,ink)
    cm=anim(empty(None));box(4.1,.95,.12,wh,cm,(0,.02,0),r=.03,round2=.25);plane(3.95,.869,simg('cmt','cmt',.9),cm,(0,-.045,0),rc=.2);m=Mascot(X)
    ta,tb,tt,td,ti,tg,tT,tc=wt('two',1),wt('two',2),wt('tie',1),wt('so'),wt('iphone',6),wt('galaxy',5),wt('tell'),wt('comments')
    def pose(t):
        A_.scale=(1+.14*kick(t,ti,4,6),)*3;S_.scale=(1+.14*kick(t,tg,4,6),)*3
        n1.location=(X-1.14,-1.0,4.02);n2.location=(X+1.14,-1.0,4.02);tie.location=(X,-1.25,4.02);pop(n1,t,ta,.22,2.8);pop(n2,t,tb,.22,2.8);pop(tie,t,tt,.22,2.8)
        for i,(o,s,tm_) in enumerate(((ip,-1,ti),(ga,1,tg))):
            o.location=(X+s*1.14,-.1,1.9+.3*math.sin(math.pi*P(t,tm_,tm_+.4)));o.rotation_euler=(0,0,-s*.2+.1*math.sin(t*1.6)+math.pi*(1+s*0)*io(P(t,td,td+.5))+2*math.pi*io(P(t,tm_-.05,tm_+.5)));o.scale=(1+.08*math.sin(math.pi*P(t,tm_,tm_+.4)),)*3
        q=back(P(t,tT,tT+.3),1.5) if t>tT else 0;cm.location=(X,-1.9,.95+.03*math.sin(t*3));cm.scale=(.87*max(0,q)*(1+.05*kick(t,tc,3,6)),)*3
        u=ss(P(t,tT-.2,tT+.1))
        m.pose(x=X,y=lp(-1.8,-1.25,u),z=.6*math.sin(math.pi*P(t,tT-.25,tT+.12))+lp(0,1.02,u),sc=.6,look=((-.9 if t<tb else .9 if t<tt else 0) if t<td else (-.9 if t<tg-.1 else .9) if t<tT else -.0,.7 if t<tT else -.8),arm=(.5+.5*(ta<t<tb)+.5*(ti<t<tg)+.2*math.sin(t*6),.5+.5*(tb<t<tt)+.5*(tg<t<tT)+(.6+.4*math.sin(t*12))*(t>tT)),smile=1.1,blink=1 if td<t<td+.07 or 53.2<t<53.27 else 0,sq=.12*kick(t,tT+.12,3,8))
    return pose
# index of the "and" before "zooms"
_a=[x['s'] for x in W if x['w'].strip('.,?!').lower()=='and'];wt_and=max(i for i,s in enumerate(_a) if s<wt('zooms'))
for k in range(9):
    if k in SETS or k-1 in SETS or k+1 in SETS:wall(k)
box(13,14,.3,mat('#EEF0F6',.85),None,(-13,1.6,5),r=0) if 0 in SETS else 0
for k in SETS:random.seed(20+k);POSE[k]=globals()[f'set{k}']()
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('cam',cam);col.objects.link(co);sc.camera=co
cam.sensor_fit='VERTICAL';cam.angle=math.radians(29);co.rotation_euler=(math.radians(90),0,0);anim(co);rig=anim(empty(None))
def area(loc,rot,size,pw,c):
    l=bpy.data.lights.new('l','AREA');l.size=size;l.energy=pw;l.color=hexc(c)[:3];o=bpy.data.objects.new('l',l);col.objects.link(o);o.parent=rig;o.location=loc
    o.rotation_euler=(Vector(rot)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
area((-5.5,-7,10.5),(0,0,2.4),1.6,1500,'#FFF1DC');area((6,-9,5),(0,0,2.5),6,420,'#DCE8FF')
wd=bpy.data.worlds.new('w');sc.world=wd;wd.use_nodes=True;wd.node_tree.nodes['Background'].inputs[0].default_value=hexc('#EAF1FF');wd.node_tree.nodes['Background'].inputs[1].default_value=.55
BEG=[-1]+[c+.17 for c in CUTS]
def camx(t):
    x=SETX[0]
    for i,tc in enumerate(CUTS):
        k=P(t,tc,tc+.34)
        if k>0:x=lp(SETX[i],SETX[i+1],io(k))
    return x
KK=[(wt('galaxy')+.22,.07),(wt('ten'),.04),(wt('sixteen'),.04),(wt('full'),.05),(wt('200'),.05),(wt("that's")+.12,.07),(wt('hides')+.25,.04),(wt('seven'),.05),(wt('two',1),.04),(wt('two',2),.04)]
def frame(t):
    x=camx(t);i=max(k for k in range(9) if t>=BEG[k]);push=.5*P(t,max(0,BEG[i]),(BEG+[DUR])[i+1]);sh=sum(a*kick(t,k,9,9) for k,a in KK)
    co.location=(x+sh,-15.2+push,3.28+sh*.6);rig.location=(x,0,0)
    for f in POSE.values():f(t)
def bake(f0,f1):
    for f in range(f0-1,f1+2):
        frame(f/FPS);bpy.context.view_layer.update()
        for o in A:o.keyframe_insert('location',frame=f);o.keyframe_insert('rotation_euler',frame=f);o.keyframe_insert('scale',frame=f)
        for s in M.values():s.keyframe_insert('default_value',frame=f)
def setup(w,h,spp):
    sc.render.engine='CYCLES';c=sc.cycles;c.device='CPU';c.samples=spp;c.use_adaptive_sampling=True;c.adaptive_threshold=.05
    c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_quality=os.environ.get('DQ','FAST');c.denoising_prefilter='FAST';c.max_bounces=4;c.diffuse_bounces=2;c.glossy_bounces=2;c.transmission_bounces=0;c.caustics_reflective=False;c.caustics_refractive=False
    c.use_fast_gi=False;c.sample_clamp_indirect=4
    sc.render.resolution_x=w;sc.render.resolution_y=h;sc.render.resolution_percentage=100;sc.render.use_persistent_data=True;sc.render.fps=FPS
    sc.render.use_motion_blur=os.environ.get('MB','1')=='1';sc.render.motion_blur_shutter=.5
    sc.view_settings.view_transform='Khronos PBR Neutral';sc.view_settings.exposure=float(os.environ.get('EX','-.15'))
    sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=95
if __name__=='__main__':
    import time
    a=sys.argv;setup(int(a[1]),int(a[1])*16//9,int(a[2]));fs=[int(x) for x in a[3].split(',')]
    if len(a)>4:fs=[f for f in range(fs[0],fs[1]) if f%int(a[5])==int(a[4])]
    bake(min(fs),max(fs))
    for f in fs:
        if os.path.exists(HERE+f'/'+os.environ.get('OUT','ff')+f'/{f:04d}.jpg'):continue
        T=time.time();sc.frame_set(f);sc.render.filepath=HERE+f'/'+os.environ.get('OUT','ff')+f'/{f:04d}.jpg';bpy.ops.render.render(write_still=True);print('F',f,round(time.time()-T,2),flush=True)
