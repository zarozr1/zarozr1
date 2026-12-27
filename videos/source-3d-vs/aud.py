import numpy as np,json,sys
SR=44100;T=float(sys.argv[1]);N=int(SR*T);sfx=np.zeros((N,2));mus=np.zeros((N,2));rng=np.random.default_rng(3)
W=json.load(open('v/words.json'))
def wt(w,n=0,k='s'):return [x for x in W if x['w'].strip('.,?!').lower()==w][n][k]
def put(b,t,x,v,pan=0):
    i=int(t*SR)
    if i>=N or i<0:return
    x=x[:N-i];b[i:i+len(x),0]+=x*v*(1-max(0,pan));b[i:i+len(x),1]+=x*v*(1+min(0,pan))
tt=lambda d:np.arange(int(SR*d))/SR
def lpf(x,fc):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(X/(1+(f/fc)**4)**.5,len(x))
def bpf(x,a,b):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(X*((f>a)&(f<b)),len(x))
def whoosh(t,v=.35,d=.45):
    x=tt(d);n=rng.standard_normal(len(x));e=np.sin(np.pi*x/d)**2;lo,hi=bpf(n,200,900),bpf(n,900,5000);k=x/d
    put(sfx,t,(lo*(1-k)+hi*k*.8)*e,v)
def pop(t,v=.3,f=420):x=tt(.12);put(sfx,t,np.sin(2*np.pi*(f*x+1500*x*x))*np.exp(-30*x),v)
def thud(t,v=.6):x=tt(.3);put(sfx,t,np.sin(2*np.pi*(55*x+6*(1-np.exp(-30*x))))*np.exp(-14*x)+.2*lpf(rng.standard_normal(len(x)),1500)*np.exp(-40*x),v)
def click(t,v=.3):x=tt(.05);put(sfx,t,bpf(rng.standard_normal(len(x)),1500,7000)*np.exp(-120*x)+.5*np.sin(2*np.pi*1900*x)*np.exp(-150*x),v)
def zap(t,v=.16,d=.35):x=tt(d);put(sfx,t,bpf(np.sign(np.sin(2*np.pi*110*x))*rng.random(len(x)),900,8000)*np.exp(-9*x),v)
def ding(t,f=1047,v=.16):x=tt(.9);put(sfx,t,(np.sin(2*np.pi*f*x)+.4*np.sin(2*np.pi*2*f*x)+.15*np.sin(2*np.pi*3.01*f*x))*np.exp(-6*x),v)
def slide(t,a,b,d,v=.14):x=tt(d);put(sfx,t,np.sin(2*np.pi*(a*x+(b-a)*x*x/2/d))*np.sin(np.pi*x/d)**.5,v)
H=json.load(open('hud.json'));CUTS=[wt('round',i)-.14 for i in range(5)]+[wt('but',1)-.12,wt('galaxy',4)-.24,wt('two',1)-.16]
exec(open('sfx.py').read())
# music: 100bpm marimba + soft kick/hat/bass
B=60/104
def mar(t,m,v):
    f=440*2**((m-69)/12);x=tt(.6);put(mus,t,(np.sin(2*np.pi*f*x)+.25*np.sin(2*np.pi*4*f*x)*np.exp(-25*x))*np.exp(-9*x)*np.minimum(1,x*400),v,rng.uniform(-.35,.35))
def bas(t,m,d,v):f=440*2**((m-69)/12);x=tt(d);put(mus,t,np.tanh(1.5*np.sin(2*np.pi*f*x))*np.exp(-2.5*x)*np.minimum(1,x*200),v)
ch=[(0,[60,64,67,71]),(9,[57,60,64,67]),(5,[53,57,60,64]),(7,[55,59,62,65])]
for b in range(int(T/B/4)+1):
    r,c=ch[b%4]
    for s in range(16):
        t=(b*4+s/4)*B
        if s in(0,3,6,8,11,14):mar(t,c[(s*3+b)%4]+12,.11)
        if s in(2,10):mar(t,c[2]+24,.05)
        if s%4==0:x=tt(.18);put(mus,t,np.sin(2*np.pi*(48*x+3*(1-np.exp(-28*x))))*np.exp(-16*x),.3)
        if s%4==2:x=tt(.05);put(mus,t,bpf(rng.standard_normal(len(x)),6000,14000)*np.exp(-90*x),.07)
        if s in(4,12):x=tt(.15);put(mus,t,bpf(rng.standard_normal(len(x)),900,6000)*np.exp(-30*x),.09)
    for s in(0,6,10):bas((b*4+s/4)*B,36+(r if r<8 else r-12),.35,.16)
exec(open('duck.py').read())
fo=np.clip((T-np.arange(N)/SR)/.4,0,1)[:,None]
import wave
for n,x in(('sfx',sfx),('mus',mus*fo)):
    w=wave.open(f'v/{n}.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes())
