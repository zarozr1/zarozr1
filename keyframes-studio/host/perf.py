"""The host's performance: mouth shapes from the letters of each timed word, plus brows, gaze, blinks and head moves on the words."""
import json,re,numpy as np,librosa
V='/home/user/zarozr1/keyframes-studio/';FPS=30;N=967
W=json.load(open(V+'src/videos/ipad-mini/voice.json'))['words'];T=np.arange(N)/FPS
# viseme: open, round, wide, weight
VIS={**dict.fromkeys('اآأىةإ',(62,0,2,1.4)),**dict.fromkeys('و',(24,19,0,1.3)),**dict.fromkeys('ي',(22,0,9,1.2)),**dict.fromkeys('مب',(-14,2,0,.9)),'ف':(4,0,2,.9),
**dict.fromkeys('شج',(20,11,2,.9)),**dict.fromkeys('سصزتطدضنلرثذظ',(19,0,4,.7)),**dict.fromkeys('عحهخغقكء ئؤ',(30,0,0,.7)),'_':(36,0,2,.7)}
LAT={'iPhone':'ايفون','Air':'اير','iPad':'ايباد','mini':'ميني','Apple':'ابل','OLED':'اوليد'}
vow=set('اآأىةإوي')
def letters(w):
  w=' '.join(LAT.get(x,x) for x in re.sub(r'[^\w\s]|[\u064b-\u0652]','',w).split()).replace(' ','');o=''
  if w.startswith('و') and len(w)>3 and w not in('وكمان',):w='و'+w[1:]
  for i,c in enumerate(w):
    o+=c
    if c not in vow and i+1<len(w) and w[i+1] not in vow:o+='_' if i%2==0 or len(w)<4 else ''
  return o
y,sr=librosa.load(V+'public/ipad-mini/voice.mp3',sr=16000,mono=True)
e=librosa.feature.rms(y=y,frame_length=800,hop_length=160)[0];e=np.interp(T,np.arange(len(e))*.01,e);e=np.clip(e/np.percentile(e,92),0,1.15)
hi=400;th=np.arange(int(N/FPS*hi))/hi;M=np.zeros((len(th),3));M[:]=(-6,0,0)
for w in W:
  L=[VIS[c] for c in letters(w['word'])];d=np.array([l[3] for l in L]);c=w['start']-.03+np.r_[0,np.cumsum(d)/d.sum()]*(w['end']-w['start'])
  for l,a,b in zip(L,c,c[1:]):M[(th>=a)&(th<b)]=l[:3]
g=np.exp(-.5*(np.arange(-40,41)/hi/.03)**2);g/=g.sum()   # 30 ms: fast lips, no popping
M=np.stack([np.convolve(M[:,i],g,'same') for i in range(3)],1);M=np.stack([np.interp(T,th,M[:,i]) for i in range(3)],1)
amp=.45+.65*np.sqrt(e);o=np.where(M[:,0]>0,M[:,0]*amp,M[:,0]);woo=M[:,1]*(.6+.5*e);eee=M[:,2]*(.5+.6*e)
def at(w,k=0):return [x for x in W if x['word'].startswith(w)][k]
def bump(t0,t1,a=.14,b=.25):  # eased plateau
  s=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1));return s((T-t0+a)/a)*(1-s((T-t1)/b))
def hit(t,w=.11):return np.exp(-.5*((T-t)/w)**2)
r=np.random.default_rng(5)
def drift(a,seed):return a*sum(np.sin(2*np.pi*T*f+seed*i*2.1)/i for i,f in((1,.19),(2,.43),(3,.71)))
pitch,yaw,roll=drift(1.2,1),drift(3,2),drift(1.6,3);brow=drift(1.2,4);smile=.18+0*T;gx=drift(2.5,5);gy=0*T+1;dx=drift(.006,6)
def span(a,b):return bump(a['start'],b['end'])
# looking up at the product between lines to camera
for a,b,ya in((at('هاد'),at('خط',0),7),(at('وأنحف'),at('من'),-9),(at('iPad'),at('iPad'),8),(at('شاشته'),at('مرة'),-10),(at('أسرع'),at('لحد'),9),(at('نص'),at('البطارية'),-8),(at('بيتحم'),at('بيتحم'),9),(at('قراءة'),at('وألعاب'),-9),(at('ملاحظات'),at('وتوقيع'),9),(at('القلم'),at('القلم'),-7),(at('ستمية'),at('وتسعة'),8)):
  s=span(a,b);yaw+=ya*s;pitch-=5*s;gy+=7*s;gx+=-.6*ya*s;roll+=.25*ya*s
# nods on the words that carry the line
for w in('كامل','وأنحف','iPhone','أخف','لأول','OLED','ستين','ساعة','المي','بالبيت','بالشغل','لحاله','ستمية','وتسعين','فولو','لليش','الجاي'):
  t=at(w)['start'];pitch+=6*hit(t+.1)-2.5*hit(t-.12);brow+=7*hit(t+.08,.16)
# acting
s=span(at('شو'),at('هالخط'));brow+=11*s;roll+=6*s;gy+=5*s;smile-=.15*s
a,b=at('مش')['start'],at('خط')['end'];yaw+=9*np.sin(2*np.pi*(T-a)/.52)*bump(a,b-.25,.08,.2);smile+=.15*bump(a,b)
for w,k in(('كامل',.55),('OLED',.5),('المي',.5),('ساعة',.3),('وتسعين',.25)):
  q=at(w);s=bump(q['start'],q['end']+.15);smile+=k*s;brow+=9*s;gy+=4*s
q=at('وكمان');s=bump(q['start'],q['end']);brow+=14*s;pitch+=4*s;roll-=7*s;smile+=.25*s;gy+=3*s
s=span(at('بس'),at('لحاله'));brow-=17*s;smile-=.5*s;q=at('لحاله');yaw+=6*np.sin(2*np.pi*(T-q['start'])/.5)*bump(q['start'],q['end']-.3,.1,.2)
q=at('والسعر');s=bump(q['start'],q['end']);brow+=13*s;roll+=7*s;smile+=.2*s;yaw-=5*s
s=bump(at('واعمل')['start'],33,.3);smile+=.38*s;brow+=3*s;s=bump(at('الجاي')['end'],34,.12);smile+=.25*s
# blinks, never on a hit
bl=0*T;t=1.24
while t<32:
  bl+=np.clip(1-np.abs(T-t)/.1,0,1)**.7;t+=r.choice([.0,.0,.28])*(r.random()<.15)+r.uniform(1.7,3.4)
q=at('فولو')['end']+.05
np.savez('perf.npz',o=o,woo=woo,eee=eee,pitch=np.clip(pitch,-11,11),yaw=np.clip(yaw,-15,15),roll=np.clip(roll,-9,9),brow=np.clip(brow,-17,16),smile=np.clip(smile,-.35,.8),gx=gx,gy=np.clip(gy,-4,13),bl=np.clip(bl,0,1),dx=dx)
if __name__=='__main__':print([letters(w['word']) for w in W][:20],o.max(),o.mean())
