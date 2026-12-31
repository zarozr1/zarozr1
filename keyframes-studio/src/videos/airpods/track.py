"""Words -> voice.json. Real times from words.json if given, else an estimate. Product names shown the way Apple writes them."""
import json,re,sys
d='src/videos/airpods/'
txt=open(d+'script.txt').read().split()
if len(sys.argv)>1:
    W=json.load(open(sys.argv[1])); dur=float(sys.argv[2]); assert [w['word'] for w in W]==txt,([w['word'] for w in W],txt)
else:
    t=.12;W=[]
    for w in txt:
        L=.13+.055*len(re.sub(r'[^\u0621-\u064a]','',w)); W.append(dict(word=w,start=round(t,3),end=round(t+L,3))); t+=L+.03+(.42 if w.endswith('...') else .36 if w[-1] in '.!؟' else .2 if w[-1] in '،:' else 0)
    dur=t
out=[];i=0
while i<len(W):
    w=dict(W[i]); p=lambda k:re.sub(r'[^\u0621-\u064a]','',W[k]['word']) if k<len(W) else ''
    tail=lambda s:re.search(r'[.،؟!]*$',s).group()
    if p(i)=='إيربودز':
        n=2 if p(i+1)=='برو' else 1
        w['word']=('AirPods Pro 3' if n==2 else 'AirPods 5')+tail(W[i+n]['word']); w['end']=W[i+n]['end']; i+=n
    elif p(i)=='الفايف': w['word']='AirPods 5'+tail(w['word'])
    elif p(i)=='والفايف': w['word']='و‏AirPods 5'+tail(w['word'])
    out.append(w); i+=1
json.dump(dict(text=' '.join(w['word'] for w in out),audio='voice.mp3' if len(sys.argv)>1 else None,duration=round(dur,2),words=out),open(d+'voice.json','w'),ensure_ascii=False,indent=1)
print(len(out),round(dur,1),[w['word'] for w in out])
