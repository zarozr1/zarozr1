import numpy as np, math, json
from shapely.geometry import Polygon, MultiPoint, Point
from shapely.ops import unary_union
from shapely import affinity
def bez(p,n=60):
    out=[];
    cur=np.array(p[0],float)
    for s in p[1:]:
        s=np.array(s,float).reshape(-1,2)
        if len(s)==1: t=np.linspace(0,1,40)[:,None]; out+=list(cur+(s[0]-cur)*t)
        else:
            t=np.linspace(0,1,n)[:,None]; a,b,c=s
            out+=list((1-t)**3*cur+3*(1-t)**2*t*a+3*(1-t)*t*t*b+t**3*c)
        cur=s[-1]
    return np.array(out)
def nib(w,h,ang,r):
    b=Polygon([(-w/2+r,-h/2+r),(w/2-r,-h/2+r),(w/2-r,h/2-r),(-w/2+r,h/2-r)]).buffer(r,16) if min(w,h)>2*r else Point(0,0).buffer(1).buffer(0)
    return affinity.rotate(b,ang,origin=(0,0))
def sweep(pts,n):
    c=np.array(n.exterior.coords); H=[]
    for a,b in zip(pts[:-1],pts[1:]):
        if np.hypot(*(b-a))<1e-6: continue
        H.append(MultiPoint(np.vstack([c+a,c+b])).convex_hull)
    return unary_union(H)
def ring(cx,cy,rx,ry,tilt=0):
    t=np.linspace(0,2*np.pi,160); x=rx*np.cos(t);y=ry*np.sin(t);a=math.radians(tilt)
    return np.c_[cx+x*math.cos(a)-y*math.sin(a),cy+x*math.sin(a)+y*math.cos(a)]
def date(x,y,a,L,W):
    # slightly tapered fruit with a carved crease
    t=np.linspace(0,2*np.pi,160)
    X=L/2*np.cos(t); Y=W/2*np.sin(t)*(1+.10*np.cos(t)); X=np.sign(X)*np.abs(X/(L/2))**.92*(L/2)
    body=Polygon(np.c_[X,Y])
    cr=bez([(-L*.27,W*.02),((-L*.1,-W*.24),(L*.12,-W*.22),(L*.30,-W*.04))])
    parts=[Point(*p).buffer(W*.052*math.sin(math.pi*(i+3)/(len(cr)+5))+.6) for i,p in enumerate(cr)]
    crease=unary_union([unary_union([parts[i],parts[i+1]]).convex_hull for i in range(len(parts)-1)])
    return affinity.translate(affinity.rotate(body.difference(crease),a,origin=(0,0)),x,y)
def path(g):
    gs=[g] if g.geom_type=='Polygon' else list(g.geoms); o=''
    for p in gs:
        for r in [p.exterior,*p.interiors]:
            o+='M'+'L'.join(f'{x:.1f},{y:.1f}' for x,y in r.simplify(.12).coords[:-1])+'Z'
    return o
def build(n,o={}):
    q=ring(846,312,64,66); 
    qs=bez([(910,312),((916,374),(890,412),(822,412)),(640,412)])
    w=ring(604,350,60,60)
    ws=bez([(664,350),((670,450),(606,520),(474,532))])
    ta=bez([(414,238),((452,330),(432,412),(330,412)),(182,412),((86,412),(44,344),(78,250))])
    L=unary_union([sweep(p,n) for p in (q,qs,w,ws,ta)])
    ta_=sweep(ta,n)
    D=[date(802,176,-28,92,56),date(896,176,-28,92,56),date(202,288,-28,104,63),date(306,288,-28,104,63)]
    return L,ta_,D
def enib(w,h,a): return affinity.rotate(affinity.scale(Point(0,0).buffer(1,64),w/2,h/2),a,origin=(0,0))
def cut(shape,x,y,ang,side,size=70):
    # slice a terminal flat: remove half-plane near (x,y)
    b=affinity.translate(Polygon([(-size,-size*1),(size,-size),(size,0),(-size,0)]),x,y)
    b=affinity.rotate(b,ang,origin=(x,y)); return shape.difference(b)
def final():
    n=enib(62,38,66)
    q=ring(842,300,70,66,-10)
    qs=bez([(911,292),((922,372),(892,412),(822,412)),(640,412)])
    w=ring(588,346,65,62,-10)
    ws=bez([(652,340),((664,450),(590,528),(440,536))])
    ta=bez([(404,212),((450,318),(432,412),(318,412)),(176,412),((66,412),(22,330),(62,220))])
    tas=sweep(ta,n)
    tas=cut(tas,407,222,-14,0); tas=cut(tas,60,232,14,0)
    waw=unary_union([sweep(w,n),sweep(ws,n)]); waw=cut(waw,452,536,-72,0,45)
    L=unary_union([sweep(q,n),sweep(qs,n),waw,tas]).buffer(-3).buffer(6).buffer(-3)
    D=[date(790,170,-30,104,62),date(894,170,-30,104,62),date(186,276,-30,124,76),date(306,276,-30,124,76)]
    return L,tas.buffer(-3).buffer(6).buffer(-3),D
def date(x,y,a,L,W):
    t=np.linspace(0,2*np.pi,200)
    X=L/2*np.sign(np.cos(t))*np.abs(np.cos(t))**.88; Y=W/2*np.sin(t)*(1-.06*np.cos(t))
    b=Polygon(np.c_[X,Y])
    k=L*.335                       # calyx gap
    arc=bez([(k+W*.10,-W*.6),((k-W*.10,-W*.25),(k-W*.10,W*.25),(k+W*.10,W*.6))])
    from shapely.geometry import LineString
    b=b.difference(LineString(arc).buffer(W*.05))
    def wr(p,w):
        c=bez(p); d=[Point(*q).buffer(W*w*math.sin(math.pi*(i+2)/(len(c)+3))+.4) for i,q in enumerate(c)]
        return unary_union([unary_union([d[i],d[i+1]]).convex_hull for i in range(len(d)-1)])
    b=b.difference(wr([(-L*.36,-W*.03),((-L*.24,-W*.25),(L*.02,-W*.27),(L*.2,-W*.2))],.05))
    b=b.difference(wr([(-L*.2,W*.2),((-L*.08,W*.1),(L*.06,W*.12),(L*.2,W*.2))],.035))
    return affinity.translate(affinity.rotate(b,a,origin=(0,0)),x,y)
_f=final
def final():
    L,T,_=_f()
    return L,T,[date(782,158,-32,122,60),date(886,158,-32,122,60),date(182,274,-32,142,70),date(300,274,-32,142,70)]
