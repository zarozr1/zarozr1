from gen4 import *
import gen4
_v=open(S+'gen_vt.py').read();exec(_v[_v.index('MIC='):_v.index('PLAY=')])
FOLn=lambda n:gen4.FOL.replace('id="s10"',f'id="s{n}"')
CK=lambda w=100:f'<svg width="{w}" height="{w}" viewBox="0 0 10 10"><circle cx="5" cy="5" r="5" fill="{GR}"/><path d="M2.700 5.200l1.700 1.700L7.500 3.600" fill="none" stroke="#fff" stroke-width="1.200" stroke-linecap="round" stroke-linejoin="round"/></svg>'
XX=lambda w=100:f'<svg width="{w}" height="{w}" viewBox="0 0 10 10"><circle cx="5" cy="5" r="5" fill="{RED}"/><path d="M3.200 3.200l3.600 3.600M6.800 3.200L3.200 6.800" stroke="#15171c" stroke-width="1.300" stroke-linecap="round"/></svg>'
def CARD(i,top,h,inner='',bg='#fff',l=90,w=900,st=''): return B(i,f'left:{l}px;top:{top}px;width:{w}px;height:{h}px;border-radius:56px;background:{bg};color:var(--ink);{st}',inner)
def IN(top,size,text,l=40,w=820,al='center',st='',i=''): return f'<div class="t" {"id="+chr(34)+i+chr(34) if i else ""} style="left:{l}px;width:{w}px;top:{top}px;font-size:{size}px;line-height:1.35;text-align:{al};direction:rtl;white-space:nowrap;{st}">{text}</div>'
HEADJ='''const $$=s=>document.querySelectorAll(s);const press=(s,t)=>tl.fromTo(s,{scale:1},{scale:.9,duration:.1,yoyo:true,repeat:1,immediateRender:false},t);const hand=(s,t)=>tl.from(s,{x:250,y:1100,duration:.38,ease:"power3.out"},t-.38);const shake=(s,t)=>tl.fromTo(s,{x:0},{x:16,duration:.05,yoyo:true,repeat:7,ease:"none",immediateRender:false},t);const list=t=>[0,1,2].forEach(k=>tl.from("#zl"+k,{x:1100,duration:.32,ease:"power4.out"},t+.08+k*.13));
'''
SAVE='rise("#z1",at("احفظه"));list(at("احفظه"));'
