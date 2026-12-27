from lib import *
import os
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
wallset(0,'#C9DCF8',NB,'#EAF1FC');wallset(1,'#D6E4FA',NL,'#F2F6FD')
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
# ---------- set 1 : ten phones
X1=SETX[1]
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
CUTS=[(1.72,0,1)]
def camx(t):
    x=SETX[0]
    for tc,a,b in CUTS:
        k=P(t,tc,tc+.34)
        if k>0:x=lp(SETX[a],SETX[b],io(k))
    return x
def frame(t):
    x=camx(t);push=.45*P(t,0,1.8) if x<6 else .5*P(t,1.9,6.5)
    sh=.05*kick(t,tN,9,9)
    co.location=(x+sh,-15.2+push,3.28+sh*.6);rig.location=(x,0,0)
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
def bake(f0,f1):
    for f in range(f0-1,f1+2):
        frame(f/FPS);bpy.context.view_layer.update()
        for o in A:
            o.keyframe_insert('location',frame=f);o.keyframe_insert('rotation_euler',frame=f);o.keyframe_insert('scale',frame=f)
        for s in M.values():s.keyframe_insert('default_value',frame=f)
        for q in cab.data.splines[0].points:q.keyframe_insert('co',frame=f)
def setup(w,h,spp):
    sc.render.engine='CYCLES';c=sc.cycles;c.device='CPU';c.samples=spp;c.use_adaptive_sampling=True;c.adaptive_threshold=.05
    c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=4;c.diffuse_bounces=2;c.glossy_bounces=2;c.transmission_bounces=0;c.caustics_reflective=False;c.caustics_refractive=False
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
        T=time.time();sc.frame_set(f);sc.render.filepath=HERE+f'/fr/{f:04d}.jpg';bpy.ops.render.render(write_still=True);print('F',f,round(time.time()-T,2),flush=True)
