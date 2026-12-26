import math,random,struct,wave
import json,sys
n=NM=sys.argv[1];D=float(open(n+".dur").read().split()[0]);W=[x["s"] for x in json.load(open(n+"/words.json"))]
SR=44100;N=int(SR*D);m=[0.0]*N;random.seed(4)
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
def bell(t,fs=(784,988,1319)):
    for i,q in enumerate(fs):pluck(t+i*.07,q,.13)
def save(f):
    global m
    pk=max(map(abs,m));w=wave.open(f,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR)
    w.writeframes(b''.join(struct.pack('<h',int(32767*.8*v/pk*min(1,(N-i)/SR/.5))) for i,v in enumerate(m)))
S,HOOK={'slow':([6,9,14,18,23,28,30,33],2.8),'health':([3,6,9,11,14,20,24],1.8),'wa':([4,6,9,10,15,19,21],2.2)}[n]
for i in S:whoosh(W[i]-.25,.14)
if n=='slow':
    add(.05,1.3,lambda x:sin(260*x+190*x*x)*min(1,x*8)*max(0,1-x/1.3),.09);thud(1.45)
    for i in range(4):pop(W[11]+.25+i*.3)
    thud(W[17]);pop(W[20]);bell(W[22]+.5)
    add(W[26],1,lambda x:sin(420*x-130*x*x)*math.exp(-1.6*x),.12);thud(W[28]);pop(W[29]);thud(W[31]+.1);pop(W[32]);bell(W[33]+.6,(523,659,784,1047))
if n=='health':
    pop(.05)
    for i in range(10):hat(W[3]+i*.09,.1)
    pop(W[7]+.35);pop(W[10]+.2);bell(W[13]);pop(W[17]);thud(W[21]);whoosh(W[23]-.05,.25);bell(W[23]+.4)
    for i in range(3):pop(W[25]+.18+i*.19)
    bell(W[26]+.5,(523,659,784,1047))
if n=='wa':
    pop(.05)
    for i in range(6):hat(.78+i*.11,.14)
    thud(W[2]);whoosh(W[5]-.1,.25);thud(W[5]+.4);whoosh(W[7],.25);bell(W[9]);pop(W[14]);bell(W[14]+.25)
    bell(W[18],(1047,1319,1568));whoosh(W[19]+.1,.2);thud(W[20]);pop(W[21]);bell(W[22]+.4,(523,659,784,1047))
save(n+'_fx.wav')
m=[0.0]*N
b=60/104
ch=[[220,261.63,329.63,440],[174.61,220,261.63,349.23],[261.63,329.63,392,523.25],[196,246.94,293.66,392]]
t=HOOK;n=0
while t<D-1:
    c=ch[(n//8)%4]
    if n%2==0:pluck(t,c[[0,2,1,3][(n//2)%4]]*2,.09)
    elif n%4==3:pluck(t,c[2]*2,.05)
    if n%4==0:kick(t)
    if n%8==0:add(t,b*3.8,lambda x,c=c:sin(c[0]/2*x)*min(1,x*30)*math.exp(-.8*x),.13)
    if n%2:hat(t)
    n+=1;t+=b/2
save(NM+'_mus.wav')
