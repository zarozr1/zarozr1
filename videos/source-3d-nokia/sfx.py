tN=wt('nokia')+.06;tD=wt('disappear')+.22
slide(tN-.26,300,700,.24,.12);thud(tN,.55);click(tN,.5);zap(tN+.01,.3);ding(tN+.05,1047);ding(tN+.12,1568,.1)
for k in range(5):zap(tD+k*.07,.13,.06)
slide(tD+.3,420,90,.45,.2);thud(tN+.4,.2)
for c in(1.70,6.44,14.08,15.70,20.04,24.26,27.82):whoosh(c,.5)
for k in range(10):pop(1.97+k*.04,.12,380+k*35)
thud(wt('2007'),.45);ding(wt('2007'),784,.12)
for n in range(4):click(wt('four')+.08+n*.13,.3);ding(wt('four')+.1+n*.13,[784,988,1175,1568][n],.12)
# apple
thud(wt('apple')+.08,.4);ding(wt('apple')+.1,880,.13);slide(wt('iphone')-.15,180,520,.4,.12);whoosh(wt('iphone'),.22,.4)
for k in range(12):pop(wt('iphone')+.4+k*.012,.05,900)
tK=wt('keypad');thud(tK,.4)
for k in range(9):click(tK+.02+k*.03,.25);click(tK+.55+k*.045,.14)
tO=wt('one');ding(tO+.03,1047,.16);ding(tO+.1,1319,.14);ding(tO+.18,1568,.14)
click(wt('touch'),.35)
for k,d in enumerate((0,.03,.12,.15)):pop(wt('touch')+d,.22,420+90*k);pop(wt('apps')-.05+d,.22,600+90*k)
# slow: squeaky wheels + fast pass
for k in range(4):slide(14.45+k*.33,900,1150,.13,.035)
whoosh(wt('too')-.1,.8,.6)
# crash
tY=wt('2013')+.05;click(tY,.4);thud(tY+.1,.35)
tC=wt('crashed');slide(tC+.02,900,140,.42,.2);thud(tC+.44,.9);thud(tC+.62,.35);ding(wt('fifteen'),330,.2)
# microsoft
tM=wt('microsoft');whoosh(tM-.5,.35,.5);thud(tM,.5)
for k,f in enumerate((523,659,784,1047)):ding(tM+.03+k*.07,f,.15)
t7=wt('seven');slide(t7-.05,700,300,.25,.1);thud(t7+.14,.4)
for k in range(5):ding(t7+.2+k*.07,1760+k*140,.05)
# stamp
tw=wt('written')+.1;whoosh(tw-.3,.35,.3);thud(tw,1.0);click(tw,.5);slide(wt('off')-.05,1400,500,.2,.07);click(wt('off')+.1,.25)
# end
t0=wt('so',-1)
for d,f in((.12,520),(0,440),(.24,620)):pop(t0+.18+d,.25,f);thud(t0+.42+d,.2)
tL=wt('nokia',-1);ding(tL,1047,.12)
pop(wt('tell'),.35,360);ding(wt('comments'),1319,.14);ding(wt('comments')+.1,1760,.1)
