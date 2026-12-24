import math,random,struct,wave
SR=44100;D=24.933;N=int(SR*D);m=[0.0]*N;random.seed(4)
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
W=[0.0, 0.291, 0.764, 1.527, 1.673, 2.436, 2.727, 3.127, 4.073, 4.655, 4.8, 5.164, 6.036, 6.364, 7.055, 7.709, 8.618, 8.945, 9.673, 9.964, 10.909, 11.309, 12.073, 12.655, 13.236, 13.382, 14.036, 14.618, 15.127, 15.782, 16.145, 17.018, 17.236, 17.455, 18.182, 18.945, 19.345, 19.709, 20.364, 20.655, 21.429, 22.333, 22.681, 23.168, 23.655]
for i in [5, 12, 18, 22, 29, 34, 40]:whoosh(W[i]-.25,.14)
pop(W[34]);whoosh(W[35],.2)
for i,q in enumerate((523,659,784,1047)):pluck(24.000999999999998+i*.08,q,.12)
for x in(.5,1.15,1.75):whoosh(x,.16);pop(x,.12)
pop(W[6]);thud(W[11]);add(W[11],.5,lambda x:sin(420*x-330*x*x)*math.exp(-5*x),.2)
for i in range(3):pop(W[13]+i*.12,.14)
for i,q in enumerate((1568,2093,2637)):pluck(W[15]+i*.05,q,.07)
pop(W[19]+.1);whoosh(W[20],.2);pop(W[21])
for i in range(12):pop(W[23]+i*.23,.06)
add(W[28],.4,lambda x:sin(300*x-200*x*x)*math.exp(-6*x),.16)
thud(W[33]);pop(W[33]+.1)
pk=max(map(abs,m));w=wave.open('apps_fx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR)
w.writeframes(b''.join(struct.pack('<h',int(32767*.8*v/pk*min(1,(N-i)/SR/.5))) for i,v in enumerate(m)))
