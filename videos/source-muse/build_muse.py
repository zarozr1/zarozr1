# words.json (real timings from ElevenLabs) wins; otherwise estimated timings are used.
import json,os
R='/home/user/zarozr1/videos/'
t="ليش شركة فيسبوك عملت هالجهاز الصغير؟ لمساعدها الجديد، ميوز! بيطلب غراضك، وبيحجز مشوارك عنك. بتكبس، بتحكي، وما بدك تلفون! سعره حوالي تلتمية دولار، وبأمريكا بس. أما ميوز، فوصل عالخليج. وتابعني! كل يوم، معلومة بتفيدك.".split()
if os.path.exists('muse/words.json'):
    w=json.load(open('muse/words.json'));assert len(w)==len(t);s=[x['s'] for x in w];end=w[-1]['e']
else:
    s=[];c=0
    for x in t:
        s.append(round(c,3));c+=.075*len(x.strip('،؟!.'))+.09+(.13 if x[-1]=='،' else .32 if x[-1] in '؟!.' else 0)
    end=c-.3
W=json.dumps(s);D=round((end+.64)*30)/30
open('muse.js','w').write('const W='+W+';\n'+open(R+'source-shared/common.js').read()+'\n'+open('muse_scenes.js').read())
open('muse.dur','w').write(f'{D:.4f} {round(D*30)}\n')
rep=lambda f:open(R+'source-heat/heat_'+f+'.py').read().replace('23.633',f'{D:.4f}').replace('heat_','muse_')
open('muse_mus.py','w').write(rep('mus').replace('t=2.25;',f't={s[6]-.09:.3f};').replace('t<22.633',f't<{D-1:.3f}'))
f=rep('fx');open('muse_fx.py','w').write(f[:f.index('W=[')]+'W='+W+'\n'+open('muse_cues.py').read()+f[f.index('pk=max'):])
mid=lambda a,b:round((s[a]+(s+[end])[b])/2,2)
print(json.dumps([0,round(s[6]-.4,2),round(s[8]+.5,2),round(s[10]+.6,2),round(s[14]-.3,2),round(s[14]+.25,2),round(s[15]+.35,2),round(s[18]+.6,2),round(s[21]+.4,2),round(s[25]-.35,2),round(s[27]+.4,2),round(s[29]-.3,2),round(s[29]+.4,2),round(s[33]+.3,2),round(D-.05,2)]))
