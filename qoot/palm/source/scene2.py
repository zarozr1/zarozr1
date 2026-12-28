src=open('/tmp/claude-0/s/149267240311/scratchpad/scene.py').read()
exec(src[:src.index("# ---------- stage")])
ROOT='/tmp/claude-0/s/149267240311/scratchpad/'
def link(m,a,b): m.node_tree.links.new(a,b)
def film(art,metal=0,crimp=False,paper=False):
    """printed pack surface: matte film or satin gold film with hot-stamped foil"""
    m=bpy.data.materials.new('Print '+art); m.use_nodes=True; N=m.node_tree.nodes; p=N['Principled BSDF']; p.inputs['Metallic'].default_value=metal; k=tex(m,art+'_mask'); c=tex(m,art+'_col',False)
    mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; link(m,k.outputs[0],mx.inputs[0]); link(m,c.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(.86,.60,.29,1) if not metal else lin('#1d0e08'); link(m,mx.outputs[2],p.inputs['Base Color'])
    def rng(a,b):
        r=N.new('ShaderNodeMapRange'); r.inputs[3].default_value=a; r.inputs[4].default_value=b; link(m,k.outputs[0],r.inputs[0]); return r.outputs[0]
    link(m,rng(.34 if metal else (.62 if paper else .43),.42 if metal else .27),p.inputs['Roughness']); link(m,rng(1 if metal else 0,0 if metal else 1),p.inputs['Metallic']); p.inputs['Specular IOR Level'].default_value=.45
    tc=N.new('ShaderNodeTexCoord'); nz=N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=260 if paper else 34; nz.inputs['Detail'].default_value=4; link(m,tc.outputs['Object'],nz.inputs[0])
    b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.10 if paper else .10; b.inputs['Distance'].default_value=.004 if paper else .010; link(m,nz.outputs[0],b.inputs['Height'])
    b2=N.new('ShaderNodeBump'); b2.inputs['Strength'].default_value=.35; b2.inputs['Distance'].default_value=.003; b2.invert=True; link(m,k.outputs[0],b2.inputs['Height']); link(m,b.outputs[0],b2.inputs['Normal']); last=b2
    if crimp:
        sp=N.new('ShaderNodeSeparateXYZ'); link(m,tc.outputs['UV'],sp.inputs[0]); 
        def ma(op,a,v=None,w=None):
            q=N.new('ShaderNodeMath'); q.operation=op; link(m,a,q.inputs[0])
            if v is not None: (link(m,v,q.inputs[1]) if hasattr(v,'links') else setattr(q.inputs[1],'default_value',v))
            return q.outputs[0]
        x=ma('ABSOLUTE',ma('SUBTRACT',sp.outputs[0],.5)); s=ma('SINE',ma('MULTIPLY',x,2*math.pi/.0085)); g=ma('GREATER_THAN',x,.415); h=ma('MULTIPLY',s,g)
        b3=N.new('ShaderNodeBump'); b3.inputs['Strength'].default_value=.8; b3.inputs['Distance'].default_value=.006; link(m,h,b3.inputs['Height']); link(m,b2.outputs[0],b3.inputs['Normal']); last=b3
    link(m,last.outputs[0],p.inputs['Normal'])
    # inside of the film is metallised
    out=[n for n in N if n.type=='OUTPUT_MATERIAL'][0]; ge=N.new('ShaderNodeNewGeometry'); i2=N.new('ShaderNodeBsdfPrincipled'); i2.inputs['Base Color'].default_value=(.72,.62,.48,1); i2.inputs['Metallic'].default_value=1; i2.inputs['Roughness'].default_value=.28; link(m,b.outputs[0],i2.inputs['Normal'])
    ms=N.new('ShaderNodeMixShader'); link(m,ge.outputs['Backfacing'],ms.inputs[0]); link(m,p.outputs[0],ms.inputs[1]); link(m,i2.outputs[0],ms.inputs[2]); link(m,ms.outputs[0],out.inputs[0]); return m
def sim(kind,seed,m,extra=None,cut=None):
    d=np.load(ROOT+f'sim/{kind}{seed}.npz'); v=d['v'];f=d['f'];uv=d['uv']; fm=None
    if kind=='flow': v=v*np.array([1,1,.66]); v[:,2]-=v[:,2].min()
    if cut: 
        keep=lambda x,y: x<cut+.018*noise.noise(Vector((y*16,3,seed)))+.008*(1-abs((y*46)%2-1)); f=[q for q in f if all(keep(v[i][0],v[i][1]) for i in q)]
    if kind=='carry':
        n0,T_=int(d['n0']),int(d['T']); fm=[0 if (i%T_)<n0 else 1 for i in range(len(f))]
    # carry seam column: last side quad of the front wraps uv 1 -> 0 on the gussets only
    o=add('Sim '+kind,[tuple(a) for a in v],[tuple(map(int,q)) for q in f],[m]+([extra] if extra else []),[tuple(a) for a in uv],fm=fm)
    s=o.modifiers.new('ss','SUBSURF'); s.levels=s.render_levels=1; return o
def wrap(art,loc,rot=(0,0,0),metal=0,seed=1): return group('Single pack',[sim('flow',seed,film(art,metal,True))],loc,rot)
def opened(art,loc,rz,metal=0,kind='half'):
    o=sim('flow',2,film(art,metal,True),cut=.385); p=date(kind,5,.50,.215,.150); p.location=(.47,0,.022); p.rotation_euler=(0,0,.05); return group('Opened pack',[o,p],loc,(0,0,rz))
def pouch2(art,loc,rot=0,metal=0,seed=1): return group('Pouch',[sim('pouch',seed,film(art,metal))],loc,(0,0,rot))
def plain(metal,paper=False):
    m=mat('Film plain','#c49a55' if metal else '#2a160e',.34 if metal else .43,metal,spec=.45); return m
def carry2(art,loc,rot=0,metal=0,seed=1):
    o=sim('carry',seed,film(art,metal),plain(metal)); o.modifiers.clear(); h=3.4
    bm=bmesh.new(); bm.from_mesh(o.data); cz,rw,rr=h*(1-150/1700),.36,.115; pts=[]
    for q in range(24): a=-math.pi/2+math.pi*q/23; pts.append((rw-rr+rr*math.cos(a),cz+rr*math.sin(a)))
    for q in range(24): a=math.pi/2+math.pi*q/23; pts.append((-rw+rr+rr*math.cos(a),cz+rr*math.sin(a)))
    for (x1,z1),(x2,z2) in zip(pts,pts[1:]+pts[:1]):
        dn=Vector((z2-z1,0,-(x2-x1)))
        if dn.length<1e-6: continue
        near=[e for e in bm.faces if abs(e.calc_center_median().x)<rw+.06 and abs(e.calc_center_median().z-cz)<rr+.06]
        bmesh.ops.bisect_plane(bm,geom=list(set(near)|{x for q in near for x in q.edges}|{x for q in near for x in q.verts}),plane_co=(x1,0,z1),plane_no=dn.normalized(),dist=1e-5)
    bmesh.ops.delete(bm,geom=[q for q in bm.faces if math.hypot(max(0,abs(q.calc_center_median().x)-(rw-rr)),q.calc_center_median().z-cz)<rr*.999],context='FACES')
    bm.to_mesh(o.data); bm.free()
    for p in o.data.polygons: p.use_smooth=True
    return group('Carry bag',[o],loc,(0,0,rot))
# ---------- dates, rebuilt smoother and closer to real enrobed fruit
choc_d=mat('Enrobed dark','#24100a',.24,coat=.25,bump=(5,.12,(1,1,1))); choc_m=mat('Enrobed milk','#5c2c14',.27,coat=.2,bump=(5,.12,(1,1,1)))
skin=mat('Date flesh','#5a270d',.33,coat=.25,sss=.22,bump=(13,.9,(.35,1.5,1.5)))
nutm=mat('Chopped pistachio','#7d8a35',.7,sss=.1); 
_n=nutm.node_tree.nodes; _r=_n.new('ShaderNodeTexNoise'); _r.inputs['Scale'].default_value=60; _c=_n.new('ShaderNodeValToRGB'); _c.color_ramp.elements[0].color=lin('#5b6a22'); _c.color_ramp.elements[1].color=lin('#b9b060'); _c.color_ramp.elements[0].position=.38; _c.color_ramp.elements[1].position=.62; link(nutm,_r.outputs[0],_c.inputs[0]); link(nutm,_c.outputs[0],_n['Principled BSDF'].inputs['Base Color'])
def bean(L,W_,H_,seed,off=0,x0=None,wr=.0,nu=96,nv=72):
    v=[];f=[];bend=.028*(1 if seed%2 else -1); q=lambda *a: noise.noise(Vector(a))
    for j in range(nv+1):
        for i in range(nu):
            b=2*math.pi*i/nu; am=math.pi
            if x0 is not None: e=(x0+.030*math.sin(b*2+seed)+.022*q(math.cos(b)*2+seed,math.sin(b)*2,1))/(L/2); am=math.acos(-max(-.99,min(.99,e)))
            a=am*j/nv; x=-math.cos(a); r=max(0,math.sin(a))**.78*(1-.09*x)
            p=Vector((x*(L/2+off),r*math.cos(b)*(W_/2+off),r*math.sin(b)*(H_/2+off)))
            d=.020*q(x*1.3+seed*7,math.cos(b)*1.1,math.sin(b)*1.1)+.007*q(x*3+seed,math.cos(b)*2.4,math.sin(b)*2.4)
            if wr: d-=wr*max(0,.22-abs(q(x*1.1+seed*3,math.cos(b)*2.2,math.sin(b)*2.2)))/.22*r
            n=Vector((p.x*.3,p.y,p.z)); p+=(n.normalized() if n.length>1e-6 else n)*d*min(1,r*2.5)
            p.y+=bend*(x*x-.35); p.z=max(p.z,-H_/2*.80-off); v.append(p)
    for j in range(nv):
        for i in range(nu): f.append((j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i))
    return v,f
def date(kind,seed,L=.50,W_=.245,H_=.225):
    from mathutils.bvhtree import BVHTree
    os=[];rr=random.Random(seed*13)
    if kind=='half':
        v,f=bean(L,W_,H_,seed,wr=.010); os.append(add('Date',v,f,[skin])); v,f=bean(L,W_,H_,seed,off=.013,x0=rr.uniform(-.02,.05)); o=add('Shell',v,f,[choc_d]); m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.016; m.offset=-1; b=o.modifiers.new('b','BEVEL'); b.width=.005; b.segments=3; os.append(o)
    else:
        v,f=bean(L,W_,H_,seed,off=.006); bv=BVHTree.FromPolygons(v,f); os.append(add('Choc',v,f,[choc_m if kind=='milk' else choc_d]))
        top=lambda x,y,o=.002: (lambda h:(h[0].z+o) if h[0] else None)(bv.ray_cast(Vector((x,y,1)),Vector((0,0,-1))))
        if kind in('dark','milk'):
            # one thin thread flicked back and forth, uneven swings like a hand-held piping bag
            n=rr.choice((6,7,8)); K=[(-L*.40+L*.80*(k+rr.uniform(-.42,.42))/(n*2-1),(1 if k%2 else -1)*W_*rr.uniform(.20,.47)) for k in range(n*2)]; pts=[]
            for k in range(len(K)-1):
                for h in range(8):
                    t=h/8; e=t*t*(3-2*t); x=K[k][0]+(K[k+1][0]-K[k][0])*t; y=K[k][1]+(K[k+1][1]-K[k][1])*e; z=top(x,y,.0012)
                    if z is not None: pts.append((x,y,z))
            os.append(curve('Drizzle',pts,.0036,choc_d if kind=='milk' else choc_m))
        if kind=='pist':
            bm=bmesh.new()
            for _ in range(240):
                x=rr.gauss(0,L*.19); y=rr.gauss(0,W_*.22); z=top(x,y,.001)
                if z is None or z<0 or abs(x)>L*.40: continue
                r=rr.choice((.004,.006,.008,.012,.015)); g=bmesh.ops.create_cube(bm,size=r*1.6)
                for q in g['verts']: q.co*=rr.uniform(.6,1.25)
                bmesh.ops.transform(bm,matrix=Matrix.Translation((x,y,z))@Matrix.Rotation(rr.random()*6,4,Vector((rr.random(),rr.random(),rr.random()+.1)).normalized())@Matrix.Diagonal((rr.uniform(.7,1.7),1,rr.uniform(.4,.9),1)),verts=g['verts'])
            me=bpy.data.meshes.new('crumb'); bm.to_mesh(me); bm.free(); me.materials.append(nutm); o=bpy.data.objects.new('Crumbs',me); col.objects.link(o); b=o.modifiers.new('b','BEVEL'); b.width=.001; os.append(o)
    for o in os: o.location.z+=H_/2*.80+.008
    return group('Date '+kind,os)
piece=lambda kind,seed,L=.5,Wd=.245,Hh=.225: date(kind,seed,L,Wd,Hh)
def lid2(loc,rot): return group('Lid',[box('Lid',2.46,1.86,.30,brownp,face='top',fm=film('qlid',0,paper=True),bev=.010)],loc,rot)
def sleeve2(loc,rot=0): return group('Sleeve',[box('Sleeve',1.8,.40,.64,mat('Gold board','#c49a55',.36,1,bump=(200,.06,(1,1,1))),face='front',fm=film('qslv',1),bev=.008)],loc,(0,0,rot))
_bag=src[src.index("def bag("):src.index("def carry(")].replace("printed('Bag print','bag',.62)","film('qbag',0,paper=True)"); exec(_bag)
def lathe(name,prof,m,n=72):
    v=[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z) for r,z in prof for i in range(n)]; f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(prof)-1) for i in range(n)]
    return add(name,v,f,[m])
def cup(loc,s=1):
    por=mat('Porcelain','#efe6d8',.12,coat=.6); g=mat('Gilt','#d9a54e',.18,1); cof=mat('Coffee','#3a1c0a',.06,sss=.1)
    P_=[(.0,.02),(.13,.02),(.14,0),(.16,0),(.165,.03),(.23,.10),(.285,.22),(.31,.36),(.318,.42),(.310,.424),(.300,.36),(.27,.22),(.21,.11),(0,.075)]
    os=[lathe('Finjan',P_,por),lathe('Rim',[(.3165,.392),(.3215,.42),(.315,.428),(.307,.420)],g),lathe('Coffee',[(0,.335),(.24,.335),(.2935,.337)],cof)]
    e=group('Cup',os,loc); e.scale=(s,s,s); return e
# ---------- set
def stone(name,c1,c2,scale=1,rough=.45,band=(1,1,5)):
    m=bpy.data.materials.new(name); m.use_nodes=True; N=m.node_tree.nodes; p=N['Principled BSDF']; tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=[scale*q for q in band]; link(m,tc.outputs['Object'],mp.inputs[0])
    a=N.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value=1.4; a.inputs['Detail'].default_value=9; a.inputs['Roughness'].default_value=.62; a.inputs['Distortion'].default_value=.6; link(m,mp.outputs[0],a.inputs[0])
    r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.30; r.color_ramp.elements[1].position=.72; r.color_ramp.elements[0].color=lin(c1); r.color_ramp.elements[1].color=lin(c2); link(m,a.outputs[0],r.inputs[0])
    pit=N.new('ShaderNodeTexNoise'); pit.inputs['Scale'].default_value=16; pit.inputs['Detail'].default_value=6; link(m,mp.outputs[0],pit.inputs[0]); pr=N.new('ShaderNodeValToRGB'); pr.color_ramp.elements[0].position=.27; pr.color_ramp.elements[1].position=.34; link(m,pit.outputs[0],pr.inputs[0])
    mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; link(m,pr.outputs[0],mx.inputs[0]); mx.inputs[6].default_value=lin('#a58c6c'); link(m,r.outputs[0],mx.inputs[7]); link(m,mx.outputs[2],p.inputs['Base Color'])
    b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.55; b.inputs['Distance'].default_value=.012; link(m,pr.outputs[0],b.inputs['Height']); b2=N.new('ShaderNodeBump'); b2.inputs['Strength'].default_value=.12; b2.inputs['Distance'].default_value=.01; link(m,a.outputs[0],b2.inputs['Height']); link(m,b.outputs[0],b2.inputs['Normal']); link(m,b2.outputs[0],p.inputs['Normal']); p.inputs['Roughness'].default_value=rough; return m
def plaster(c):
    m=mat('Plaster',c,.9,spec=.2); N=m.node_tree.nodes; p=N['Principled BSDF']; tc=N.new('ShaderNodeTexCoord'); a=N.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value=.9; a.inputs['Detail'].default_value=10; a.inputs['Roughness'].default_value=.6; a.inputs['Distortion'].default_value=1.2; link(m,tc.outputs['Object'],a.inputs[0])
    b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.35; b.inputs['Distance'].default_value=.05; link(m,a.outputs[0],b.inputs['Height']); link(m,b.outputs[0],p.inputs['Normal']); r=N.new('ShaderNodeValToRGB'); q=lin(c); r.color_ramp.elements[0].color=tuple(.80*x for x in q[:3])+(1,); r.color_ramp.elements[1].color=q; r.color_ramp.elements[0].position=.3; r.color_ramp.elements[1].position=.7; link(m,a.outputs[0],r.inputs[0]); link(m,r.outputs[0],p.inputs['Base Color']); return m
def room(wall_y=2.6,wall='#d8c3a5',c1='#c9b08c',c2='#e6d7bd',sc_=.55):
    add('Table',[(-14,-12,0),(14,-12,0),(14,wall_y,0),(-14,wall_y,0)],[(0,1,2,3)],[stone('Travertine',c1,c2,sc_,.38,(1,4,1))],smooth=False)
    if wall: add('Wall',[(-14,wall_y,0),(14,wall_y,0),(14,wall_y,12),(-14,wall_y,12)],[(0,1,2,3)],[plaster(wall)],smooth=False)
def block(sx,sy,sz,loc,rot=0): return box('Stone block',sx,sy,sz,stone('Travertine block','#bfa37c','#e2d0b2',.8,.5,(1,1,5)),loc,.025,rot=(0,0,rot),seg=3)
def hdr(f='studio',s=.6,rz=0):
    w=sc.world; N=w.node_tree.nodes; e=N.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(ROOT+f'hdri/{f}.exr'); tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,0,rz); w.node_tree.links.new(tc.outputs['Generated'],mp.inputs[0]); w.node_tree.links.new(mp.outputs[0],e.inputs[0]); w.node_tree.links.new(e.outputs[0],N['Background'].inputs[0]); N['Background'].inputs[1].default_value=s
def sun(d,power=4,ang=1.2,c=(1,.90,.76)):
    l=bpy.data.lights.new('Sun','SUN'); l.energy=power; l.angle=math.radians(ang); l.color=c; o=bpy.data.objects.new('Sun',l); o.rotation_euler=(-Vector(d)).to_track_quat('-Z','Y').to_euler(); col.objects.link(o)
def palm(c,d,size,fr,seed=1,far=5):
    """off-camera fronds between the sun and point c, only there to throw leaf shadows"""
    d=Vector(d).normalized(); z=d.to_track_quat('Z','Y').to_matrix(); r=random.Random(seed); v=[];f=[]
    for a0,ox,oy,l in fr:
        n=30
        for i in range(n+1):
            t=i/n; a=a0-.9*t*t*(1 if math.cos(a0)>0 else -1); x=ox+math.cos((a0+a)/2)*l*t; y=oy+math.sin((a0+a)/2)*l*t; ll=l*.34*math.sin(math.pi*min(1,t*.86+.1))**.6
            for s in(-1,1):
                b=a+s*math.radians(58-28*t+r.uniform(-4,4)); w=.018*l/2; nx,ny=-math.sin(b)*w,math.cos(b)*w; k=len(v)
                for p in((x-nx*.4,y-ny*.4),(x+ll*.45*math.cos(b)-nx,y+ll*.45*math.sin(b)-ny),(x+ll*math.cos(b),y+ll*math.sin(b)),(x+ll*.45*math.cos(b)+nx,y+ll*.45*math.sin(b)+ny)): v.append(Vector(c)+d*far+z@Vector((p[0]*size,p[1]*size,0)))
                f.append((k,k+1,k+2,k+3))
    o=add('Palm gobo',v,f,[mat('Leaf','#203010',.6)],smooth=False); o.visible_camera=False; o.visible_glossy=False; o.visible_diffuse=False
exec(src[src.index("def area("):src.index("def plinth(")]); world(.2); LOOK='AgX - Medium High Contrast'
exec(open(ROOT+'shots2.py').read())
if OUT.endswith('.fbx'):
    for m in bpy.data.materials:
        if m.use_nodes and m.node_tree.nodes.get('Principled BSDF'):
            o_=[n for n in m.node_tree.nodes if n.type=='OUTPUT_MATERIAL'][0]; m.node_tree.links.new(m.node_tree.nodes['Principled BSDF'].outputs[0],o_.inputs[0])
exec(src[src.index("if OUT.endswith"):].replace("sc.view_settings.look='AgX - Medium High Contrast'","sc.view_settings.look=LOOK"))
