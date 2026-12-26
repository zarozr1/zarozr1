import math,random,struct,wave
SR=44100;D=19.9000;N=int(SR*D);m=[0.0]*N;random.seed(4)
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
W=[0.0, 0.481, 0.778, 1.259, 1.593, 2.074, 2.889, 3.556, 4.222, 5.037, 5.407, 6.037, 6.63, 7.111, 7.778, 8.593, 9.444, 9.741, 10.074, 10.815, 11.222, 11.667, 12.074, 12.704, 13.481, 14.148, 14.444, 15.148, 15.481, 16.37, 17.333, 17.481, 17.963, 18.444]
for i in (6,9,14,19,25,29):whoosh(W[i]-.25,.14)
pop(.15);pop(W[8]);pluck(W[8],784,.13);pluck(W[8]+.08,1047,.13)
for i in (9,11):pop(W[i])
for i in (10,12):pluck(W[i]+.35,988,.12);pluck(W[i]+.42,1319,.12)
pop(W[14],.25);pluck(W[14]+.05,659,.12);pop(W[17]);thud(W[18]+.1)
for i,q in enumerate((1319,1568)):pluck(W[21]+i*.08,q,.12)
pop(W[23])
for i in range(6):pop(W[27]+i*.11,.14)
for i,q in enumerate((523,659,784,1047)):pluck(D-1.2+i*.08,q,.12)
pk=max(map(abs,m));w=wave.open('muse_fx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR)
w.writeframes(b''.join(struct.pack('<h',int(32767*.8*v/pk*min(1,(N-i)/SR/.5))) for i,v in enumerate(m)))
