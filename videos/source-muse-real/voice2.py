import json,re,subprocess,numpy as np,urllib.request
import sys;L=[l for l in open(sys.argv[1]) if 'fallback_download_url' in l]  # session log or saved ElevenLabs result (JSON lines)
def find(o):
    if isinstance(o,dict):
        if 'media' in o and 'generation_links' in o:return o
        o=list(o.values())
    if isinstance(o,list):
        for x in o:
            r=find(x)
            if r:return r
    if isinstance(o,str) and '"generation_links"' in o:
        try:return find(json.loads(o))
        except Exception:return None
d=None
for l in L[::-1]:
    d=find(json.loads(l))
    if d:break
import os
for n,i,gap in (('muse6',0,.16),('muse7',1,.12)):
    os.makedirs(n,exist_ok=True)
    u=d['generation_links'][i]['fallback_download_url']
    subprocess.run(['curl','-sS','-f','-o',n+'/raw.mp3',u],check=True)
    sr=44100;a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',n+'/raw.mp3','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32)
    h=sr//100;m=len(a)//h;r=np.sqrt((a[:m*h].reshape(m,h)**2).mean(1));q=r<r.max()*.02
    cuts=[];j=0
    while j<m:
        if q[j]:
            k=j
            while k<m and q[k]:k+=1
            if (k-j)/100>gap and k<m:
                s=j+int(gap*50);e=k-int(gap*50);cuts.append((s/100,e/100))
            elif k>=m:cuts.append((j/100+.05,m/100+1))
            j=k
        else:j+=1
    keep=[];p=0
    for s,e in cuts:keep.append(a[int(p*sr):int(s*sr)]);p=e
    keep.append(a[int(p*sr):]);b=[]
    for x in keep:
        x=x.copy();f=min(200,len(x)//2)
        if f:x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f)
        b.append(x)
    b=np.concatenate(b);dur=len(b)/sr;tp=max(1,min(1.12,dur/19.2))
    mp=lambda t:(t-sum(max(0,min(t,e)-s) for s,e in cuts))/tp
    subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-af',f'atempo={tp}','-b:a','192k',n+'/voice.mp3'],input=b.tobytes(),check=True)
    w=[{'w':x['text'],'s':round(mp(x['start']),3),'e':round(min(mp(x['end']),dur/tp),3)} for x in d['media'][i]['words']]
    json.dump(w,open(n+'/words.json','w'),ensure_ascii=False)
    print(n,len(w),'raw',len(a)/sr,'cut',dur,'tempo',round(tp,3),'final',dur/tp,w[-1])
