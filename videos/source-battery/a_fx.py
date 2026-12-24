import math,random,struct,wave
SR=44100;D=30.6;N=int(SR*D);m=[0.0]*N;random.seed(4)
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
W=[0.0, 0.25, 0.786, 1.357, 1.643, 2.036, 2.357, 3.214, 4.071, 4.5, 5.5, 5.953, 6.071, 6.607, 7.321, 7.5, 7.857, 8.5, 8.857, 9.214, 10.25, 10.643, 11.071, 11.214, 12.0, 12.357, 12.964, 13.071, 13.429, 14.071, 14.5, 15.143, 15.643, 16.286, 17.286, 18.286, 19.536, 19.75, 20.714, 21.0, 21.143, 21.5, 22.393, 22.643, 23.5, 24.321, 24.714, 25.179, 25.786, 26.25, 27.049, 27.953, 28.301, 28.788, 29.275]
for i in range(9):pop(.55+2*math.sqrt(i/9),.1)
add(2.63,.6,lambda x:sin(520*x-380*x*x)*math.exp(-4*x),.24)
whoosh(3.45,.22);pop(4.4)
for x in(5.42,8.42,15.05,23.42,27.0):whoosh(x-.2,.16)
pop(W[13]);thud(W[25]+.25);thud(W[28]+.2)
add(W[20]+.15,.3,lambda x:random.uniform(-1,1)*math.exp(-22*x)*(1 if int(x*90)%3==0 else .1),.13)
add(W[30],.5,lambda x:sin(420*x-330*x*x)*math.exp(-5*x),.2)
for i,f in zip((34,35,36),(523,659,784)):pop(W[i]);pluck(W[i],f,.14)
pop(W[38]);pop(W[44]);whoosh(W[45],.2)
for i,f in enumerate((523,659,784,1047)):pluck(29.6+i*.08,f,.12)
pk=max(map(abs,m));w=wave.open('fx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR)
w.writeframes(b''.join(struct.pack('<h',int(32767*.8*v/pk*min(1,(N-i)/SR/.5))) for i,v in enumerate(m)))
