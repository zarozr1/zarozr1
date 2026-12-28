from mark import *
import json
G_,I_,D1=mark()
word=path(G_); icon=path(I_); one=path(D1)
json.dump(dict(word=word,icon=icon,wb=G_.bounds,ib=I_.bounds),open('logo.json','w'))
def pat(w,h,s=.5):
    # leaning blocks in rows of two: the letter dots as a repeat
    o='';r=0;y=0
    while y<h+100*s:
        for i in range(-1,int(w/(330*s))+2):
            for k in(0,1): o+=f'<use href="#d" transform="translate({(i+(r%2)*.5)*330*s+k*106*s:.0f} {y:.0f}) scale({s})"/>'
        y+=170*s;r+=1
    return o
from base64 import b64encode
fp='f/node_modules/@fontsource/readex-pro/files/'
import glob
css=''
for sub,rng in(('arabic','U+0600-06FF,U+FB50-FEFF'),('latin','U+0000-00FF')):
    for w in(400,600):
        css+=f"@font-face{{font-family:R;font-weight:{w};unicode-range:{rng};src:url(data:font/woff2;base64,{b64encode(open(fp+f'readex-pro-{sub}-{w}-normal.woff2','rb').read()).decode()})}}"
def put_(d,b,cx,cy,w,c):
    k=w/(b[2]-b[0]); return f'<path transform="translate({cx-(b[0]+b[2])/2*k} {cy-(b[1]+b[3])/2*k}) scale({k})" fill="{c}" fill-rule="evenodd" d="{d}"/>'
def wm(cx,cy,w,c): return put_(word,G_.bounds,cx,cy,w,c)
def ic(cx,cy,w,c): return put_(icon,I_.bounds,cx,cy,w,c)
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
TAG='تمر يليق بالكرام'
def pouch(name,ground,m,fl,sub):
    b=wm(500,350,600,'FOIL')+tx(500,590,50,'FOIL',TAG,600)+tx(500,728,54,'INK',fl,600)+tx(500,786,38,'INK',sub)+ic(500,1175,860,'FOIL')
    out(name,1000,1500,ground,b,m)
pouch('p1',E,gold,'شوكولاتة داكنة','تمر محشي باللوز')
pouch('p2',M,gold,'شوكولاتة بالحليب','تمر محشي بالبندق')
pouch('p3',G,brown,'شوكولاتة وفستق','تمر محشي بالفستق')
out('lid',2400,1800,E,wm(1200,840,1360,'FOIL')+tx(1200,1440,104,'FOIL',TAG,600),gold)
out('pat',2400,1800,'#000',f'<g fill="#fff">{pat(2400,1800,.8)}</g>',gold)
out('slv',1800,640,G,wm(1290,320,720,'FOIL')+tx(130,300,72,'FOIL',TAG,600,'end')+tx(130,384,44,'FOIL','ثلاث حبات بالشوكولاتة الداكنة',400,'end'),brown)
out('bag',1400,1700,E,wm(700,360,760,'FOIL')+tx(700,672,64,'FOIL',TAG,600)+ic(700,1220,1200,'FOIL'),gold)
def flow(name,ground,m,fl):
    b=wm(500,212,410,'FOIL')+tx(500,384,36,'INK',fl,600)
    b+='<g fill="FOIL"><rect x="104" y="0" width="5" height="460"/><rect x="891" y="0" width="5" height="460"/></g>'
    out(name,1000,460,ground,b,m)
flow('f1',E,gold,'شوكولاتة داكنة'); flow('f2',M,gold,'شوكولاتة بالحليب'); flow('f3',G,brown,'شوكولاتة وفستق')
cres=Point(450,1085).buffer(335,128).difference(Point(545,1030).buffer(282,128)).buffer(-4).buffer(4)
b=wm(450,480,620,'FOIL')+f'<path fill="FOIL" d="{path(cres)}"/>'+tx(560,1040,104,'FOIL','رمضان',600)+tx(560,1150,104,'FOIL','كريم',600)+tx(450,1512,60,'FOIL',TAG,600)+tx(450,1580,38,'INK','مغلّف حبة حبة')
out('c1',900,1700,E,b,gold)
out('c2',900,1700,G,wm(450,480,620,'FOIL')+tx(450,740,60,'FOIL',TAG,600)+tx(450,812,38,'FOIL','مغلّف حبة حبة')+ic(450,1250,800,'FOIL'),brown)
json.dump(jobs,open('jobs.json','w'))

import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
def outline(t,width,cx,top,w=600):
    f=TTFont(fp+f'readex-pro-arabic-{w}-normal.woff2'); f.flavor=None; f.save('rx.ttf'); f=TTFont('rx.ttf')
    font=hb.Font(hb.Face(open('rx.ttf','rb').read())); bf=hb.Buffer(); bf.add_str(t); bf.guess_segment_properties(); hb.shape(font,bf)
    gs=f.getGlyphSet(); o=f.getGlyphOrder(); 
    def draw(pen,k,dx,dy):
        x=0
        for i,p in zip(bf.glyph_infos,bf.glyph_positions):
            assert i.codepoint or 0, 'missing glyph'
            gs[o[i.codepoint]].draw(TransformPen(pen,(k,0,0,-k,dx+k*(x+p.x_offset),dy-k*p.y_offset))); x+=p.x_advance
    b=BoundsPen(gs); draw(b,1,0,0); x0,y0,x1,y1=b.bounds; k=width/(x1-x0)
    s=SVGPathPen(gs,lambda v:f'{v:.2f}'); draw(s,k,cx-k*(x0+x1)/2,top-k*y0); return s.getCommands(),top+k*(y1-y0)
b=G_.bounds; td,bot=outline(TAG,(b[2]-b[0])*.80,(b[0]+b[2])/2,b[3]+62)
j=json.load(open('logo.json')); j.update(lock=word+td,lb=(b[0],b[1],b[2],bot),lockup=[word,td]); json.dump(j,open('logo.json','w'))
C={'gold':'#c79a4b','brown':'#26120b','white':'#ffffff','black':'#000000'}
for n,k,bk in(('qoot-logo','word','wb'),('qoot-icon','icon','ib'),('qoot-logo-tagline','lock','lb')):
    b=j[bk]; W=b[2]-b[0]+2; H=b[3]-b[1]+2
    # letters use even-odd counters, tagline overlaps need non-zero
    d=j[k]; body=(lambda c:f'<path fill="{c}" fill-rule="evenodd" d="{word}"/><path fill="{c}" d="{td}"/>') if k=='lock' else (lambda c:f'<path fill="{c}" fill-rule="evenodd" d="{d}"/>')
    for c,x in C.items(): open(f'out/logo/{n}-{c}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{b[0]-1:.1f} {b[1]-1:.1f} {W:.1f} {H:.1f}" width="{W:.0f}" height="{H:.0f}"><title>قوت</title>{body(x)}</svg>')
