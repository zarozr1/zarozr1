import math,random,struct,wave
SR=44100;D=23.633;N=int(SR*D);m=[0.0]*N;random.seed(4)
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
W=[0.0, 0.291, 0.873, 1.309, 2.255, 2.618, 2.982, 3.127, 3.927, 4.461, 5.382, 5.673, 5.818, 6.182, 6.909, 7.418, 8.327, 9.2, 9.673, 9.927, 10.982, 11.2, 11.927, 12.182, 12.545, 12.909, 13.673, 13.964, 14.364, 14.618, 15.273, 15.564, 15.927, 16.145, 17.091, 17.855, 18.255, 18.618, 19.091, 19.455, 20.12, 21.024, 21.372, 21.859, 22.346]
for i in [4, 10, 16, 20, 22, 26, 30, 34, 40]:whoosh(W[i]-.25,.14)
pop(W[34]);whoosh(W[35],.2)
for i,q in enumerate((523,659,784,1047)):pluck(22.692+i*.08,q,.12)
for i in range(3):whoosh(.2+i*.5,.12)
pop(W[5]);whoosh(W[8],.25);thud(W[9])
pop(W[12]);pop(W[14]);add(W[14],1.1,lambda x:sin(300*x+220*x*x)*min(1,x*8)*max(0,1-x/1.1),.09);thud(W[15])
add(W[17],1.5,lambda x:sin(420*x-110*x*x)*math.exp(-1.6*x),.12)
for i,q in enumerate((784,988,1319)):pluck(W[21]+i*.07,q,.13)
pop(W[23]+.15);thud(W[23]+.15);whoosh(W[27],.25);thud(W[32]+.2);pop(W[33]+.1)
pk=max(map(abs,m));w=wave.open('heat_fx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR)
w.writeframes(b''.join(struct.pack('<h',int(32767*.8*v/pk*min(1,(N-i)/SR/.5))) for i,v in enumerate(m)))
