import nib as N; from nib import *
_g=N.final
def fin():
    L,T,D=_g()
    def sm(g):
        ps=[g] if g.geom_type=='Polygon' else list(g.geoms); o=[]
        for p in ps:
            hs=[Polygon(r).buffer(-20,32).buffer(20,32) for r in p.interiors]
            o.append(Polygon(p.exterior,[h.exterior.coords for h in hs if not h.is_empty]))
        return unary_union(o)
    return sm(L),T,D
L,T,D=fin()
word=path(L)+''.join(map(path,D)); icon=path(T)+path(D[2])+path(D[3]); bowl=path(T)
json.dump(dict(word=word,icon=icon,bowl=bowl,letters=path(L)),open('logo.json','w'))
one=path(date(0,0,-32,142,70))
def heap():
    o=''
    for y,n in((323,3),(265,4),(207,3),(149,2)):
        for i in range(n): o+=f'<use href="#d" transform="translate({237+(i-(n-1)/2)*70} {y}) scale(.49)"/>'
    return o
def pat(w,h,s=.5):
    o=''
    for j in range(-1,int(h/(95*s))+2):
        for i in range(-1,int(w/(190*s))+2):
            o+=f'<use href="#d" transform="translate({(i+(j%2)*.5)*190*s:.0f} {j*95*s:.0f}) scale({s})"/>'
    return o
from base64 import b64encode
fp='f/node_modules/@fontsource/readex-pro/files/'
import glob
css=''
for sub,rng in(('arabic','U+0600-06FF,U+FB50-FEFF'),('latin','U+0000-00FF')):
    for w in(400,600):
        css+=f"@font-face{{font-family:R;font-weight:{w};unicode-range:{rng};src:url(data:font/woff2;base64,{b64encode(open(fp+f'readex-pro-{sub}-{w}-normal.woff2','rb').read()).decode()})}}"
def wm(cx,cy,w,c): 
    s=w/914; return f'<path transform="translate({cx-483*s} {cy-341*s}) scale({s})" fill="{c}" fill-rule="evenodd" d="{word}"/>'
def tx(x,y,s,c,t,w=400,a='middle',ls=0):
    r='' if t.isascii() else 'direction="rtl"'
    return f'<text x="{x}" y="{y}" font-size="{s}" fill="{c}" font-weight="{w}" text-anchor="{a}" letter-spacing="{ls}" {r}>{t}</text>'
def out(name,W,H,ground,body,m):
    """F = foil placeholder, P = plain print"""
    for mode in('col','mask'):
        b=body
        if mode=='col': b=b.replace('FOIL',m['foil']).replace('INK',m['ink'])
        else: b=b.replace('FOIL','#fff').replace('INK','#000')
        g=ground if mode=='col' else '#000'
        svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="R"><defs><style>{css}</style><path id="d" d="{one}" fill-rule="evenodd"/></defs><rect width="{W}" height="{H}" fill="{g}"/>{b}</svg>'
        open(f'tex/{name}_{mode}.html','w').write('<body style="margin:0">'+svg); jobs.append((f'{name}_{mode}',W,H))
jobs=[]
E,M,G,C='#26120b','#6e3a1d','#c2944a','#efdcb4'
gold=dict(foil='#c79a4b',ink=C); brown=dict(foil=E,ink=E)
def pouch(name,ground,m,fl,sub):
    s=2.18; b=f'<g transform="translate({500-237*s} {1392-441*s}) scale({s})" fill="FOIL"><path d="{bowl}"/>{heap()}</g>'
    b+=wm(500,300,480,'FOIL')+tx(500,520,54,'INK',fl,600)+tx(500,578,36,'INK',sub)
    out(name,1000,1500,ground,b,m)
pouch('p1',E,gold,'شوكولاتة داكنة','تمر محشي باللوز')
pouch('p2',M,gold,'شوكولاتة بالحليب','تمر محشي بالبندق')
pouch('p3',G,brown,'شوكولاتة وفستق','تمر محشي بالفستق')
# lid 24x18 cm
out('lid',2400,1800,E,wm(1200,860,1180,'FOIL')+tx(1200,1420,74,'INK','تمر بالشوكولاتة'),gold)
out('pat',2400,1800,'#000',f'<g fill="#fff">{pat(2400,1800,.9)}</g>',gold)
# gold sleeve 18x6.4 cm
out('slv',1800,640,G,f'<g fill="FOIL">{wm(1330,320,560,"FOIL")}</g>'+tx(150,300,64,'FOIL','ثلاث حبات تمر',600,'end')+tx(150,378,46,'FOIL','بالشوكولاتة الداكنة',400,'end'),brown)
s=3.3
out('bag',1400,1700,E,f'<g transform="translate({700-237*s} {1600-441*s}) scale({s})" fill="FOIL"><path d="{icon}" fill-rule="evenodd"/></g>'.replace('FOIL','FOIL')+wm(700,400,560,'FOIL'),gold)
def flow(name,ground,m,fl):
    # 10 x 4.6 cm single-piece flow pack; end seals 0..90 and 910..1000
    b=wm(500,205,400,'FOIL')+tx(500,372,36,'INK',fl,600)
    b+=f'<g fill="FOIL"><rect x="104" y="0" width="5" height="460"/><rect x="891" y="0" width="5" height="460"/></g>'
    for x in(172,828):
        for i in range(-1,6): b+=f'<use href="#d" fill="FOIL" transform="translate({x} {i*92+46}) scale(.5)"/>'
    out(name,1000,460,ground,b,m)
flow('f1',E,gold,'شوكولاتة داكنة'); flow('f2',M,gold,'شوكولاتة بالحليب'); flow('f3',G,brown,'شوكولاتة وفستق')
json.dump(jobs,open('jobs.json','w'))
