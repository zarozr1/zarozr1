from nib import bez,ring,path
import numpy as np, math
from shapely.geometry import Polygon,Point,LineString,box
from shapely.ops import unary_union as U
from shapely import affinity as AF
def rnd(g,a,b=None):
    b=a if b is None else b
    return g.buffer(-a,32).buffer(a+b,32).buffer(-b,32)
# ---- A block: interlocking slab letters
def A():
    S=104;g=20;dot=92
    slot=2*dot+3*g; wt=slot+2*S; top=-112
    ta=box(0,top,wt,300).difference(box(S,top-1,S+slot,300-S))
    # big soft outer corners at the bowl
    ta=ta.intersection(rnd(box(0,top-400,wt,300),130,0))
    ta=rnd(ta,10,46)
    ty=300-S-g-dot
    td=[rnd(box(S+g+i*(dot+g),ty,S+g+i*(dot+g)+dot,ty+dot),16,0) for i in(0,1)]
    x=wt+g; ww=238
    def head(x): return rnd(box(x,0,x+ww,300),0.1,0).intersection(rnd(box(x,0,x+ww,700),112,0))
    waw=head(x); q=head(x+ww+g).union(box(x+ww-60,300-S,x+ww+g+130,300))
    q=q.intersection(rnd(box(x-900,-300,x+2*ww+g,300),96,0))
    hole=lambda x: AF.scale(Point(x+ww/2,118).buffer(1,48),42,30)
    tail=box(0,300+g,x+ww,300+g+S)
    tail=tail.intersection(rnd(box(-600,-400,x+ww,300+g+S),118,0)).difference(Polygon([(-1,300+g-1),(70,300+g-1),(-1,300+g+S+1)]))
    conn=box(x+ww-S-10,250,x+ww,300+g+30)
    W=U([waw,q,tail,conn]); W=rnd(W,6,10).difference(U([hole(x),hole(x+ww+g)]))
    qd=[rnd(box(x+ww+g+i*(dot+g)+17,top-2,x+ww+g+i*(dot+g)+dot+17,top+dot-2),16,0) for i in(0,1)]
    return U([ta,W,*td,*qd]), U([ta,*td])
# ---- B sweep: brush calligraphy with a long flourish
def brush(p,w,ang=62,flat=.42):
    n=len(p); H=[]
    c=np.array(AF.rotate(AF.scale(Point(0,0).buffer(1,24),.5,.5*flat),ang,origin=(0,0)).exterior.coords)
    from shapely.geometry import MultiPoint
    for i in range(n-1):
        a,b=w(i/(n-1)),w((i+1)/(n-1)); H.append(MultiPoint(np.vstack([c*a+p[i],c*b+p[i+1]])).convex_hull)
    return U(H)
def rh(x,y,s): return rnd(Polygon([(x-s,y+s*.12),(x-s*.1,y-s*.92),(x+s,y-s*.12),(x+s*.1,y+s*.92)]),5,0)
def B():
    q=brush(ring(870,250,66,58,-24),lambda t:74); qs=brush(bez([(930,232),((960,330),(920,410),(800,410)),(690,408)]),lambda t:74+14*t)
    w=brush(ring(640,338,62,56,-24),lambda t:74)
    ws=brush(bez([(700,322),((742,470),(600,600),(330,606)),((160,610),(20,580),(-70,500))]),lambda t:78+30*math.sin(math.pi*min(1,t*1.25))-74*max(0,t-.55)/.45)
    ta=brush(bez([(470,150),((520,300),(500,430),(330,430)),((150,430),(60,390),(70,236))]),lambda t:46+58*math.sin(math.pi*t)**.8)
    D=[rh(206,236,50),rh(314,216,50),rh(812,84,46),rh(912,64,46)]
    return rnd(U([q,qs,w,ws,ta]),2,3).union(U(D)), U([ta,*D[:2]])
# ---- C lines: triple gold line monogram
def C():
    r=88;P=[]
    P.append(LineString(ring(930,212,r,r))); P.append(LineString(bez([(1018,212),((1018,212),(1018,230),(1018,290)),((1018,370),(990,400),(920,400)),(640,400)])))
    P.append(LineString(ring(690,312,r,r))); P.append(LineString(bez([(778,312),(778,430),((778,540),(700,600),(590,600)),(90,600)])))
    P.append(LineString(bez([(470,120),(470,290),((470,370),(430,400),(360,400)),(200,400),((130,400),(90,370),(90,290)),(90,120)])))
    s=U(P); b=lambda k,c='flat': s.buffer(k,32,cap_style='flat',join_style='round')
    g=U([b(50).difference(b(34)),b(21).difference(b(7))])
    D=[Point(x,y).buffer(38,48).difference(Point(x,y).buffer(22,48)).union(Point(x,y).buffer(10,32)) for x,y in((222,236),(338,236),(880,40),(980,40))]
    return U([g,*D]),None
if __name__=='__main__':
    h=''
    for f in(A,B,C):
        g,_=f(); x0,y0,x1,y1=g.bounds; m=60
        vb=f'{x0-m} {y0-m} {x1-x0+2*m} {y1-y0+2*m}'
        h+=f'<div><svg viewBox="{vb}" style="width:640px;height:420px"><path fill="#d0a350" fill-rule="evenodd" d="{path(g)}"/></svg><svg viewBox="{vb}" style="width:120px;height:80px"><path fill="#d0a350" fill-rule="evenodd" d="{path(g)}"/></svg></div>'
    open('t.html','w').write('<body style="background:#26120b;margin:0;display:flex;flex-wrap:wrap">'+h)
