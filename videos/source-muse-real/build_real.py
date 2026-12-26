# python3 build_real.py muse6 "[words that start a scene]" END  -> muse6.js/.dur/_mus.py/_fx.py
import json,sys,base64,re
R='/home/user/zarozr1/videos/';n=sys.argv[1];EN={'muse6':32,'muse7':37}[n]
w=json.load(open(n+'/words.json'));s=[x['s'] for x in w];D=round((w[-1]['e']+.64)*30)/30
sc=open(n+'_scenes.js').read();st=[int(x) for x in re.findall(r"^\[(\d+),",sc,re.M)]
bg={k:'data:image/jpeg;base64,'+base64.b64encode(open(f'bg/{k}.jpg','rb').read()).decode() for k in sorted(set(re.findall(r"'(market|kitchen|veg|bags|desk|bill|train|office)',\(t",sc)))}
W=json.dumps(s)
open(n+'.js','w').write(f'const W={W},EN={EN},BG={json.dumps(bg)};\n'+open(R+'source-shared/common.js').read().replace('window.draw=t=>{document.body.innerHTML=scene(t)};','')+'\n'+open('real.js').read()+sc)
open(n+'.dur','w').write(f'{D:.4f} {round(D*30)}\n')
rep=lambda f:open(R+'source-heat/heat_'+f+'.py').read().replace('23.633',f'{D:.4f}').replace('heat_',n+'_')
open(n+'_mus.py','w').write(rep('mus').replace('t=2.25;',f't={s[st[1]]-.09:.3f};').replace('t<22.633',f't<{D-1:.3f}'))
f=rep('fx');open(n+'_fx.py','w').write(f[:f.index('W=[')]+'W='+W+f'\nST={st}\nfor i in ST[1:]:whoosh(W[i]-.25,.12)\n'+open(n+'_cues.py').read()+"for i,q in enumerate((523,659,784,1047)):pluck(D-1.2+i*.08,q,.12)\n"+f[f.index('pk=max'):])
ts=[0.05]
for a,b in zip(st,st[1:]+[None]):
    e=s[b] if b else D
    ts+= [round(s[a]+(e-s[a])*.45,2),round(e-.28,2)]
print(json.dumps(ts))
