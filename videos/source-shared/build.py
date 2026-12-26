import json
for n,tail in (('slow',.6),('health',1.2),('wa',1.3)):
    w=json.load(open(n+'/words.json'));D=round((w[-1]['e']+tail)*30)/30
    open(n+'.js','w').write('const W=%s;\n'%[x['s'] for x in w]+open('base.js').read()+open(n+'_s.js').read())
    open(n+'.dur','w').write(f'{D:.3f} {round(D*30)}');print(n,D)
