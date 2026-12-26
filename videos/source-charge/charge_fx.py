import math,random,struct,wave
SR=44100;D=19.6;N=int(SR*D);m=[0.0]*N;random.seed(4)
def add(t,d,f,v):
    i0=int(t*SR)
    for i in range(int(d*SR)):
        if 0<=i0+i<N:m[i0+i]+=v*f(i/SR)
sin=lambda x:math.sin(2*math.pi*x)
def pluck(t,f,v=.1):add(t,.5,lambda x:(sin(f*x)+.35*sin(2*f*x)+.12*sin(4*f*x))*math.exp(-8*x)*min(1,x*300),v)
def kick(t,v=.3):add(t,.2,lambda x:sin(48*x+3.2*(1-math.exp(-28*x)))*math.exp(-17*x),v)
def hat(t,v=.03):add(t,.05,lambda x:random.uniform(-1,1)*math.exp(-90*x),v)
def pop(t,v=.2):add(t,.12,lambda x:sin(380*x+1600*x*x)*math.exp(-26*x)*min(1,x*500),v)
def whoosh(t,v=.1):
    st=[0]
    def f(x):
        a=.04+.25*math.sin(math.pi*x/.4);st[0]+=a*(random.uniform(-1,1)-st[0]);return st[0]*math.sin(math.pi*x/.4)
    add(t,.4,f,v*2.4)
def thud(t):kick(t,.6);add(t,.15,lambda x:random.uniform(-1,1)*math.exp(-45*x),.12)
W=[0, 0.4, 0.8, 1.4, 1.6, 2.08, 3.04, 3.88, 4.12, 4.6, 5.44, 6.24, 6.96, 7.52, 7.92, 8.8, 9.12, 9.56, 10.4, 10.64, 10.96, 11.92, 12.72, 13.36, 14.12, 14.453, 15.6, 16.72, 16.96, 17.52, 18.08]
for i in (6,21,24,26):whoosh(W[i]-.25,.14)
for i in range(6):pop(.1+i*.17,.09)
thud(1.15);add(1.2,.7,lambda x:sin(420*x-200*x*x)*math.exp(-3*x),.14)
pop(W[8])
for n in range(8):whoosh(5.45+n*.35,.07);pop(5.5+n*.35+.6,.13)
pop(W[17]);pop(W[20]+.45)
add(W[22],.9,lambda x:sin(520*x-190*x*x)*min(1,x*8)*math.exp(-1.8*x),.13)
for i,q in enumerate((523,659,784)):pluck(W[25]+i*.07,q,.13)
for i,q in enumerate((523,659,784,1047)):pluck(18.4+i*.08,q,.12)
pk=max(map(abs,m));w=wave.open('charge_fx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR)
w.writeframes(b''.join(struct.pack('<h',int(32767*.8*v/pk*min(1,(N-i)/SR/.5))) for i,v in enumerate(m)))
