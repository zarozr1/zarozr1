from logos import *
def rnd(g,a,b=None):
    b=a if b is None else b
    return g.buffer(-a,128).buffer(a+b,128).buffer(-b,128)
K=.36   # shared slant: every terminal and dot leans the same way
def para(x,y,w,h):  # leaning block, x = bottom-left
    return rnd(Polygon([(x,y+h),(x+w,y+h),(x+w+K*h,y),(x+K*h,y)]),9,0)
def mark():
    S=106;g=22;dw,dh=84,92
    slot=2*dw+g+K*dh+2*g+6; wt=slot+2*S; B_=300
    # ta: a deep slab bowl; both arms cut on the slant
    o=box(0,-400,wt,B_).intersection(rnd(box(0,-1000,wt,B_),132,0))
    i=box(S,-1000,S+slot,B_-S).intersection(rnd(box(S,-1600,S+slot,B_-S),44,0))
    ta=o.difference(i)
    def cutarm(x): return Polygon([(x-5,-900),(x+S+5,-900),(x+S+5,-(S+5)*K+20),(x-5,0+20+5*K)])
    ta=ta.difference(cutarm(0)).difference(cutarm(wt-S)); ta=rnd(ta,8,0)
    y=B_-S-g-dh; x0=S+g+3
    td=[para(x0+k*(dw+g),y,dw,dh) for k in(0,1)]
    x=wt+g; ww=244
    dome=lambda x: rnd(box(x,0,x+ww,900),116,0).intersection(box(x,-10,x+ww,B_))
    T=B_+g; E=T+S; xr=x+ww
    waw=dome(x)
    full=rnd(box(-900,-900,xr,E),124,0)            # shared big corner where the tail turns
    body=U([box(x,150,xr,B_),box(xr-S,200,xr,E),box(0,T,xr,E)]).intersection(full)
    tail_cut=Polygon([(-5,T-5),(K*S*1.0+K*5,T-5),(-K*5,E+5),(-5,E+5)])
    W=U([waw,body]).difference(tail_cut)
    xq=xr+g; q=U([dome(xq),box(xr-40,B_-S,xq+ww/2,B_)]).intersection(rnd(box(-900,-900,xq+ww,B_),112,0))
    W=U([W,q])
    W=W.intersection(U([box(x+40,-50,3000,900),rnd(box(x,-900,x+900,B_),34,0),box(-50,T-1,3000,900)]))
    # round the slit ends and the hard corners
    W=W.buffer(4,32).buffer(-4,32); W=rnd(W,8,0)
    hole=lambda x: rnd(Polygon([(x+ww/2-52,150),(x+ww/2+32,150),(x+ww/2+52,96),(x+ww/2-32,96)]),12,0)
    W=W.difference(U([hole(x),hole(xq)]))
    qx=xq+(ww-(2*dw+g+K*dh))/2
    qd=[para(qx+k*(dw+g),-g-dh-4,dw,dh) for k in(0,1)]
    return U([ta,W,*td,*qd]), U([ta,*td]), para(-dw/2-K*dh/2,-dh/2,dw,dh)
if __name__=='__main__':
    g,ic,_=mark(); print(g.bounds,ic.bounds,g.geom_type,len(g.geoms))
    h=''
    for q,w in((g,900),(ic,300),(g,170),(g,80),(ic,40)):
        x0,y0,x1,y1=q.bounds; h+=f'<svg viewBox="{x0-30} {y0-30} {x1-x0+60} {y1-y0+60}" width="{w}"><path fill="#d0a350" fill-rule="evenodd" d="{path(q)}"/></svg> '
    open('t.html','w').write('<body style="background:#26120b;margin:20px">'+h)
