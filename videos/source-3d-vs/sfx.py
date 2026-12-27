for t in CUTS:whoosh(t-.02,.5)
tO,tG,t5,tL=wt('or'),wt('galaxy'),wt('five'),wt("let's")
whoosh(0,.4,.5);thud(.22,.5);ding(.24,880,.12);pop(tO,.35,360);slide(tG-.15,700,200,.35,.12);thud(tG+.22,.9);ding(tG+.24,1175,.12);pop(t5,.35,500)
for k in range(3):ding(tL+.12+k*.17,1568,.2);click(tL+.12+k*.17,.25)
def point(t):thud(t,.4);[ding(t+.05+k*.08,f,.15) for k,f in enumerate((784,988,1319))]
# speed
g=wt('geekbench')+.55;e=wt('ten')+.05
x=tt(e-g+.3);n=bpf(rng.standard_normal(len(x)),80,900)*np.minimum(1,x*8)*np.clip((x[-1]-x)/.3,0,1);put(sfx,g,n,.55);slide(g,180,640,e-g,.07);thud(e,.55);pop(e-.03,.35,600);point(wt('point',0)+.05)
# battery
tB,t16=wt('battery'),wt('sixteen')
for k in range(int((t16-tB)/.25)):click(tB+k*.25,.16)
for k in range(8):pop(tB+(t16-tB)*(k+.5)/8,.09,700-60*k)
pop(wt('nineteen')-.05,.35,560);slide(t16,520,90,.5,.2);thud(t16+.05,.5);point(wt('iphone',4)+.05)
# charging
tc,te,tf=wt('charging'),wt('even'),wt('full');zap(tc-.1,.25);slide(tc-.1,220,600,te-tc,.06);ding(te,880,.12);slide(wt('galaxy',2),500,1100,tf-wt('galaxy',2),.08);ding(tf,1319,.2);ding(tf+.08,1760,.16);thud(tf,.4);pop(wt('twelve'),.35,480);point(wt('point',1)+.05)
# cameras
whoosh(wt('lens')-.12,.35,.4)
for w_ in('opens','closes','real','video'):
    for k in range(5):click(wt(w_)+k*.045,.22)
    slide(wt(w_),900 if w_ in('opens','real') else 1400,1400 if w_ in('opens','real') else 800,.25,.05)
ding(wt('video')-.2,1568,.14);thud(wt('200'),.8);ding(wt('200')+.03,660,.14)
z,h=wt('zooms'),wt('hundred');whoosh(z-.3,.3,.4);slide(z,260,1500,h-z+.12,.12);thud(h+.12,.5);ding(h+.12,1760,.16);th=wt("that's");whoosh(th-.1,.4,.35);thud(th+.15,.9);ding(th+.2,523,.16);ding(th+.2,659,.14)
# software
for k,f in enumerate((784,988,1175,1568)):ding(wt('brand')+k*.09,f,.1)
pop(wt('new'),.35,520);slide(wt('beta'),700,420,.2,.1);thud(wt('beta'),.3);t_=wt('hides');slide(t_,800,160,.3,.15);click(t_+.25,.6);thud(t_+.25,.4);thud(wt('seven'),.6)
for k in range(7):pop(wt('seven')+.05+k*.07,.16,420+70*k)
point(wt('point',2)+.05)
for i,w_ in((1,'two'),(2,'two')):thud(wt(w_,i),.5);ding(wt(w_,i)+.02,784+200*i,.14)
pop(wt('tie',1),.3,400);whoosh(wt('so'),.35,.5);whoosh(wt('iphone',6),.3,.45);whoosh(wt('galaxy',5),.3,.45);pop(wt('tell'),.35,360);ding(wt('comments'),1319,.14);ding(wt('comments')+.1,1760,.1)
