from lib import *
import os
SETS=[int(x) for x in os.environ['SETS'].split(',')];cab=None;POSE={}
tN=wt('nokia')+.06;tD=wt('disappear')
NB='#124191';NL='#1B5FD0';WH='#F4F7FC';CH='#C9D4E6'
bl=mat(NB,.32,coat=.4);bl2=mat(NL,.35,coat=.3);wh=mat(WH,.4,coat=.2);chm=mat(CH,.22,1);dk=mat('#0A1730',.4);blk=mat('#101017',.25,coat=.6)
ye=mat('#FFC421',.4,coat=.3);cream=mat('#F6F1E9',.4,coat=.3)
SETX=[0,13,26,39,52,65,78,91]
A=[]  # animated objects: (obj)
M={}  # animated emission sockets
def anim(o):A.append(o);return o
class Mascot:
    def __init__(s,x):
        s.r=anim(empty(None,(x,-1.6,0)));s.b=anim(empty(s.r,(0,0,1.02)))
        box(1.12,1.5,.36,cream,s.b,r=.06,round2=.24)
        plane(.92,1.3,blk,s.b,(0,-.185,0),rc=.17)
        s.eye=anim(empty(s.b,(0,-.2,.2)))
        s.pu=[]
        for i in(-1,1):
            ball(.19,mat('#FFFFFF',.25,emit=.25),s.eye,(i*.205,0,0),(.92,.3,1.18))
            q=anim(empty(s.eye,(i*.205,-.055,0)));s.pu.append(q)
            ball(.105,blk,q,(0,0,0),(1,.35,1));ball(.036,mat('#FFFFFF',.2,emit=1),q,(.035,-.035,.045),(1,.5,1))
        cu=bpy.data.curves.new('m','CURVE');cu.dimensions='3D';cu.bevel_depth=.028;cu.bevel_resolution=4;cu.use_fill_caps=True
        sp=cu.splines.new('BEZIER');sp.bezier_points.add(1)
        for q,(a,h1,h2) in zip(sp.bezier_points,(((-.15,0,.03),(-.2,0,.1),(-.08,0,-.1)),((.15,0,.03),(.08,0,-.1),(.2,0,.1)))):
            q.co=a;q.handle_left=h1;q.handle_right=h2
        s.mouth=anim(add(cu,ye,s.b,(0,-.2,-.3)))
        s.door=anim(empty(s.b,(-.55,-.17,0)));box(.98,1.4,.07,ye,s.door,(.49,-.02,0),r=.03,round2=.2);cyl(.05,.1,blk,s.door,(.86,-.03,-.05))
        s.leg=[]
        for i in(-1,1):
            l=anim(empty(s.b,(i*.27,0,-.72)));cyl(.085,.3,blk,l,(0,0,-.12),'z');box(.24,.13,.36,ye,l,(0,-.05,-.235),r=.06);s.leg.append(l)
        s.arm=[]
        for i in(-1,1):
            l=anim(empty(s.b,(i*.55,-.05,-.08)));cyl(.065,.46,cream,l,(i*.2,0,0),'x',bev=.05);ball(.12,ye,l,(i*.46,0,0));s.arm.append(l)
    def pose(s,x=None,y=None,z=0,sq=0,rz=0,ry=0,rx=0,look=(0,0),arm=(0,0),armf=(0,0),door=-105,sc=1,blink=0,smile=1,walk=0,wamp=0):
        if x is not None:s.r.location.x=x
        if y is not None:s.r.location.y=y
        s.r.location.z=z;s.r.scale=(sc*(1+sq*.6),sc*(1+sq*.6),sc*(1-sq));s.r.rotation_euler=(rx,ry,rz)
        for q,i in zip(s.pu,(-1,1)):q.location=(i*.205+look[0]*.075,-.055,look[1]*.1)
        s.eye.scale=(1,1,max(.06,1-blink));s.mouth.scale=(1,1,smile)
        for a,i,v,f in zip(s.arm,(-1,1),arm,armf):a.rotation_euler=(0,-i*v,-i*f)
        s.door.rotation_euler=(0,0,math.radians(door))
        for l,i in zip(s.leg,(-1,1)):l.rotation_euler=(wamp*math.sin(walk+(0 if i<0 else math.pi)),0,0)
def nokia(body,scr,p=None,loc=(0,0,0),s=1,keys=wh,word=wh):
    g=empty(p,loc);g.scale=(s,s,s)
    box(1.5,3.3,.3,body,g,r=.09,round2=.3);box(1.54,3.2,.2,chm,g,(0,.02,0),r=.05,round2=.3)
    box(.4,.05,.03,dk,g,(0,-.15,1.5),r=.01);svg(NOKIA,.62,word,g,(0,-.158,1.33),depth=.012,bev=.002)
    box(1.27,1.46,.04,blk,g,(0,-.145,.5),r=.015,round2=.08);plane(1.13,1.34,scr,g,(0,-.169,.5),rc=.03)
    box(.44,.26,.06,chm,g,(0,-.16,-.42),r=.03,round2=.09);box(.2,.1,.06,body,g,(0,-.175,-.42),r=.02)
    for i in(-1,1):
        box(.36,.1,.05,keys,g,(i*.47,-.16,-.35),r=.02,round2=.04);box(.36,.1,.05,mat('#35C46A' if i<0 else '#FF4B3E',.4),g,(i*.47,-.16,-.5),r=.02,round2=.04)
    for r in range(4):
        for c in range(3):
            box(.38,.17,.05,keys,g,((c-1)*.45,-.16,-.72-r*.225),r=.02,round2=.06)
            text('123456789*0#'[r*3+c],.12,dk if keys is wh else wh,g,((c-1)*.45,-.187,-.72-r*.225),w=700,depth=.004,bev=0)
    return g
def nscreen(name):
    m=img('tex/nk.png',0,name);M[name]=emat(m);return m
# ---------- world
def wallset(i,wall,floor,trim,x0=None):
    x=SETX[i]
    box(13,14,.3,mat(wall,.85),None,(x,1.6,5),r=0);box(13,.09,.5,mat(trim,.5),None,(x,1.45,6.95),r=.04);box(13,.05,.5,mat(trim,.5),None,(x,1.45,6.72),r=.02)
    box(13,.5,5.4,mat(floor,.35,coat=.5),None,(x,-1.2,-.25),r=0);box(13,.22,.2,mat(trim,.45),None,(x,-3.85,-.12),r=.06)
if 0 in SETS:
    wallset(0,'#C9DCF8',NB,'#EAF1FC');
    box(13,14,.3,mat('#C9DCF8',.85),None,(-13,1.6,5),r=0);box(13,.5,5.4,mat(NB,.35,coat=.5),None,(-13,-1.2,-.25),r=0)
    # ---------- set 0 : switchboard + NOKIA sign
    g0=empty(None,(0,1.1,0))
    box(4.9,5.35,.5,bl,g0,(0,.1,2.6),r=.1,round2=.18);box(5.05,.12,.62,chm,g0,(0,.08,5.3),r=.05)
    sign=anim(empty(g0,(0,-.28,4.42)))
    box(4.0,1.22,.26,chm,sign,(0,.06,0),r=.08,round2=.26);sgm=mat('#FFFFFF',.35,name='signface');M['sign']=emat(sgm)
    box(3.8,1.04,.26,sgm,sign,(0,.0,0),r=.05,round2=.2)
    lgm=mat(NB,.3,name='logoblue');svg(NOKIA,3.15,lgm,sign,(0,-.17,0),depth=.09,bev=.01)
    random.seed(4)
    jm=[mat('#FFC421',.3,name='j0'),mat('#7FB4FF',.3,name='j1'),mat('#FFFFFF',.3,name='j2')]
    for k,m in enumerate(jm):M[f'j{k}']=emat(m)
    for r in range(13):
        for sx in(-1,1):
            for c in range(2):
                x=sx*(1.92+c*.32);z=.5+r*.25
                cyl(.085,.05,chm,g0,(x,-.17,z),n=24);cyl(.045,.06,dk,g0,(x,-.175,z),n=16)
                if (r+c)%2==0:ball(.035,jm[random.randrange(3)],g0,(x+.13*sx*0,-.17,z+.125))
    s0=nscreen('scr0');ph0=anim(nokia(mat('#0E2F6E',.25,coat=.8),s0,None,(-.72,.35,1.98),1.12))
    sock=empty(None,(1.02,.62,3.35));box(.78,.62,.2,wh,sock,r=.05,round2=.14);cyl(.24,.3,chm,sock,(0,-.1,0));cyl(.15,.32,dk,sock,(0,-.12,0))
    cyl(.06,.4,chm,sock,(0,-.0,.48),'z')
    plug=anim(empty(None,(1,-1,2)))  # points to -z local => built along z up
    cyl(.17,.42,wh,plug,(0,0,-.1),'z',.05);cyl(.2,.1,chm,plug,(0,0,.12),'z');cyl(.09,.3,chm,plug,(0,0,.3),'z',.04);cyl(.12,.14,ye,plug,(0,0,-.36),'z',.04)
    cab=cable(ye,.07)
    spm=mat('#FFE9A0',.4,emit=18,name='spark');sparks=[]
    for k in range(16):
        o=anim(ball(.035,spm,None,(1.02,.3,3.35)));sparks.append((o,random.uniform(0,6.28),random.uniform(1.6,4),random.uniform(-1,0)))
    m0=Mascot(1.05)
    def pose0(t):
        # power
        on=0 if t<tN else (1+.9*math.exp(-7*(t-tN)))
        if t>tD+.22:
            f=t-(tD+.22);on=[.25,1,.1,.8,.05,.45,0][min(6,int(f/.055))]
        M['sign'].default_value=.02+on*.62;M['scr0'].default_value=.015+on*1.0
        for k in range(3):M[f'j{k}'].default_value=on*(3 if int(t*9+k)%3 else 1)
        sign.scale=(1+.06*kick(t,tN,5,8),)*3
        ph0.rotation_euler=(0,.03*kick(t,tN,6,7),.0)
        # mascot leap & plug
        j=P(t,tN-.24,tN);dn=P(t,tN+.12,tN+.4)
        z=1.5*out(j)*(1-dn*dn)
        sq=.2*ss(P(t,0,.14))*(1-P(t,tN-.26,tN-.18)) + (.22*kick(t,tN+.4,3,9))-.08*(j>0 and dn==0)
        shock=P(t,tD+.25,tD+.35)
        m0.pose(x=.98+.12*ss(shock)+.02*math.sin(t*90)*shock,z=z,sc=.86,sq=sq,rz=lp(-.12,.18,ss(P(t,tN+.3,tN+.6)))-.1*shock,ry=.12*math.sin(j*math.pi),look=(lp(.2,-.5,P(t,.7,.85)),lp(.9,1,j)) ,
            arm=(lp(-.4,.6,j)*(1-dn)+dn*.2+shock*1.0,lp(-.3,1.35,j)*(1-dn)+dn*.3+shock*.9),smile=lp(1,-.8,shock),door=-112+25*kick(t,tN,3,5),blink=1 if .98<t<1.04 else 0)
        # plug follows hand, then stays in socket
        hx=.98+.55
        a=(hx,-1.75,1.0+z*.9);b=(1.02,.46,2.92);k=ss(j)
        plug.location=tuple(lp(a[i],b[i],k) for i in range(3));plug.rotation_euler=(0,lp(.35,0,k),0)
        e=Vector(plug.location)+Vector((-.05*(1-k),0,-.45))
        set_cable(cab,e,e+Vector((0,0,-1.3)),Vector((3.0,-1.6,-.6)),Vector((4.4,-1.2,.1)))
        for o,an,v,dy in sparks:
            s=t-tN
            if 0<=s<.5:o.location=(1.02+math.cos(an)*v*s,.3+dy*s*2,3.1+math.sin(an)*v*s-4*s*s);o.scale=(1-s/.5,)*3
            else:o.scale=(0,0,0)
    POSE[0]=pose0
if 1 in SETS:
    X1=SETX[1];wallset(1,'#D6E4FA',NL,'#F2F6FD')
    # ---------- set 1 : ten phones
    box(5.2,.14,.9,wh,None,(X1,1.0,1.55),r=.04);box(5.2,.14,.9,wh,None,(X1,1.0,3.12),r=.04);box(4.9,3.5,.1,mat('#B4CDF5',.7),None,(X1,1.42,3.05),r=.02,round2=.1)
    s1=nscreen('scr1');gry=mat('#A9B4C6',.5);gk=mat('#C4CCD9',.5);goff=mat('#5E6878',.4)
    ten=[]
    for k in range(10):
        r,c=divmod(k,5);p=anim(empty(None,(X1+(c-2)*.82,.75,(3.12 if r==0 else 1.55)+.74)))
        q=empty(p);q.scale=(.4,.4,.4)
        box(1.5,3.3,.3,gry,q,r=.09,round2=.3);box(1.2,1.4,.04,goff,q,(0,-.15,.5),r=.01)
        for i in range(4):
            for j in range(3):box(.36,.16,.05,gk,q,((j-1)*.45,-.16,-.6-i*.24),r=.02)
        b=None
        if k in(1,3,5,9):
            b=anim(nokia(bl2,s1,p,(0,0,0),.4));b.rotation_euler=(0,0,math.pi)
        ten.append((p,q if b is None else anim(q),b))
    yr=anim(empty(None,(X1,.6,5.35)));text('2007',1.05,bl,yr,(0,0,0),depth=.22,bev=.02)
    m1=Mascot(X1)
    def pose1(t):
        # set 1
        t7=wt('2007');s=t-t7;yr.scale=(max(.001,back(P(s,0,.3))),)*3;yr.rotation_euler=(0,.05*kick(t,t7+.2,3,5),0)
        tf=wt('four');M['scr1'].default_value=.95
        n=0
        for k,(p,q,b) in enumerate(ten):
            zz=(3.12 if k<5 else 1.55)+.74
            pop=.5*(1-spr(t-1.95-k*.035,2.6,8)) if t>1.95+k*.035 else .5
            p.location.z=zz+pop*0;p.scale=(max(.001,back(P(t,1.95+k*.04,2.2+k*.04))),)*3;p.rotation_euler=(0,0,0)
            if b:
                u=P(t,tf-.05+n*.13,tf+.28+n*.13);n+=1
                p.rotation_euler=(0,0,math.pi*io(u));p.location.y=.75-.7*math.sin(math.pi*u)-.35*ss(u);p.scale=(p.scale[0]*(1+.12*ss(u)),)*3
                q.scale=(.4,.4,.4) if u<.5 else (0,0,0);b.scale=(.4,.4,.4) if u>=.5 else (0,0,0)
                tn=wt('nokias');p.location.z+=.12*abs(math.sin((t-tn)*9+n))*(1-P(t,tn+.5,tn+.9)) if t>tn else 0
        hop=abs(math.sin((t-tf)*math.pi/.26))*.35*(1-P(t,tf+1.05,tf+1.1)) if t>tf else 0
        m1.pose(x=X1+lp(-1.0,1.0,ss(P(t,tf,tf+1.05))),y=-1.35,z=hop,sc=.72,sq=.12*kick(t,tf+1.1,3,8),rz=.25*math.sin(t*2),look=(.2,1),arm=(.5+.3*math.sin(t*7),.9+.3*math.sin(t*8)),blink=1 if 2.8<t<2.9 or 5.2<t<5.3 else 0)
    POSE[1]=pose1
# sets 2..7; each build(i) returns pose(t)
def simg(name,key,e=0):
    m=img(f'tex/{name}.png',e,key);M[key]=emat(m);return m
AB='#1D1D1F'
MS=['#F25022','#7FBA00','#00A4EF','#FFB900']
def grav(p0,v,s,g=14):return (p0[0]+v[0]*s,p0[1]+v[1]*s,p0[2]+v[2]*s-g*s*s/2)
def iphone(p,scr):
    g=empty(p);box(2.0,3.8,.2,mat('#D9DBDF',.18,1),g,r=.08,round2=.34);box(1.9,3.7,.05,mat('#08080A',.12,coat=1),g,(0,-.09,0),r=.015,round2=.3)
    plane(1.72,2.58,scr,g,(0,-.119,.04));cyl(.17,.02,mat('#1B1B1F',.35),g,(0,-.115,-1.55),bev=.008);box(.1,.1,.01,mat('#77777C',.3),g,(0,-.128,-1.55),r=.002,round2=.02)
    box(.42,.05,.02,mat('#55555A',.4),g,(0,-.115,1.62),r=.005)
    # back
    q=empty(g);q.rotation_euler=(0,0,math.pi);box(1.9,3.7,.03,mat('#B9BCC2',.25,1),q,(0,-.09,0),r=.01,round2=.3);svg(APPLE,.62,mat(AB,.2),q,(0,-.11,.45),depth=.01,bev=.002)
    return g
def set2():
    X=SETX[2];wallset(2,'#EDEDF0','#D5D6DB','#FFFFFF')
    box(4.4,4.9,.12,mat('#DCDDE2',.6),None,(X,1.38,2.7),r=.03,round2=.25)
    lg=anim(empty(None,(X,.95,5.22)));svg(APPLE,1.12,mat(AB,.25,coat=.6),lg,(0,0,0),depth=.2,bev=.02)
    halo=mat('#FFFFFF',.4,name='halo');M['halo']=emat(halo)
    cyl(1.05,.35,mat('#FFFFFF',.35,coat=.4),None,(X,0,.17),'z',.05,64)
    scr=simg('ip','ipscr');ip=anim(empty(None,(X,0,2.3)));iphone(ip,scr)
    keys=[]
    for r in range(4):
        for c in range(3):
            k=anim(empty(None));box(.48,.24,.09,bl2,k,r=.03,round2=.07);text('123456789*0#'[r*3+c],.17,wh,k,(0,-.047,0),w=700,depth=.006,bev=0)
            keys.append((k,(X+(c-1)*.55,-.18,1.62-r*.3),((c-1)*2.4+random.uniform(-.5,.5),-2.2-random.random(),2.6+random.uniform(0,1.6)),random.uniform(-9,9)))
    tiles=[]
    pos=[(-1.56,3.9),(1.54,4.0),(-1.6,2.85),(1.6,2.95),(-1.55,1.8),(1.6,1.95),(-.95,4.35),(.98,4.4)]
    for i,(a,b) in enumerate(pos):
        k=anim(empty(None));box(.72,.72,.16,mat('#FFFFFF',.35,coat=.5),k,r=.04,round2=.17)
        plane(.68,.68,simg(f'app{i}',f'app{i}',.85),k,(0,-.083,0),rc=.15);tiles.append((k,a,b))
    m=Mascot(X)
    tA,tI,tK,tO,tT,tP=wt('apple'),wt('iphone'),wt('keypad'),wt('one'),wt('touch'),wt('apps')
    def pose(t):
        M['halo'].default_value=0
        lg.scale=(max(.001,back(P(t,tA,tA+.3),2.2)),)*3;lg.rotation_euler=(0,0,.5*(1-P(t,tA,tA+.45)))
        k=P(t,tI-.15,tI+.3);ip.location.z=lp(-2.2,2.32,back(k,1.2));ip.rotation_euler=(0,.02*math.sin(t*1.5),math.pi*(1-io(P(t,tI+.02,tI+.5)))+.05*math.sin(t*1.2))
        on=P(t,tO+.02,tO+.2);ip.scale=(1+.07*math.sin(math.pi*P(t,tO,tO+.35))+.03*math.sin(math.pi*P(t,tT,tT+.2)),)*3
        M['ipscr'].default_value=.012+1.0*on
        vis=t>tI+.42
        for j,(o,p0,v,w) in enumerate(keys):
            s=t-tK-.02*(j%5)
            if s<0:o.location=(p0[0],p0[1],p0[2]+ip.location.z-2.32);a=P(t,tI+.38+j*.012,tI+.52+j*.012);o.scale=(max(0,back(a)) if a>0 else 0,)*3;o.rotation_euler=(0,0,0)
            else:
                q=grav(p0,v,s);o.location=q;o.rotation_euler=(w*s,w*.7*s,w*.4*s);o.scale=(1,)*3 if q[2]>-4 else (0,0,0)
        for j,(o,a,b) in enumerate(tiles):
            t0=[tT,tT,tT+.12,tT+.12,tP-.05,tP-.05,tP+.05,tP+.05][j];u=P(t,t0,t0+.42);e=back(u,1.4) if u>0 else 0
            o.location=(X+lp(0,a,e),lp(-.2,-.55,e),lp(2.4,b,e)+.06*math.sin(t*3+j*1.3)*u);o.scale=(max(0,e),)*3;o.rotation_euler=(.08*math.sin(t*2+j),.12*math.sin(t*2.3+j*2),(1-u)*3+.15*math.sin(t*1.9+j))
        # mascot: hides behind right, watches, then taps
        jump=math.sin(math.pi*P(t,tT-.22,tT+.12));hp=abs(math.sin((t-tP)*8))*.22 if t>tP else 0
        en=back(P(t,6.95,7.3),1)
        m.pose(x=X+lp(3.2,1.25,en)-.25*ss(P(t,tT-.3,tT)),y=-1.35,z=.75*jump+hp,sc=.74,rz=-.25+.1*math.sin(t*3),ry=-.12*jump,look=(lp(-.8,-.6,0),.7 if t<tK else(.0 if t<tO else .8)),arm=(lp(.1,1.2,P(t,tT-.2,tT))+.5*P(t,tK,tK+.1)*(1-P(t,tK+.4,tK+.6)),.2+.7*P(t,tK,tK+.1)+.2*math.sin(t*6)),smile=-.5 if tK<t<tO+.1 else 1,door=-118,blink=1 if 8.0<t<8.08 or 11.9<t<11.98 else 0,sq=.15*kick(t,7.3,3,8))
    return pose
def set3():
    X=SETX[3];wallset(3,'#C9DCF8',NB,'#EAF1FC')
    box(4.6,.09,.9,wh,None,(X,-1.2,.03),r=.02)
    sg=empty(None,(X,1.2,4.75));box(3.3,.95,.24,wh,sg,r=.05,round2=.2);svg(NOKIA,2.7,bl,sg,(0,-.15,0),depth=.07,bev=.008)
    ld=simg('load','load',1);nk=anim(empty(None));nokia(mat('#0E2F6E',.25,coat=.8),ld,nk,(0,0,1.98),.92)
    box(1.7,.16,1.0,ye,nk,(0,.1,.34),r=.05);wh2=[]
    for i in(-1,1):
        w=anim(empty(nk,(i*.55,-.42,.17)));cyl(.17,.12,blk,w,n=32);cyl(.07,.14,chm,w,n=20);box(.24,.04,.15,wh,w,r=.01);wh2.append(w)
    M['ipscr3']=None;s=simg('ip','ipscr3',1);ip=anim(empty(None));iphone(ip,s);ip.scale=(.62,)*3
    m=Mascot(X);tz=wt('too')
    lines=[anim(box(1.1,.05,.05,wh,None,(X,-1.8,1.2+i*.55),r=.02)) for i in range(4)]
    def pose(t):
        a=14.1;d=(t-a)*.28;j=abs(math.sin(t*11))
        nk.location=(X-.05+d,-.3,.05+.015*math.sin(t*30));nk.rotation_euler=(0,-.03+.02*math.sin(t*11),.12)
        for w in wh2:w.rotation_euler=(0,(t-a)*1.7,0)
        m.pose(x=X-1.35+d+.04*math.sin(t*11),y=-1.05,z=0,sc=.8,ry=.2+.03*math.sin(t*11),rz=.55,look=(.9,.3),arm=(.3,.15),armf=(0,0),smile=-.7,walk=t*15,wamp=.6,door=-172,blink=0)
        u=P(t,tz-.12,tz+.5);ip.location=(X+lp(-4.6,5.2,u*u*(3-2*u)*.6+u*.4),-1.75,1.55+.1*math.sin(u*9));ip.rotation_euler=(0,.18,.12)
        for i,l in enumerate(lines):l.location.x=ip.location.x-1.6-.35*(i%2);l.location.z=.75+i*.5
    return pose
def set4():
    X=SETX[4];wallset(4,'#D6E4FA',NL,'#F2F6FD')
    for i in range(1,5):
        z=i*.92;box(4.0,.035,.05,mat('#8FB0E6',.5),None,(X+.1,1.35,z),r=.01);text(f'{i*10}%',.24,bl,None,(X-1.95,1.3,z+.17),w=700,depth=.02,bev=0)
    colm=anim(empty(None,(X+.15,-.1,3.68)));box(2.0,4.4,1.1,bl2,colm,(0,0,-2.2),r=.1);svg(NOKIA,1.55,wh,colm,(0,-.57,-.98),depth=.05,bev=.006)
    nums={n:anim(text(f'{n}%',.76,wh,colm,(0,-.57,-.43),depth=.07,bev=.01)) for n in range(15,41)}
    box(2.5,.22,1.6,wh,None,(X+.15,-.1,.05),r=.06)
    y7=anim(text('2007',.8,bl,None,(X,.5,5.3),depth=.16,bev=.015));y13=anim(text('2013',.8,mat('#FF4B3E',.35,coat=.4),None,(X,.5,5.3),depth=.16,bev=.015))
    m=Mascot(X);tY=wt('2013')+.05;tC=wt('crashed');tF=wt('fifteen')
    def pose(t):
        f=P(t,tC+.02,tC+.42);v=lp(40,15,f*f);h=v*.092+(.10*kick(t,tC+.42,4,8)*-1 if f>=1 else 0)
        wob=.02*math.sin(t*38)*P(t,tY+.3,tC)*(f<=0)
        colm.location=(X+.15+wob,-.1,h);colm.rotation_euler=(0,wob*.6,0)
        n=max(15,min(40,round(v)));pp=1+.25*math.sin(math.pi*P(t,tF,tF+.25))
        for k,o in nums.items():o.scale=(pp,)*3 if k==n else (0,0,0)
        u=P(t,tY-.15,tY+.15);y7.scale=(1 if u<.5 else 0,)*3;y13.scale=(1+.15*kick(t,tY+.15,3,7) if u>=.5 else 0,)*3
        y7.rotation_euler=(math.pi/2+u*math.pi,0,0);y13.rotation_euler=(math.pi/2-(1-u)*math.pi,0,0)
        lag=.0 if f<=0 else max(0,.95*math.sin(math.pi*P(t,tC+.05,tC+.62)))
        air=0<P(t,tC+.05,tC+.62)<1
        m.pose(x=X+.15+wob,y=-.15,z=h+lag,sc=.66,rz=.15*math.sin(t*2.2),ry=wob*2,sq=.25*kick(t,tC+.62,3,8),look=(0,-.9 if t>tY+.4 else .8),arm=(1.3+.3*math.sin(t*30),)*2 if air else((.35+.2*math.sin(t*9),.35-.2*math.sin(t*9)) if t<tC else (-.5,-.5)),smile=1 if t<tY+.3 else -.8,door=-105-40*lag,blink=1 if 18.95<t<19.05 or 19.4<t<19.48 else 0)
    return pose
def set5():
    X=SETX[5];wallset(5,'#F1F1F2','#737373','#FFFFFF')
    sg=anim(empty(None,(X,1.1,4.78)));box(3.95,1.05,.24,mat('#FFFFFF',.35,coat=.3),sg,r=.05,round2=.14)
    k=3.4/337.6;wm=path_d('logo/ms_full.svg')[0]
    svg(wm,(337.6-93)*k,mat('#5E5E5E',.4),sg,((93+(337.6-93)/2-168.8)*k,-.14,0),depth=.05,bev=.004)
    for i,c in enumerate(MS):box(34.2*k,34.2*k,.07,mat(c,.4),sg,((17.1+37.8*(i%2)-168.8)*k,-.14,(18.9-37.8*(i//2))*k),r=.008)
    win=[];wp=empty(None,(X,.95,2.35))
    for i,c in enumerate(MS):
        o=anim(empty(wp,((-.93 if i%2==0 else .93),0,(.93 if i<2 else -.93))));mm=mat(c,.35,name='w'+c);M['w'+str(i)]=emat(mm);box(1.76,1.76,.3,mm,o,r=.05);win.append(o)
    nk=anim(empty(None));s=simg('nk','scr5',1);nokia(mat('#0E2F6E',.25,coat=.8),s,nk,(0,0,0),.55)
    tag=anim(empty(None));box(2.9,1.12,.12,ye,tag,(0,0,-.95),r=.04,round2=.2);box(.04,.9,.04,blk,tag,(-1.0,.0,-.1),r=.01);box(.04,.9,.04,blk,tag,(1.0,0,-.1),r=.01)
    text('$7 BILLION',.6,blk,tag,(0,-.07,-.95),depth=.04,bev=.004)
    m=Mascot(X);tS=wt('sold');tM=wt('microsoft');t7=wt('seven')
    def pose(t):
        sg.scale=(1+.06*kick(t,tM,5,7),)*3
        for i,o in enumerate(win):
            u=t-tM-.02-i*.07;M['w'+str(i)].default_value=.0 if u<0 else .25+.8*math.exp(-6*u);o.scale=(1+(.1*math.exp(-6*u)*math.sin(20*u) if u>0 else 0),)*3;o.location.y=-.12*math.exp(-7*u)*(u>0)
        u=P(t,tM-.5,tM);e=ss(u);mx=X-.95
        a=(mx,-1.45,1.95+.05*math.sin(t*8));b=(X,.55,2.95)
        nk.location=(lp(a[0],b[0],e),lp(a[1],b[1],e),lp(a[2],b[2],e)+.9*math.sin(math.pi*u));nk.rotation_euler=(0,-2*math.pi*io(u),0);nk.scale=(1+.12*kick(t,tM,4,8),)*3
        q=spr(t-t7+.05,1.5,4.5);tag.location=(X,-.45,lp(8.2,3.05,q) if t>t7-.06 else 30);tag.rotation_euler=(0,.18*kick(t,t7,1.6,2.6),0)
        up=1.45*(1-P(t,tM-.45,tM-.2))
        hp=abs(math.sin((t-t7)*7))*.1 if t7<t<t7+1.0 else 0
        m.pose(x=mx+.0+lp(0,.0,0),y=-1.45,z=hp,sc=.74,sq=.18*math.sin(math.pi*P(t,tM-.62,tM-.42)),rz=.15,look=(.5,.95),arm=(up+.4*(1-up/1.45),up+.7*(1-up/1.45)+.2*math.sin(t*7)*(up<.1)),smile=1,blink=1 if 23.9<t<24 or 20.7<t<20.8 else 0)
    return pose
def set6():
    X=SETX[6];wallset(6,'#F1F1F2','#737373','#FFFFFF')
    for i,c in enumerate(MS):box(1.25,.16,.14,mat(c,.4),None,(X-1.89+i*1.26,1.3,5.6),r=.03)
    pp=anim(empty(None,(X,.5,3.05)));box(3.95,4.75,.18,mat('#5E5E5E',.45,coat=.3),pp,(0,.12,0),r=.05,round2=.14);box(1.3,.34,.22,chm,pp,(0,-.02,2.3),r=.06,round2=.1)
    pm=simg('paper','paper',1.0);plane(3.6,4.26,pm,pp,(0,-.0,-.08))
    st=anim(empty(pp,(.05,-.06,-1.52)));red=mat(MS[0],.5,emit=.35)
    f=empty(st);f.rotation_euler=(0,-.16,0)
    for z in(-.42,.42):box(3.2,.07,.03,red,f,(0,0,z),r=.005)
    for x in(-1.57,1.57):box(.07,.9,.03,red,f,(x,0,0),r=.005)
    text('WRITTEN OFF',.46,red,f,(0,0,0),depth=.02,bev=0)
    stp=anim(empty(None));box(3.3,1.0,.3,mat('#3A3A3C',.4,coat=.4),stp,(0,0,0),r=.05);cyl(.2,.9,ye,stp,(0,-.55,0),'y',.06);ball(.38,ye,stp,(0,-1.05,0))
    strike=anim(empty(pp,(-1.32,-.03,-.6)));box(2.35,.13,.04,red,strike,(1.175,0,0),r=.02)
    m=Mascot(X);tw=wt('written')+.1;to=wt('off')
    def pose(t):
        h=t>=tw;d=P(t,tw-.28,tw);u=P(t,tw+.12,tw+.5)
        y=lp(-3.2,.18,d**3) if t<tw+.12 else lp(.18,-4.5,io(u));zz=lp(3.4,1.68,ss(d)) if t<tw+.12 else lp(1.68,5.2,io(u))
        stp.location=(X+.05+(lp(0,3.5,io(u)) if u>0 else 0),y,zz);stp.rotation_euler=(0,-.16,0);stp.scale=(1,1,1) if P(t,tw-.4,tw-.3)>0 and u<1 else (0,0,0)
        st.scale=(1,)*3 if h else (0,0,0)
        pp.location.y=.5+.12*math.exp(-9*(t-tw))*h;pp.rotation_euler=(.05*kick(t,tw,4,6),0,.03*math.sin(t*1.3))
        k=ss(P(t,to-.05,to+.18));strike.scale=(k if k>.001 else 0,1,1)
        hp=.55*math.sin(math.pi*P(t,tw+.02,tw+.4))
        m.pose(x=X+1.2,y=-1.5,z=hp,sc=.68,rz=-.2,look=(-.6,.8),arm=(.3+1.1*P(t,tw-.3,tw)*(1-P(t,to+.4,to+.6)),.3+1.1*P(t,tw-.3,tw)*(1-P(t,to+.4,to+.6))),smile=1 if t<tw else -.9,sq=.2*kick(t,tw+.4,3,8),blink=1 if 25.3<t<25.38 else 0,door=-110+30*kick(t,tw,3,5))
    return pose
def set7():
    X=SETX[7];wallset(7,'#C9DCF8',NB,'#EAF1FC')
    box(4.5,5.0,.2,bl,None,(X,1.35,2.75),r=.05,round2=.2)
    sg=anim(empty(None,(X,1.05,4.7)));box(3.7,1.05,.24,mat('#FFFFFF',.35,emit=.3),sg,r=.05,round2=.22);svg(NOKIA,3.05,bl2,sg,(0,-.15,0),depth=.08,bev=.01)
    box(4.4,.16,1.0,wh,None,(X,.7,1.28),r=.05)
    ph=[]
    a=anim(empty(None));s7=simg('nk','scr7',.95);nokia(mat('#0E2F6E',.25,coat=.8),s7,a,(0,0,0),.56);ph.append((a,0))
    # brick
    b=anim(empty(None));g=empty(b);g.scale=(.56,)*3;nv=mat('#33415E',.45);lt=mat('#D9DEE6',.4)
    box(1.5,3.2,.55,nv,g,r=.16,round2=.5);box(1.22,1.25,.06,lt,g,(0,-.27,.62),r=.02,round2=.28);box(1.0,.72,.04,mat('#9DB86A',.4,emit=.35),g,(0,-.305,.6),r=.01,round2=.05)
    svg(NOKIA,.62,mat('#33415E',.4),g,(0,-.305,1.08),depth=.01,bev=.001);box(.62,.17,.07,lt,g,(0,-.29,-.24),r=.03,round2=.08)
    for z,w in((.72,.75),(.55,.5)):box(w,.06,.01,mat('#2C3A1E',.6),g,(0,-.33,z),r=.002)
    for r in range(4):
        for c in range(3):box(.32,.17,.07,lt,g,((c-1)*.42,-.29,-.52-r*.25),r=.03,round2=.08)
    ph.append((b,-1.4))
    # slider
    c=anim(empty(None));g=empty(c);g.scale=(.56,)*3;sv=mat('#C9CED6',.25,.8)
    box(1.45,2.6,.22,mat('#8F97A3',.3,.7),g,(0,.12,-.38),r=.07,round2=.2);box(1.5,2.35,.24,sv,g,(0,-.08,.5),r=.07,round2=.2)
    plane(1.2,1.42,s7,g,(0,-.206,.62),rc=.04);svg(NOKIA,.55,blk,g,(0,-.205,1.47),depth=.01,bev=.001);box(.34,.24,.05,blk,g,(0,-.21,-.38),r=.02,round2=.06)
    for r in range(3):
        for k in range(3):box(.4,.17,.05,wh,g,((k-1)*.45,-.0,-.86-r*.24),r=.02,round2=.05)
    ph.append((c,1.4))
    cm=anim(empty(None));box(4.1,.95,.12,wh,cm,(0,.02,0),r=.03,round2=.25);plane(3.95,.869,simg('cmt','cmt',.9),cm,(0,-.045,0),rc=.2)
    m=Mascot(X);t0=wt('so',-1);tF=wt('first');tN2=wt('nokia',-1);tT=wt('tell');tc=wt('comments')
    def pose(t):
        sg.scale=(1+.07*kick(t,tN2,4,7),)*3
        for i,(o,x) in enumerate(ph):
            tt=t0+.18+[.12,0,.24][i];u=P(t,tt,tt+.32);hb=.16*abs(math.sin((t-tN2)*8+i))*(tN2<t<tN2+.8)
            o.location=(X+x,.45,lp(5.0,2.28,out(u))+.0+hb);o.scale=(max(0,back(u)) if u>0 else 0,)*3;o.rotation_euler=(0,0,.22*math.sin(t*1.8+i*2)+(1-u)*2)
        q=back(P(t,tT,tT+.3),1.5) if t>tT else 0;cm.location=(X,-1.9,1.08+.03*math.sin(t*3));cm.scale=(.87*max(0,q)*(1+.05*kick(t,tc,3,6)),)*3
        # mascot jumps up to sit behind the comment bar
        m.pose(x=X+lp(0,1.15,ss(P(t,tT-.25,tT+.05))),y=lp(-1.5,-1.2,P(t,tT-.2,tT)),z=.9*math.sin(math.pi*P(t,tT-.28,tT+.1))*.6+lp(0,1.18,ss(P(t,tT-.2,tT+.05))),sc=.66,rz=.12*math.sin(t*2),look=(lp(.1,-.5,P(t,tT,tT+.2)),lp(.9,-.9,P(t,tT+.1,tT+.3))),arm=(.4+.2*math.sin(t*5),1.0+.45*math.sin(t*11)),smile=1.15,blink=1 if 28.9<t<28.98 or 31.3<t<31.38 else 0,sq=.15*kick(t,tT+.1,3,8))
    return pose

for k in SETS:
    random.seed(20+k)
    if k>1:POSE[k]=globals()[f'set{k}']()
WALLS=[('#C9DCF8',NB,'#EAF1FC'),('#D6E4FA',NL,'#F2F6FD'),('#EDEDF0','#D5D6DB','#FFFFFF'),('#C9DCF8',NB,'#EAF1FC'),('#D6E4FA',NL,'#F2F6FD'),('#F1F1F2','#737373','#FFFFFF'),('#F1F1F2','#737373','#FFFFFF'),('#C9DCF8',NB,'#EAF1FC')]
for k in range(8):
    if k not in SETS and (k-1 in SETS or k+1 in SETS):wallset(k,*WALLS[k])
# ---------- camera & lights
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('cam',cam);col.objects.link(co);sc.camera=co
cam.sensor_fit='VERTICAL';cam.angle=math.radians(29);co.rotation_euler=(math.radians(90),0,0);anim(co)
rig=anim(empty(None))
def area(loc,rot,size,pw,c):
    l=bpy.data.lights.new('l','AREA');l.size=size;l.energy=pw;l.color=hexc(c)[:3];o=bpy.data.objects.new('l',l);col.objects.link(o);o.parent=rig;o.location=loc
    o.rotation_euler=(Vector(rot)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
area((-5.5,-7,10.5),(0,0,2.4),1.6,1500,'#FFF1DC');area((6,-9,5),(0,0,2.5),6,420,'#DCE8FF')
wd=bpy.data.worlds.new('w');sc.world=wd;wd.use_nodes=True;wd.node_tree.nodes['Background'].inputs[0].default_value=hexc('#EAF1FF');wd.node_tree.nodes['Background'].inputs[1].default_value=.55
# ---------- timing
tN=wt('nokia')+.06;tD=wt('disappear')
CUTS=[(1.72,0,1),(6.46,1,2),(14.1,2,3),(15.72,3,4),(20.06,4,5),(24.28,5,6),(27.84,6,7)]
BEG=[-1]+[c[0]+.17 for c in CUTS]
def camx(t):
    x=SETX[0]
    for tc,a,b in CUTS:
        k=P(t,tc,tc+.34)
        if k>0:x=lp(SETX[a],SETX[b],io(k))
    return x
def frame(t):
    x=camx(t);i=max(k for k in range(8) if t>=BEG[k]);push=.45*P(t,max(0,BEG[i]),(BEG+[32])[i+1])
    sh=.05*kick(t,wt('nokia')+.06,9,9)+.07*kick(t,wt('written')+.1,9,8)+.05*kick(t,wt('crashed')+.42,9,8)
    co.location=(x+sh,-15.2+push,3.28+sh*.6);rig.location=(x,0,0)
    for k,f in POSE.items():f(t)
def bake(f0,f1):
    for f in range(f0-1,f1+2):
        frame(f/FPS);bpy.context.view_layer.update()
        for o in A:
            o.keyframe_insert('location',frame=f);o.keyframe_insert('rotation_euler',frame=f);o.keyframe_insert('scale',frame=f)
        for s in M.values():s.keyframe_insert('default_value',frame=f)
        for q in (cab.data.splines[0].points if cab else []):q.keyframe_insert('co',frame=f)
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
        if os.path.exists(HERE+f'/ff/{f:04d}.jpg'):continue
        T=time.time();sc.frame_set(f);sc.render.filepath=HERE+f'/ff/{f:04d}.jpg';bpy.ops.render.render(write_still=True);print('F',f,round(time.time()-T,2),flush=True)
