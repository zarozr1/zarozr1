import json,supertonic,soundfile as sf,numpy as np,sys
L=json.load(open('lines.json'));L[5]=L[5].replace('وابعته','وإبعته')
ST=[.15,4.15,9.2,15.2,21.2,27.25];EN=[3.85,8.85,14.85,20.8,26.8,33.7]
t=supertonic.TTS(intra_op_num_threads=2);SR=t.sample_rate;v=sys.argv[1];s=t.get_voice_style(v)
def trim(w):
    k=np.where(np.abs(w)>.012)[0];return w[max(0,k[0]-400):k[-1]+1600]
out=np.zeros(int(33.97*SR),np.float32)
for i,x in enumerate(L):
    sp=1.1
    for _ in range(5):
        w=trim(t.synthesize(x,s,lang='ar',total_steps=16,speed=sp,silence_duration=.12)[0].squeeze());d=len(w)/SR;slot=EN[i]-ST[i]
        if d<=slot:break
        sp*=d/slot*1.02
    a=int(ST[i]*SR);out[a:a+len(w)]+=w[:len(out)-a];print(v,i,'speed',round(sp,2),'dur',round(d,2),'slot',round(slot,2),flush=True)
sf.write(f'vo_{v}.wav',out,SR)
