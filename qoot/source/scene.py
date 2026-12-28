import bpy,bmesh,math,random,sys,json
from mathutils import Vector,noise,Matrix
import numpy as np
R=random.Random(4)
S=sys.argv[1]; W,H,SPP=map(int,sys.argv[2:5]); OUT=sys.argv[5]
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; col=sc.collection
T='/tmp/claude-0/s/149267240311/scratchpad/tex/'
def lin(h):
    h=h.lstrip('#'); return tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 if int(h[i:i+2],16)>10 else int(h[i:i+2],16)/3294 for i in(0,2,4))+(1,)
def mat(name,c,rough=.5,metal=0,coat=0,sss=0,bump=None,spec=.5):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; p=n['Principled BSDF']
    p.inputs['Base Color'].default_value=lin(c); p.inputs['Roughness'].default_value=rough; p.inputs['Metallic'].default_value=metal; p.inputs['Specular IOR Level'].default_value=spec
    p.inputs['Coat Weight'].default_value=coat; p.inputs['Coat Roughness'].default_value=.15; p.inputs['Specular IOR Level'].default_value=spec
    if sss: p.inputs['Subsurface Weight'].default_value=sss; p.inputs['Subsurface Radius'].default_value=(.05,.02,.01); p.inputs['Subsurface Scale'].default_value=.3
    if bump:
        scale,st,stretch=bump
        tc=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=stretch
        nz=n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=scale; nz.inputs['Detail'].default_value=5
        b=n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=st; b.inputs['Distance'].default_value=.01
        l.new(tc.outputs['Object'],mp.inputs[0]); l.new(mp.outputs[0],nz.inputs[0]); l.new(nz.outputs[0],b.inputs['Height']); l.new(b.outputs[0],p.inputs['Normal'])
    return m
def tex(m,f,nc=True):
    t=m.node_tree.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(T+f+'.png',check_existing=True)
    if nc: t.image.colorspace_settings.name='Non-Color'
    return t
def printed(name,art,rough=.5,ground_metal=0,foil=True,deboss=None,grain=.12,coat=0):
    """paper/film with foil-stamped mask"""
    m=mat(name,'#000000',rough,0,coat,spec=.3); n=m.node_tree.nodes; l=m.node_tree.links; p=n['Principled BSDF']
    c=tex(m,art+'_col',False); k=tex(m,art+'_mask')
    l.new(c.outputs[0],p.inputs['Base Color'])
    if foil:
        r=n.new('ShaderNodeMapRange'); r.inputs[3].default_value=rough; r.inputs[4].default_value=.24
        l.new(k.outputs[0],r.inputs[0]); l.new(r.outputs[0],p.inputs['Roughness'])
        r2=n.new('ShaderNodeMapRange'); r2.inputs[3].default_value=ground_metal; r2.inputs[4].default_value=1
        l.new(k.outputs[0],r2.inputs[0]); l.new(r2.outputs[0],p.inputs['Metallic'])
        mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; l.new(k.outputs[0],mx.inputs[0]); l.new(c.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=lin('#e2ba74'); l.new(mx.outputs[2],p.inputs['Base Color'])
    else: p.inputs['Metallic'].default_value=ground_metal
    nz=n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=90; nz.inputs['Detail'].default_value=6
    b=n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=grain; b.inputs['Distance'].default_value=.004
    tc=n.new('ShaderNodeTexCoord'); l.new(tc.outputs['Object'],nz.inputs[0]); l.new(nz.outputs[0],b.inputs['Height'])
    b2=n.new('ShaderNodeBump'); b2.inputs['Strength'].default_value=.5; b2.inputs['Distance'].default_value=.006; b2.invert=True
    l.new(k.outputs[0],b2.inputs['Height']); l.new(b.outputs[0],b2.inputs['Normal']); last=b2
    if deboss:
        d=tex(m,deboss+'_mask'); b3=n.new('ShaderNodeBump'); b3.inputs['Strength'].default_value=.55; b3.inputs['Distance'].default_value=.008
        l.new(d.outputs[0],b3.inputs['Height']); l.new(b2.outputs[0],b3.inputs['Normal']); last=b3
    l.new(last.outputs[0],p.inputs['Normal']); return m
def add(name,verts,faces,mats=(),uv=None,smooth=True,fm=None):
    me=bpy.data.meshes.new(name); me.from_pydata(verts,[],faces); o=bpy.data.objects.new(name,me); col.objects.link(o)
    for m in mats: me.materials.append(m)
    if uv:
        u=me.uv_layers.new(name='UVMap')
        for lp in me.loops: u.data[lp.index].uv=uv[lp.vertex_index]
    for i,p in enumerate(me.polygons):
        p.use_smooth=smooth
        if fm: p.material_index=fm[i]
    return o
def box(name,sx,sy,sz,m,loc=(0,0,0),bev=.012,face=None,fm=None,rot=(0,0,0),seg=3):
    """box with origin at bottom centre; face='top'|'front' gets material fm with 0..1 uv"""
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,vec=(sx,sy,sz),verts=bm.verts); bmesh.ops.translate(bm,vec=(0,0,sz/2),verts=bm.verts)
    bmesh.ops.bevel(bm,geom=bm.edges[:],offset=bev,segments=seg,affect='EDGES',profile=.5)
    uv=bm.loops.layers.uv.new('UVMap'); bm.normal_update()
    for f in bm.faces:
        f.smooth=True
        d={'top':(0,0,1),'front':(0,-1,0)}.get(face)
        if d and f.normal.dot(Vector(d))>.99:
            f.material_index=1
        for lp in f.loops:
            c=lp.vert.co; lp[uv].uv=(c.x/sx+.5,(c.y/sy+.5) if face=='top' else c.z/sz)
    me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m)
    if fm: me.materials.append(fm)
    o=bpy.data.objects.new(name,me); o.location=loc; o.rotation_euler=rot; col.objects.link(o)
    o.modifiers.new('wn','WEIGHTED_NORMAL'); return o
def group(name,objs,loc=(0,0,0),rot=(0,0,0)):
    e=bpy.data.objects.new(name,None); col.objects.link(e)
    for o in objs: o.parent=e
    e.location=loc; e.rotation_euler=rot; return e
def grid(nu,nv): return [(j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)]
# ---------- materials
dark=mat('Chocolate dark','#2a130b',.27,coat=.35,sss=.05,bump=(9,.10,(1,1,1)))
milk=mat('Chocolate milk','#6a3518',.30,coat=.3,sss=.08,bump=(9,.10,(1,1,1)))
fruit=mat('Date skin','#74340f',.30,coat=.35,sss=.25,bump=(22,.55,(.3,1.6,1.6)))
pist=mat('Pistachio','#8f9c3c',.65,sss=.15); nut=mat('Almond','#c98f55',.6)
goldp=mat('Gold paper','#dfba7c',.3,1,bump=(60,.15,(1,1,1)))
brownp=mat('Brown paper','#2a150d',.62,bump=(90,.15,(1,1,1)))
card=mat('Inner card','#3a1d11',.7)
cap=mat('Calyx','#8a5a2a',.75,bump=(30,.5,(1,1,1)))
# ---------- product
def ell(L,Wd,Hh,seed,nu=128,nv=84,wr=0.,x0=None,off=0,soft=.006):
    v=[];f=[]; hb=.035*(1 if seed%2 else -1)
    for j in range(nv+1):
        for i in range(nu):
            b=2*math.pi*i/nu; am=math.pi
            if x0 is not None:
                e=(x0+.12*L*noise.noise(Vector((math.cos(b)*1.5+seed,math.sin(b)*1.5,seed*.7))))/(L/2); am=math.acos(-math.copysign(abs(e)**(1/.9),e))
            a=am*j/nv; x=-math.copysign(abs(math.cos(a))**.9,math.cos(a)); r=max(0,math.sin(a))**.90*(1-.10*x)
            p=Vector((x*(L/2+off),r*math.cos(b)*(Wd/2+off),r*math.sin(b)*(Hh/2+off)))
            d=noise.noise(p*3.6+Vector((seed*7,0,0)))*.020
            # long skin folds run stem to tip
            q=Vector((x*.9+seed*3,math.cos(b)*2.6,math.sin(b)*2.6)); fold=max(0,.30-abs(noise.noise(q)))/.30; fold2=max(0,.25-abs(noise.noise(Vector((x*1.6+seed,math.cos(b)*6,math.sin(b)*6)))))/.25
            d-=(wr*fold**2+wr*.38*fold2**2)*r + soft*(0 if wr else 1)*fold**2*r
            n=Vector((p.x*.35,p.y,p.z)); p+=(n.normalized() if n.length>1e-6 else n)*d
            p.y+=hb*((x*x)-.35); v.append(p)
    for j in range(nv):
        for i in range(nu): f.append((j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i))
    return v,f
def curve(name,pts,r,m,cyc=False):
    c=bpy.data.curves.new(name,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=4; s=c.splines.new('NURBS'); s.points.add(len(pts)-1)
    for a,b in zip(s.points,pts): a.co=(*b,1)
    s.use_endpoint_u=True; s.order_u=4; c.materials.append(m); o=bpy.data.objects.new(name,c); col.objects.link(o); return o
def piece(kind,seed,L=.42,Wd=.215,Hh=.20):
    """origin at bottom. kinds: dark, milk, pist, half, date"""
    from mathutils.bvhtree import BVHTree
    os=[]; bvh=[None]; Wd*=.90; Hh*=.92
    def top(x,y,o=.004):
        h=bvh[0].ray_cast(Vector((x,y+(.035*(1 if seed%2 else -1))*((2*x/L)**2-.35),1)),Vector((0,0,-1))); return (h[0].z if h[0] else 0)+o
    def ty(x,y): return y+(.035*(1 if seed%2 else -1))*((2*x/L)**2-.35)
    if kind in('half','date'):
        v,f=ell(L,Wd,Hh,seed,wr=.018); os.append(add('Date',v,f,[fruit]))
        # button calyx with three lobes and a stem stub
        yy=.035*(1 if seed%2 else -1)*.65; c=[];q=[];R1,A=8,36
        for r in range(R1+1):
            for k in range(A):
                an=2*math.pi*k/A; rad=.037*(r/R1)*(1+.16*math.cos(3*an)*(r/R1)); c.append((L/2+.020-.034*(r/R1)**2.2,yy+rad*math.cos(an),rad*math.sin(an)))
        q=[(r*A+k,r*A+(k+1)%A,(r+1)*A+(k+1)%A,(r+1)*A+k) for r in range(R1) for k in range(A)]
        os.append(add('Calyx',c,q,[cap])); z=os[-1].modifiers.new('s','SOLIDIFY'); z.thickness=.007
        os.append(curve('Stem',[(L/2+.012,yy,0),(L/2+.03,yy,.002),(L/2+.045,yy+.004,.006),(L/2+.055,yy+.006,.01)],.009,cap)); os[-1].data.use_fill_caps=True
    if kind=='half':
        v,f=ell(L,Wd,Hh,seed,x0=.02,off=.013,wr=.010); o=add('Shell',v,f,[dark]); m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.014; m.offset=-1
        b=o.modifiers.new('b','SUBSURF'); b.levels=b.render_levels=1; os.append(o)
    if kind in('dark','milk','pist'):
        v,f=ell(L,Wd,Hh,seed,off=.006,soft=.010); bvh[0]=BVHTree.FromPolygons(v,f); os.append(add('Choc',v,f,[milk if kind=='milk' else dark]))
    if kind in('dark','milk'):
        pts=[];n=R.choice((5,6))
        for i in range(n*2):
            x=-L*.40+L*.8*(i+R.uniform(-.28,.28)*(0<i<n*2-1))/(n*2-1); y=(1 if i%2 else -1)*Wd*R.uniform(.24,.37)*math.sqrt(max(.05,1-(2*x/L)**2)); 
            for t in(.0,.5): pts.append((x+t*L*.8/(n*2-1),ty(x,y*(1-2*t)),top(x,y*(1-2*t),.004)))
        os.append(curve('Drizzle',pts,.0065,milk if kind=='dark' else dark))
    if kind=='pist':
        bm=bmesh.new()
        for _ in range(110):
            x=R.gauss(0,L*.17); y=R.gauss(0,Wd*.17)
            if (2*x/L)**2+(2*y/Wd)**2>.72: continue
            r=R.uniform(.006,.017); g=bmesh.ops.create_icosphere(bm,subdivisions=1,radius=r)
            M=Matrix.Translation((x,ty(x,y),top(x,y,.002)))@Matrix.Rotation(R.random()*6,4,Vector((R.random(),R.random(),R.random()+.1)).normalized())@Matrix.Diagonal((R.uniform(.7,1.6),R.uniform(.6,1),R.uniform(.5,1),1))
            bmesh.ops.transform(bm,matrix=M,verts=g['verts'])
        me=bpy.data.meshes.new('crumb'); bm.to_mesh(me); bm.free(); me.materials.append(pist); o=bpy.data.objects.new('Crumbs',me); col.objects.link(o); os.append(o)
    for o in os: o.location.z+=Hh/2
    return group('Piece',os)
def put(p,x,y,z,rz=0,rx=0,ry=0): p.location=(x,y,z); p.rotation_euler=(rx,ry,rz); return p
# ---------- packaging
def openbox(loc,rot=0,kinds=('half','dark','pist','milk')):
    sx,sy,sz,t=2.4,1.8,.42,.035; os=[box('Floor',sx,sy,t,brownp)]
    for x in(-1,1): os.append(box('SideX',t,sy,sz,brownp,(x*(sx-t)/2,0,0),.008))
    for y in(-1,1): os.append(box('SideY',sx-2*t,t,sz,brownp,(0,y*(sy-t)/2,0),.008))
    nx,ny=4,3; ix,iy=sx-2*t,sy-2*t; h=.27
    os.append(box('Gold base',ix,iy,.02,goldp,(0,0,t),.004))
    for i in range(1,nx): os.append(box('DivX',.018,iy,h,goldp,(-ix/2+ix*i/nx,0,t),.004))
    for j in range(1,ny): os.append(box('DivY',ix,.018,h,goldp,(0,-iy/2+iy*j/ny,t),.004))
    n=0
    for j in range(ny):
        for i in range(nx):
            k=kinds[(i+j*1)%len(kinds)]; p=piece(k,n+1,L=.50,Wd=.27,Hh=.25); n+=1
            put(p,-ix/2+ix*(i+.5)/nx,-iy/2+iy*(j+.5)/ny,t+.05,math.radians(32)+R.uniform(-.06,.06)); os.append(p)
    return group('Gift box base',os,loc,(0,0,rot))
def lid(loc,rot):
    m=printed('Lid print','lid',.6,deboss='pat')
    o=box('Lid',2.46,1.86,.30,brownp,face='top',fm=m,bev=.012)
    return group('Gift box lid',[o],loc,rot)
def pouch(art,loc,rot=0,metal=0,w=1.3,h=1.95):
    nu,nv=90,130; v=[];uv=[];f=[];fm=[]; D=.30
    m=printed('Pouch '+art,art,.42,metal,foil=(metal==0),grain=.05)
    for s in(-1,1):
        for j in range(nv+1):
            t=j/nv
            prof=min(1,((1-t-.075)/.62)) if t<.925 else 0; prof=max(prof,0); prof=math.sin(prof*math.pi/2)**.85
            for i in range(nu+1):
                u=2*i/nu-1; a=max(0,1-(abs(u)/.955)**2.6)
                y=D*prof*a**.62*(1-.12*(1-t)*0)
                # gentle film creases, strongest near seals
                cre=(.022*noise.noise(Vector((u*2.2,t*3.2,s*4)))+.012*noise.noise(Vector((u*5+t*4,t*5,s*9))))*prof*a**.4
                y+=cre
                if t>.925: y=.004+.003*math.sin(t*900)
                x=u*w/2*(1-.035*prof*(1-abs(2*t-1)**2)); z=t*h
                # rounded doypack base: front/back sag in centre
                z+=.035*(1-t)**6*(abs(u)**2)
                v.append((x,s*max(y,.003),z)); uv.append(((u+1)/2 if s<0 else (1-u)/2,t))
        base=(0 if s<0 else (nu+1)*(nv+1))
        for q in grid(nu,nv): f.append(tuple(base+k for k in (q if s<0 else q[::-1])))
    n=(nu+1)*(nv+1); f+= [(i,i+1,n+i+1,n+i)[::-1] for i in range(nu)]
    f+= [(nv*(nu+1)+i,nv*(nu+1)+i+1,n+nv*(nu+1)+i+1,n+nv*(nu+1)+i) for i in range(nu)]
    for e in(0,nu): f+=[(j*(nu+1)+e,(j+1)*(nu+1)+e,n+(j+1)*(nu+1)+e,n+j*(nu+1)+e) for j in range(nv)]
    o=add('Pouch '+art,v,f,[m],uv); return group('Pouch',[o],loc,(0,0,rot))
def flow(art,loc,rot=(0,0,0),metal=0,w=1.0,h=.46,D=.15):
    """single-piece flow pack lying on its back; crimped serrated ends"""
    nu,nv=260,90; v=[];uv=[];f=[]
    m=printed('Flowpack '+art,art,.30,metal,foil=(metal==0),grain=.04)
    for s in(1,-1):
        for j in range(nv+1):
            t=2*j/nv-1
            for i in range(nu+1):
                u=2*i/nu-1; e=abs(u); seal=.82
                if e>seal: P=0
                else: P=(1-(e/seal)**3.4)**.62
                a=max(0,1-abs(t)**2.4)**.6
                z=D*P*a*(1 if s>0 else .55)
                g=max(0,min(1,(e-.35)/.45))*(1 if e<seal else 0)
                z+=P**.5*a*(.026*g*noise.noise(Vector((t*7+3*math.copysign(1,u),u*2.0,s*5)))*1.5+.010*noise.noise(Vector((t*3,u*4,s*3+7))))
                if e>seal: z=(.0035 if s>0 else -.0035)+.006*math.sin((e-seal)*w/2*2*math.pi/.016)*min(1,(e-seal)*60)
                x=u*w/2; 
                if e==1: x-=math.copysign(.012,u)*(j%6)/5 if False else math.copysign(.011*abs((j%6)-3)/3,u)
                y=t*h/2*(1-.10*P*(1-.3*e))
                v.append((x,y,z)); uv.append(((u+1)/2,(t+1)/2))
        b=0 if s>0 else (nu+1)*(nv+1)
        for q in grid(nu,nv): f.append(tuple(b+k for k in (q if s>0 else q[::-1])))
    o=add('Flowpack '+art,v,f,[m],uv); o.location.z=D*.55
    return group('Single flow pack',[o],loc,rot)
def torn(art,loc,rz,metal=0):
    """opened wrapper: tube with torn mouth, piece sliding out"""
    nu,nv=150,120;v=[];uv=[];f=[];w,h,D=1.0,.46,.15
    m=printed('Flowpack open','%s'%art,.30,metal,foil=(metal==0),grain=.04)
    for j in range(nv):
        a=2*math.pi*j/nv
        for i in range(nu+1):
            p=i/nu; end=.50+.030*noise.noise(Vector((math.cos(a)*2.5,math.sin(a)*2.5,2)))+.016*(1-abs((j%10)/5-1)); u=-1+p*(1+2*end-.0)
            e=-u; 
            if e>.82: P=0
            else: P=(1-(max(e,0)/.82)**3.4)**.62
            sq=lambda q,k: math.copysign(abs(q)**k,q)
            y=sq(math.cos(a),.75)*h/2*(1-.12*P); z=sq(math.sin(a),.9)*(D*P*(1 if math.sin(a)>0 else .55))
            z+=P*.030*noise.noise(Vector((math.cos(a)*3.5,u*2.4,math.sin(a)*2)))
            fl=max(0,p-.86)/.14; z+=math.sin(a)*.03*fl; y+=math.cos(a)*.02*fl
            if e>.82: z=math.copysign(.0035,math.sin(a))+.006*math.sin((e-.82)*w/2*2*math.pi/.016)
            v.append((u*w/2,y,z)); uv.append(((u+1)/2,y/h+.5))
    for j in range(nv):
        for i in range(nu): f.append((j*(nu+1)+i,j*(nu+1)+i+1,((j+1)%nv)*(nu+1)+i+1,((j+1)%nv)*(nu+1)+i)[::-1])
    inner=mat('Foil inside','#d9c08c',.25,1)
    o=add('Open pack',v,f,[m,inner],uv); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.005; s.offset=-1; s.material_offset=1; o.location.z=D*.55
    p=piece('half',5,L=.62,Wd=.30,Hh=.235); p.location=(.46,0,-.0); p.rotation_euler=(0,0,0)
    return group('Opened single pack',[o,p],loc,(0,0,rz))
def sleeve(loc,rot=0,slide=.0):
    m=printed('Sleeve print','slv',.36,1,foil=False,grain=.1); gm=mat('Sleeve gold','#c2944a',.36,1,bump=(90,.1,(1,1,1)))
    os=[box('Sleeve',1.8,.36,.64,gm,face='front',fm=m,bev=.01)]
    return group('Sleeve box',os,loc,(0,0,rot))
def bag(loc,rot=0):
    m=printed('Bag print','bag',.62); w,d,h=2.1,.8,2.55
    v=[(-w/2,-d/2,0),(w/2,-d/2,0),(w/2,-d/2,h),(-w/2,-d/2,h),(-w/2,d/2,0),(w/2,d/2,0),(w/2,d/2,h),(-w/2,d/2,h),(-w/2+.05,0,0),(-w/2+.09,0,h),(w/2-.05,0,0),(w/2-.09,0,h)]
    o=add('Bag',v,[(0,1,2,3),(5,4,7,6),(4,8,9,7),(8,0,3,9),(1,10,11,2),(10,5,6,11),(0,4,5,1)],[brownp,m],smooth=False,fm=[1,1,0,0,0,0,0])
    u=o.data.uv_layers.new(name='UVMap')
    for p in o.data.polygons[:2]:
        for li,c in zip(p.loop_indices,[(0,0),(1,0),(1,1),(0,1)]): u.data[li].uv=c
    s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.014; bv=o.modifiers.new('b','BEVEL'); bv.width=.006; bv.segments=2
    rope=mat('Cord','#c2944a',.6,.2,bump=(60,.8,(1,1,6))); os=[o]
    for s in(-1,1):
        y=s*(d/2-.02)
        os.append(curve('Handle',[(-.42,y,h-.12),(-.42,y,h+.1),(-.36,y,h+.55),(0,y+s*.03,h+.82),(.36,y,h+.55),(.42,y,h+.1),(.42,y,h-.12)],.022,rope))
    return group('Gift bag',os,loc,(0,0,rot))
def carry(art,loc,rot=0,metal=0,seed=0,w=1.8,h=3.4,D=.34):
    m=printed('Carry '+art,art,.30,metal,foil=(metal==0),grain=.05)
    plain=mat('Carry film '+art,'#c2944a' if metal else '#26120b',.30,metal,spec=.35)
    nu,ns,nv=110,24,190; v=[];uv=[];f=[];fm=[]
    ss=lambda x:x*x*(3-2*x)
    N=2*(nu+ns)
    for j in range(nv+1):
        t=j/nv; k=ss(min(1,max(0,(.86-t)/.62))); d=max(.014,D*k*(.93+.07*min(1,t/.06))); g=math.sqrt(max(0,D*D-min(d,D)**2))*.96+.03*k
        full=k**.6*min(1,t/.05+.15)
        def P(x,y,face):
            q=Vector((x*1.5+seed*5,t*3.0,face*3)); 
            dy=(.085*noise.noise(q)+.022*noise.noise(Vector((x*2.6+t*4+seed,t*5-x*2,face*7))))*full
            ed=abs(2*x/w)**3; dy+=(.022*math.sin((t*9+abs(x)*3.2+noise.noise(q*2)*1.6)*4)*ed*noise.noise(Vector((t*4,seed,face))))*2*full
            bul=.09*k*(1-(2*x/w)**2)*math.sin(math.pi*min(1,t/.8))
            sway=.030*math.sin(x*2.4+seed)*max(0,t-.7)/.3
            return (x*(1-.025*k), y+math.copysign(bul+dy,y) *1+sway, t*h+.02*max(0,t-.8)/.2*math.cos(x*3+seed))
        for i in range(nu): x=-w/2+w*i/nu; v.append(P(x,-d,1)); uv.append((x/w+.5,t))
        for i in range(ns): 
            c=i/ns; y=-d+2*d*c; f_=1-abs(2*c-1); x=w/2-g*f_; y*=(1-.75*min(1,f_*8)) if c else 1; p=P(w/2,1e-6,1); v.append((x*(1-.025*k),y+.030*math.sin(x*2.4+seed)*max(0,t-.7)/.3,p[2])); uv.append((1,t))
        for i in range(nu): x=w/2-w*i/nu; v.append(P(x,d,2)); uv.append((x/w+.5,t))
        for i in range(ns): 
            c=i/ns; y=d-2*d*c; f_=1-abs(2*c-1); x=-w/2+g*f_; y*=(1-.75*min(1,f_*8)) if c else 1; p=P(-w/2,1e-6,1); v.append((x*(1-.025*k),y+.030*math.sin(x*2.4+seed)*max(0,t-.7)/.3,p[2])); uv.append((0,t))
    for j in range(nv):
        for i in range(N):
            # leave the die-cut handle open on front and back
            f.append((j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i)); fm.append(0 if i<nu else 1)
    o=add('Carry bag '+art,v,f,[m,plain],uv,fm=fm)
    # die-cut slot
    me=o.data; bm=bmesh.new(); bm.from_mesh(me)
    cx,cz,rw,rr=0,h*(1-150/1700),.38,.12; pts=[]
    for q in range(20): a=-math.pi/2+math.pi*q/19; pts.append((cx+rw-rr+rr*math.cos(a),cz+rr*math.sin(a)))
    for q in range(20): a=math.pi/2+math.pi*q/19; pts.append((cx-rw+rr+rr*math.cos(a),cz+rr*math.sin(a)))
    for (x1,z1),(x2,z2) in zip(pts,pts[1:]+pts[:1]):
        dn=Vector((z2-z1,0,-(x2-x1)))
        if dn.length<1e-6: continue
        near=[e for e in bm.faces if abs(e.calc_center_median().x)<rw+.05 and abs(e.calc_center_median().z-cz)<rr+.06]
        ge=set(near)|{x for q in near for x in q.edges}|{x for q in near for x in q.verts}
        bmesh.ops.bisect_plane(bm,geom=list(ge),plane_co=(x1,0,z1),plane_no=dn.normalized(),dist=1e-5)
    def inside(c):
        x=max(0,abs(c.x)-(rw-rr)); return math.hypot(x,c.z-cz)<rr*.999
    bmesh.ops.delete(bm,geom=[q for q in bm.faces if inside(q.calc_center_median())],context='FACES')
    bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth=True
    so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.004
    # heat-seal fin and floor
    return group('Carry bag',[o,box('Bag floor',w*.95,2*D*.9,.01,plain,(0,0,.004),.002)],loc,(0,0,rot))
def slab(sx,sy,sz,loc,c,r=.5):
    r=min(r,sx/2-.01,sy/2-.01); vs=[]
    for q,(cx,cy) in enumerate(((sx/2-r,sy/2-r),(-sx/2+r,sy/2-r),(-sx/2+r,-sy/2+r),(sx/2-r,-sy/2+r))):
        for i in range(25): a=q*math.pi/2+i*math.pi/48; vs.append((cx+r*math.cos(a),cy+r*math.sin(a),0))
    bm=bmesh.new(); fc=bm.faces.new([bm.verts.new(p) for p in vs]); e=bmesh.ops.extrude_face_region(bm,geom=[fc]); bmesh.ops.translate(bm,vec=(0,0,sz),verts=[x for x in e['geom'] if isinstance(x,bmesh.types.BMVert)])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    ed=[x for x in bm.edges if x.verts[0].co.z>sz-1e-4 and x.verts[1].co.z>sz-1e-4]
    bmesh.ops.bevel(bm,geom=ed,offset=.03,segments=4,affect='EDGES',profile=.5)
    me=bpy.data.meshes.new('Slab'); bm.to_mesh(me); bm.free(); me.materials.append(mat('Slab',c,.6,spec=.3))
    for p in me.polygons: p.use_smooth=True
    o=bpy.data.objects.new('Slab',me); o.location=loc; col.objects.link(o); o.modifiers.new('w','WEIGHTED_NORMAL'); return o
# ---------- stage
def stage(c='#b5916a',back=4.2,curveR=1.8):
    pts=[(-9.,0)]+[(back,0)]+[(back+curveR*math.sin(a),curveR-curveR*math.cos(a)) for a in np.linspace(.08,math.pi/2,24)]+[(back+curveR,14)]
    v=[];f=[]
    for y,z in pts: v+=[(-16,y,z),(16,y,z)]
    for i in range(len(pts)-1): f.append((2*i,2*i+1,2*i+3,2*i+2))
    add('Backdrop',v,f,[mat('Backdrop',c,.75,spec=.25)])
def area(loc,target,size,power,c=(1,.93,.84),sy=None):
    d=bpy.data.lights.new('L','AREA'); d.energy=power; d.color=c; d.size=size
    if sy: d.shape='RECTANGLE'; d.size_y=sy
    o=bpy.data.objects.new('L',d); o.location=loc; o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); col.objects.link(o)
def cam(loc,target,lens,f=None,focus=None):
    c=bpy.data.cameras.new('C'); o=bpy.data.objects.new('C',c); o.location=loc; o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); c.lens=lens; col.objects.link(o); sc.camera=o
    if f: c.dof.use_dof=True; c.dof.aperture_fstop=f; c.dof.focus_distance=(Vector(focus or target)-Vector(loc)).length
def world(s=.35):
    w=bpy.data.worlds.new('W'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(1,.93,.84,1); w.node_tree.nodes['Background'].inputs[1].default_value=s
def plinth(sx,sy,sz,loc,c='#a07a52'): return box('Plinth',sx,sy,sz,mat('Plinth',c,.7,spec=.3),loc,.02)
world()
exec(open('/tmp/claude-0/s/149267240311/scratchpad/shots.py').read())
if OUT.endswith('.fbx'):
    for m in bpy.data.materials:
        if not m.use_nodes: continue
        n=m.node_tree.nodes; l=m.node_tree.links; p=n['Principled BSDF']
        for k in('Normal','Base Color','Metallic','Roughness'):
            for x in list(p.inputs[k].links): l.remove(x)
        for t in n:
            if t.type=='TEX_IMAGE' and t.image.name.endswith('_col.png'):
                l.new(t.outputs[0],p.inputs['Base Color'])
            if t.type=='TEX_IMAGE' and t.image.name.endswith('_mask.png') and not t.image.name.startswith('pat') and p.inputs['Metallic'].default_value<.5: l.new(t.outputs[0],p.inputs['Metallic'])
    bpy.ops.export_scene.fbx(filepath=OUT,path_mode='COPY',embed_textures=True,use_mesh_modifiers=True,object_types={'EMPTY','MESH','OTHER'},global_scale=.1)
    bpy.ops.export_scene.gltf(filepath=OUT[:-4]+'.glb',export_apply=True,export_image_format='JPEG')
    sys.exit()
sc.render.engine='CYCLES'; sc.cycles.samples=SPP; sc.cycles.use_denoising=True; sc.cycles.denoiser='OPENIMAGEDENOISE'; sc.cycles.adaptive_threshold=.02; sc.cycles.max_bounces=8
sc.render.resolution_x=W; sc.render.resolution_y=H; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=EXP
sc.render.filepath=OUT; sc.render.image_settings.file_format='PNG'
bpy.ops.render.render(write_still=True)
