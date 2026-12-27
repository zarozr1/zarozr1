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
    lg=anim(empty(None,(X,.95,5.1)));svg(APPLE,1.15,mat(AB,.25,coat=.6),lg,(0,0,0),depth=.2,bev=.02)
    halo=mat('#FFFFFF',.4,name='halo');M['halo']=emat(halo)
    cyl(1.05,.35,mat('#FFFFFF',.35,coat=.4),None,(X,0,.17),'z',.05,64)
    scr=simg('ip','ipscr');ip=anim(empty(None,(X,0,2.3)));iphone(ip,scr)
    keys=[]
    for r in range(4):
        for c in range(3):
            k=anim(empty(None));box(.48,.24,.09,bl2,k,r=.03,round2=.07);text('123456789*0#'[r*3+c],.17,wh,k,(0,-.047,0),w=700,depth=.006,bev=0)
            keys.append((k,(X+(c-1)*.55,-.18,1.62-r*.3),((c-1)*2.4+random.uniform(-.5,.5),-2.2-random.random(),2.6+random.uniform(0,1.6)),random.uniform(-9,9)))
    tiles=[]
    pos=[(-1.62,3.9),(1.6,4.0),(-1.75,2.85),(1.72,2.95),(-1.6,1.8),(1.7,1.9),(-.95,4.35),(.98,4.4)]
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
        m.pose(x=X-1.35+d+.04*math.sin(t*11),y=-1.05,z=0,sc=.8,ry=.2+.03*math.sin(t*11),rz=.55,look=(.9,.3),arm=(.3,.15),armf=(0,0),smile=-.7,walk=t*15,wamp=.6,door=-60,blink=0)
        u=P(t,tz-.12,tz+.5);ip.location=(X+lp(-4.6,5.2,u*u*(3-2*u)*.6+u*.4),-1.75,1.55+.1*math.sin(u*9));ip.rotation_euler=(0,.18,.12)
        for i,l in enumerate(lines):l.location.x=ip.location.x-1.6-.35*(i%2);l.location.z=.75+i*.5
    return pose
def set4():
    X=SETX[4];wallset(4,'#D6E4FA',NL,'#F2F6FD')
    for i in range(1,5):
        z=i*.92;box(4.0,.035,.05,mat('#8FB0E6',.5),None,(X+.1,1.35,z),r=.01);text(f'{i*10}%',.24,bl,None,(X-1.95,1.3,z+.17),w=700,depth=.02,bev=0)
    colm=anim(empty(None,(X+.15,-.1,3.68)));box(2.0,4.4,1.1,bl2,colm,(0,0,-2.2),r=.1);svg(NOKIA,1.55,wh,colm,(0,-.57,-1.12),depth=.05,bev=.006)
    nums={n:anim(text(f'{n}%',.86,wh,colm,(0,-.57,-.52),depth=.07,bev=.01)) for n in range(15,41)}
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
    text('$7 BILLION',.46,blk,tag,(0,-.07,-.95),depth=.04,bev=.004)
    m=Mascot(X);tS=wt('sold');tM=wt('microsoft');t7=wt('seven')
    def pose(t):
        sg.scale=(1+.06*kick(t,tM,5,7),)*3
        for i,o in enumerate(win):
            u=t-tM-.02-i*.07;M['w'+str(i)].default_value=.0 if u<0 else .25+.8*math.exp(-6*u);o.scale=(1+(.1*math.exp(-6*u)*math.sin(20*u) if u>0 else 0),)*3;o.location.y=-.12*math.exp(-7*u)*(u>0)
        u=P(t,tM-.5,tM);e=ss(u);mx=X-.95
        a=(mx,-1.45,1.95+.05*math.sin(t*8));b=(X,.55,2.35)
        nk.location=(lp(a[0],b[0],e),lp(a[1],b[1],e),lp(a[2],b[2],e)+.9*math.sin(math.pi*u));nk.rotation_euler=(0,-2*math.pi*io(u),0);nk.scale=(1+.12*kick(t,tM,4,8),)*3
        q=spr(t-t7+.05,1.5,4.5);tag.location=(X,-.45,lp(8.2,2.25,q));tag.rotation_euler=(0,.18*kick(t,t7,1.6,2.6),0)
        up=1.45*(1-P(t,tM-.45,tM-.2))
        hp=abs(math.sin((t-t7)*7))*.25 if t7<t<t7+1.0 else 0
        m.pose(x=mx+.0+lp(0,.0,0),y=-1.45,z=hp,sc=.74,sq=.18*math.sin(math.pi*P(t,tM-.62,tM-.42)),rz=.15,look=(.5,.95),arm=(up+.4*(1-up/1.45),up+.7*(1-up/1.45)+.2*math.sin(t*7)*(up<.1)),smile=1,blink=1 if 23.9<t<24 or 20.7<t<20.8 else 0)
    return pose
def set6():
    X=SETX[6];wallset(6,'#F1F1F2','#737373','#FFFFFF')
    for i,c in enumerate(MS):box(1.25,.16,.14,mat(c,.4),None,(X-1.89+i*1.26,1.3,5.6),r=.03)
    pp=anim(empty(None,(X,.5,3.05)));box(3.95,4.75,.18,mat('#5E5E5E',.45,coat=.3),pp,(0,.12,0),r=.05,round2=.14);box(1.3,.34,.22,chm,pp,(0,-.02,2.3),r=.06,round2=.1)
    pm=simg('paper','paper',.8);plane(3.6,4.26,pm,pp,(0,-.0,-.08))
    st=anim(empty(pp,(.05,-.06,-.95)));red=mat(MS[0],.5,emit=.35)
    f=empty(st);f.rotation_euler=(0,-.16,0)
    for z in(-.42,.42):box(3.2,.07,.03,red,f,(0,0,z),r=.005)
    for x in(-1.57,1.57):box(.07,.9,.03,red,f,(x,0,0),r=.005)
    text('WRITTEN OFF',.46,red,f,(0,0,0),depth=.02,bev=0)
    stp=anim(empty(None));box(3.3,1.0,.3,mat('#3A3A3C',.4,coat=.4),stp,(0,0,0),r=.05);cyl(.2,.9,ye,stp,(0,-.55,0),'y',.06);ball(.38,ye,stp,(0,-1.05,0))
    strike=anim(empty(pp,(-1.32,-.03,-.42)));box(2.35,.13,.04,red,strike,(1.175,0,0),r=.02)
    m=Mascot(X);tw=wt('written')+.1;to=wt('off')
    def pose(t):
        h=t>=tw;d=P(t,tw-.28,tw);u=P(t,tw+.12,tw+.5)
        y=lp(-3.2,.18,d**3) if t<tw+.12 else lp(.18,-4.5,io(u));zz=lp(3.6,2.1,ss(d)) if t<tw+.12 else lp(2.1,5.5,io(u))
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
        q=back(P(t,tT,tT+.3),1.5) if t>tT else 0;cm.location=(X,-1.9,1.08+.03*math.sin(t*3));cm.scale=(max(0,q)*(1+.05*kick(t,tc,3,6)),)*3
        # mascot jumps up to sit behind the comment bar
        m.pose(x=X+lp(0,1.15,ss(P(t,tT-.25,tT+.05))),y=lp(-1.5,-1.2,P(t,tT-.2,tT)),z=.9*math.sin(math.pi*P(t,tT-.28,tT+.1))*.6+lp(0,1.18,ss(P(t,tT-.2,tT+.05))),sc=.66,rz=.12*math.sin(t*2),look=(lp(.1,-.5,P(t,tT,tT+.2)),lp(.9,-.9,P(t,tT+.1,tT+.3))),arm=(.4+.2*math.sin(t*5),1.0+.45*math.sin(t*11)),smile=1.15,blink=1 if 28.9<t<28.98 or 31.3<t<31.38 else 0,sq=.15*kick(t,tT+.1,3,8))
    return pose
