from lib import *
A=[];M={}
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
