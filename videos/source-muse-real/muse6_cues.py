for i in range(2,4):pop(-.55+i*.35,.13)
pop(1.7);pop(2.75,.25)
pop(W[12]+.05,.25);pop(W[13]+.12,.25)
for i in range(15,26):
    for j in range(3):add(W[i]+j*.07,.03,lambda x:random.uniform(-1,1)*math.exp(-120*x),.05)
for i in range(4):pop(W[26]+.2+i*.22,.13)
pluck(W[28],784,.12);pluck(W[28]+.08,1047,.12)
pop(W[31]+.18,.25)
for i,q in enumerate((784,988,1319)):pluck(W[31]+.33+i*.07,q,.12)
