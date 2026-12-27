from lib import *
def lens(p,x,z,r,ring,y=-.0,glass='#0A0B16'):
    g=empty(p,(x,y,z));cyl(r,.09,ring,g,(0,-.03,0),bev=.02,n=64);cyl(r*.9,.05,mat('#050507',.15,coat=1),g,(0,-.058,0),bev=.01,n=64)
    cyl(r*.62,.02,mat('#15161f',.2,.6),g,(0,-.082,0),bev=.004,n=48);cyl(r*.5,.02,mat(glass,.06,coat=1),g,(0,-.09,0),bev=.004,n=48)
    ball(r*.26,mat('#28306e',.05,coat=1),g,(0,-.09,0),(1,.4,1));ball(r*.07,mat('#FFFFFF',.2,emit=1.2),g,(-r*.17,-.105,r*.2),(1,.4,1));return g
def iphone18(p=None,body='#6E343C',frame='#8A4650',scr=None):
    """back faces -y"""
    g=empty(p);b=mat(body,.42,.35,coat=.15);f=mat(frame,.28,.75);dk=mat(body,.5,.2)
    box(1.55,3.25,.17,f,g,r=.05,round2=.27);box(1.50,3.20,.02,b,g,(0,-.082,0),r=.008,round2=.25)
    box(1.44,.84,.075,b,g,(0,-.105,1.14),r=.032,round2=.24,seg=6)
    box(1.36,2.2,.02,mat(body,.62,.1),g,(0,-.088,-.45),r=.006,round2=.2)
    for x,z in((-.50,1.33),(-.50,.95),(-.13,1.14)):lens(g,x,z,.175,f,-.14)
    cyl(.062,.02,mat('#FFF6E0',.3,emit=.5),g,(.5,-.146,1.33),n=32);cyl(.062,.02,mat('#050507',.15,coat=1),g,(.5,-.146,.95),n=32);cyl(.012,.01,blk0,g,(.5,-.145,1.14),bev=0,n=12)
    svg(APPLE,.31,mat(frame,.18,.85),g,(.02,-.1,-.32),depth=.004,bev=.001)
    for z,h in((.62,.2),(.22,.34)):box(.03,h,.07,f,g,(-.785,0,z),r=.01)
    box(.03,.42,.07,f,g,(.785,0,.45),r=.01)
    q=empty(g);q.rotation_euler=(0,0,math.pi);box(1.51,3.21,.02,mat('#050507',.1,coat=1),q,(0,-.083,0),r=.006,round2=.25)
    if scr:plane(1.44,3.14,scr,q,(0,-.0945,0),rc=.215);box(.36,.1,.008,mat('#000000',.2),q,(0,-.097,1.42),r=.002,round2=.048)
    return g
SAMS=path_d('logo/samsung.svg')[0]
def s26(p=None,body='#7E7AB0',frame='#9491C2',scr=None,pen=False):
    g=empty(p);b=mat(body,.38,.35,coat=.15);f=mat(frame,.25,.8)
    box(1.55,3.25,.16,f,g,r=.035,round2=.17);box(1.51,3.21,.02,b,g,(0,-.077,0),r=.008,round2=.155)
    box(.43,1.22,.05,b,g,(-.50,-.095,.90),r=.02,round2=.205,seg=5)
    for z in(1.29,.90,.51):lens(g,-.50,z,.165,f,-.115)
    for z in(1.31,.93):lens(g,-.13,z,.092,f,-.082)
    cyl(.036,.015,mat('#FFF3D6',.3,emit=.5),g,(-.13,-.09,1.12),n=24)
    svg(SAMS,.5,mat(body,.15,.7),g,(0,-.089,-1.0),depth=.003,bev=.001)
    q=empty(g);q.rotation_euler=(0,0,math.pi);box(1.52,3.22,.02,mat('#050507',.1,coat=1),q,(0,-.077,0),r=.005,round2=.16)
    if scr:plane(1.47,3.17,scr,q,(0,-.0885,0),rc=.13);cyl(.035,.006,mat('#000000',.15),q,(0,-.091,1.46),bev=.001,n=24)
    if pen:
        t=empty(p);cyl(.045,2.2,mat('#4A5054',.5),t,(0,0,0),'z',.01,24);cyl(.045,.22,mat('#3a3f43',.4),t,(0,0,-1.2),'z',.0,24,None).scale=(1,1,1);cyl(.05,.1,f,t,(0,0,1.16),'z',.02,24);return g,t
    return g
blk0=mat('#050507',.3)
