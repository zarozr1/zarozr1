tN=wt('nokia')+.06;tD=wt('disappear')+.22
slide(tN-.26,300,700,.24,.12);thud(tN,.55);click(tN,.5);zap(tN+.01,.3);ding(tN+.05,1047);ding(tN+.12,1568,.1)
for k in range(5):zap(tD+k*.07,.13,.06)
slide(tD+.3,420,90,.45,.2);thud(tN+.4,.2)
whoosh(1.70,.5)
for k in range(10):pop(1.97+k*.04,.12,380+k*35)
thud(wt('2007'),.45);ding(wt('2007'),784,.12)
for n in range(4):click(wt('four')+.08+n*.13,.3);ding(wt('four')+.1+n*.13,[784,988,1175,1568][n],.12)
