import json,glob,subprocess,sys
gid,out,K=sys.argv[1],sys.argv[2],float(sys.argv[3]); j=None
def walk(o):
    if isinstance(o,str):
        if o.startswith('{"generation_links'): yield o
    elif isinstance(o,dict):
        for v in o.values(): yield from walk(v)
    elif isinstance(o,list):
        for v in o: yield from walk(v)
for f in glob.glob('/root/.claude/projects/-home-user-zarozr1/*.jsonl'):
    for l in open(f):
        if gid in l:
            for s in walk(json.loads(l)):
                d=json.loads(s)
                if d.get('media') and any(m['generation_id']==gid for m in d['media']): j=d
u=[g for g in j['generation_links'] if g['generation_id']==gid][0]['fallback_download_url']
subprocess.run(['curl','-sSf','-o',out+'/raw.mp3',u],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',out+'/raw.mp3','-af',f'atempo={K}','-b:a','192k',out+'/voice.mp3'],check=True)
subprocess.run(['rm',out+'/raw.mp3'])
m=[m for m in j['media'] if m['generation_id']==gid][0]
json.dump([dict(w=x['text'],s=round(x['start']/K,3),e=round(x['end']/K,3)) for x in m['words'] if x['type']=='word' and not x['text'].startswith('[')],open(out+'/words.json','w'),ensure_ascii=False)
