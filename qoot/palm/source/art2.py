import re,json,math,random
src=open('art.py').read(); src=src[:src.index("def pouch(")]
src=src.replace("json.dump(dict(","0 and json.dump(dict(")
exec(src)
def frond(p,L0=150,n=44,w=.085,lean=(62,24),seed=1,stem=7):
    """date-palm frond on a cubic bezier p; slim pointed leaflets both sides"""
    r=random.Random(seed); B=lambda t:[sum(c*q[i] for c,q in zip(((1-t)**3,3*t*(1-t)**2,3*t*t*(1-t),t**3),p)) for i in(0,1)]
    d=''
    def at(t):
        a,b=B(max(0,t-.004)),B(min(1,t+.004)); return B(t),math.atan2(b[1]-a[1],b[0]-a[0])
    for i in range(n):
        t=.13+.87*i/(n-1); (x,y),a=at(t); L=L0*(math.sin(math.pi*min(1,(t-.02)*.90+.06))**.55)*(1-.35*t)*r.uniform(.93,1.05)
        for s in(-1,1):
            an=a+s*math.radians(lean[0]+(lean[1]-lean[0])*t+r.uniform(-3,3)); droop=s*.16*L
            ex,ey=x+L*math.cos(an),y+L*math.sin(an); nx,ny=-math.sin(an),math.cos(an); mx,my=x+L*.45*math.cos(an)-nx*droop*.45,y+L*.45*math.sin(an)-ny*droop*.45; W=L*w*.9+1.2
            d+=f'M{x:.1f} {y:.1f}Q{mx+nx*W:.1f} {my+ny*W:.1f} {ex:.1f} {ey:.1f}Q{mx-nx*W:.1f} {my-ny*W:.1f} {x:.1f} {y:.1f}Z'
    l=[];q=[]
    for i in range(41):
        (x,y),a=at(i/40); k=stem*(1-i/40)+.8; l.append((x-math.sin(a)*k/2,y+math.cos(a)*k/2)); q.append((x+math.sin(a)*k/2,y-math.cos(a)*k/2))
    d+='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in l+q[::-1])+'Z'
    return d
def sweep(x0,y0,R,angs,flip=1,seed=3,leaf=.21,dens=42,droop=.34):
    """long fronds leaving one corner, each arching over and drooping at the tip like a real date palm"""
    d=''
    for i,(deg,l) in enumerate(angs):
        a=math.radians(deg); r=R*l; f=lambda x,y:(x0+flip*x,y0-y)
        c,s_=math.cos(a),math.sin(a); g=droop*r*(c*.9+.25)
        p=[f(0,0),f(r*.38*c*.8,r*.40*s_+g*.25),f(r*.80*c,r*.82*s_+g*.18),f(r*c+g*.25,r*s_-g*.75)]
        d+=frond(p,R*leaf*l**.5,dens,seed=seed+i,stem=R*.010)
    return d
BIG=[(76,1.0),(54,1.08),(31,1.02),(10,.86)]; SM=[(72,.62),(44,.60)]
def garden(W,H,R):
    return P(sweep(-.03*W,H*1.02,R,BIG))+P(sweep(1.04*W,H*1.03,R,SM,flip=-1,seed=30,leaf=.17,dens=34))
def P(d,c='FOIL',tr=''): return f'<path d="{d}" fill="{c}" {tr}/>'
E,M,G,C='#2a160e','#5f3219','#c49a55','#f0e0c0'
gold=dict(foil='#c79a4b',ink=C); brown=dict(foil=E,ink=E)
def pouch(name,ground,m,fl,sub):
    b=wm(500,400,520,'FOIL')+tx(500,618,42,'FOIL',TAG,600)
    b+=garden(1000,1500,700)
    b+=tx(500,716,46,'INK',fl,600)+tx(500,764,33,'INK',sub)
    out(name,1000,1500,ground,b,m)
pouch('q1',E,gold,'شوكولاتة داكنة','تمر محشي باللوز')
pouch('q2',M,gold,'شوكولاتة بالحليب','تمر محشي بالبندق')
pouch('q3',G,brown,'شوكولاتة وفستق','تمر محشي بالفستق')
out('qlid',2400,1800,E,wm(1200,560,900,'FOIL')+tx(1200,935,72,'FOIL',TAG,600)+garden(2400,1800,1080),gold)
out('qslv',1800,640,G,wm(900,250,560,'FOIL')+tx(900,500,50,'FOIL',TAG,600)+P(frond([(-60,720),(80,460),(220,260),(470,90)],150,36,seed=4))+P(frond([(-80,560),(40,300),(120,150),(260,-20)],130,30,seed=6))+P(frond([(1860,720),(1720,460),(1580,260),(1330,90)],150,36,seed=5))+P(frond([(1880,560),(1760,300),(1680,150),(1540,-20)],130,30,seed=7)),brown)
out('qbag',1400,1700,E,wm(700,520,760,'FOIL')+tx(700,832,60,'FOIL',TAG,600)+garden(1400,1700,860),gold)
def flow(name,ground,m,fl):
    b=wm(500,212,340,'FOIL')+tx(500,366,33,'INK',fl,600)
    for s in(1,-1):
        X=lambda x:500-s*(500-x)
        b+=P(frond([(X(70),430),(X(120),330),(X(170),240),(X(262),140)],88,26,seed=4+s))+P(frond([(X(60),330),(X(90),220),(X(130),130),(X(205),40)],80,24,seed=8+s))+P(frond([(X(80),480),(X(170),420),(X(240),370),(X(318),330)],74,22,seed=12+s))
    out(name,1000,460,ground,b,m)
flow('w1',E,gold,'شوكولاتة داكنة'); flow('w2',M,gold,'شوكولاتة بالحليب'); flow('w3',G,brown,'شوكولاتة وفستق')
cres=Point(450,985).buffer(215,128).difference(Point(515,950).buffer(182,128)).buffer(-3).buffer(3)
out('k1',900,1700,E,wm(450,470,540,'FOIL')+tx(450,690,46,'FOIL',TAG,600)+P(path(cres))+tx(520,975,64,'FOIL','رمضان',600)+tx(520,1045,64,'FOIL','كريم',600)+garden(900,1700,560),gold)
out('k2',900,1700,G,wm(450,500,580,'FOIL')+tx(450,740,50,'FOIL',TAG,600)+tx(450,802,34,'FOIL','مغلّف حبة حبة')+garden(900,1700,820),brown)
json.dump(jobs,open('jobs.json','w'))
