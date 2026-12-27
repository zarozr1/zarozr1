import os;HERE=os.path.dirname(os.path.abspath(__file__))
import bpy,math,json,sys,random
from mathutils import Vector
from fontTools.svgLib.path import parse_path
from fontTools.pens.recordingPen import DecomposingRecordingPen,RecordingPen
W=json.load(open('v/words.json'))
FPS=30
def hexc(h,a=1):
    h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in(0,2,4)]
    return tuple((x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4) for x in c)+(a,)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene;col=sc.collection
_m={}
def mat(c,rough=.45,metal=0,emit=0,name=None,coat=0):
    k=(c,rough,metal,emit,coat,name)
    if k in _m:return _m[k]
    m=bpy.data.materials.new(name or c);m.use_nodes=True
    b=m.node_tree.nodes['Principled BSDF'];i=b.inputs
    i['Base Color'].default_value=hexc(c);i['Roughness'].default_value=rough;i['Metallic'].default_value=metal
    i['Coat Weight'].default_value=coat
    if emit or name:
        i['Emission Color'].default_value=hexc(c);i['Emission Strength'].default_value=emit
    _m[k]=m;return m
def emat(m):return m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
def img(path,emit=1.0,name=None):
    m=bpy.data.materials.new(name or path);m.use_nodes=True;n=m.node_tree
    t=n.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(HERE+'/'+path if not path.startswith('/') else path);t.extension='EXTEND'
    b=n.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(0.004,.004,.006,1);b.inputs['Roughness'].default_value=.18
    n.links.new(t.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=emit
    return m
def empty(p=None,loc=(0,0,0)):
    o=bpy.data.objects.new('e',None);col.objects.link(o);o.location=loc;o.parent=p;return o
def add(me,m,p,loc,rot=(0,0,0)):
    o=bpy.data.objects.new('o',me);col.objects.link(o)
    if m:me.materials.append(m)
    o.parent=p;o.location=loc;o.rotation_euler=rot;return o
def box(w,h,d,m,p=None,loc=(0,0,0),r=.08,seg=5,rot=(0,0,0),round2=None):
    """w=x h=z d=y; r=edge bevel; round2=corner radius in the front plane"""
    import bmesh
    me=bpy.data.meshes.new('b');bm=bmesh.new();bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts:v.co=Vector((v.co.x*w,v.co.y*d,v.co.z*h))
    if round2:
        e=[e for e in bm.edges if abs(e.verts[0].co.y-e.verts[1].co.y)>1e-6]
        bmesh.ops.bevel(bm,geom=e,offset=round2,segments=10,profile=.5,affect='EDGES')
    if r:
        r=min(r,d*.49,w*.49,h*.49)
        e=[e for e in bm.edges if len(e.link_faces)==2 and e.calc_face_angle()>.6]
        bmesh.ops.bevel(bm,geom=e,offset=r,segments=seg,profile=.5,affect='EDGES')
    for f in bm.faces:f.smooth=True
    bm.to_mesh(me);bm.free()
    o=add(me,m,p,loc,rot)
    md=o.modifiers.new('wn','WEIGHTED_NORMAL');md.keep_sharp=True
    return o
def cyl(r,h,m,p=None,loc=(0,0,0),axis='y',bev=.02,n=48,r2=None):
    import bmesh
    me=bpy.data.meshes.new('c');bm=bmesh.new()
    bmesh.ops.create_cone(bm,cap_ends=True,segments=n,radius1=r,radius2=r if r2 is None else r2,depth=h)
    if bev:
        e=[e for e in bm.edges if len(e.link_faces)==2 and e.calc_face_angle()>.8]
        bmesh.ops.bevel(bm,geom=e,offset=min(bev,h*.45,r*.45),segments=3,profile=.5,affect='EDGES')
    for f in bm.faces:f.smooth=True
    bm.to_mesh(me);bm.free()
    o=add(me,m,p,loc,{'y':(math.pi/2,0,0),'z':(0,0,0),'x':(0,math.pi/2,0)}[axis])
    o.modifiers.new('wn','WEIGHTED_NORMAL');return o
def ball(r,m,p=None,loc=(0,0,0),s=(1,1,1)):
    import bmesh
    me=bpy.data.meshes.new('s');bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=32,v_segments=20,radius=r)
    for f in bm.faces:f.smooth=True
    bm.to_mesh(me);bm.free();o=add(me,m,p,loc);o.scale=s;return o
def plane(w,h,m,p=None,loc=(0,0,0),rc=0):
    """front-facing (-y) textured plane with rounded corners"""
    pts=[]
    if rc:
        for cx,cz,a in((w/2-rc,h/2-rc,0),(-w/2+rc,h/2-rc,90),(-w/2+rc,-h/2+rc,180),(w/2-rc,-h/2+rc,270)):
            for i in range(9):
                t=math.radians(a+i*11.25);pts.append((cx+rc*math.cos(t),cz+rc*math.sin(t)))
    else:pts=[(w/2,h/2),(-w/2,h/2),(-w/2,-h/2),(w/2,-h/2)]
    me=bpy.data.meshes.new('p');pts=pts[::-1] 
    me.from_pydata([(x,0,z) for x,z in pts],[],[list(range(len(pts)))][:1]);uv=me.uv_layers.new()
    for l in me.loops:
        x,z=pts[l.vertex_index];uv.data[l.index].uv=(x/w+.5,z/h+.5)
    me.update();return add(me,m,p,loc)
def svg(d,size,m,p=None,loc=(0,0,0),depth=.04,by='w',bev=.006,holes=True):
    pen=DecomposingRecordingPen({}) ;pen=RecordingPen();parse_path(d,pen)
    cu=bpy.data.curves.new('svg','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.resolution_u=10
    subs=[];cur=None
    for op,a in pen.value:
        if op=='moveTo':cur=[[a[0],None,None]];subs.append(cur)
        elif op=='lineTo':cur.append([a[0],None,None])
        elif op=='curveTo':
            cur[-1][2]=a[0];cur.append([a[2],a[1],None])
        elif op=='qCurveTo':
            p0=cur[-1][0];q,e=a[0],a[-1]
            c1=tuple(p0[i]+2/3*(q[i]-p0[i]) for i in(0,1));c2=tuple(e[i]+2/3*(q[i]-e[i]) for i in(0,1))
            cur[-1][2]=c1;cur.append([e,c2,None])
    xs=[q[0][0] for s in subs for q in s];ys=[q[0][1] for s in subs for q in s]
    cx,cy=(min(xs)+max(xs))/2,(min(ys)+max(ys))/2;w,h=max(xs)-min(xs),max(ys)-min(ys);k=size/(w if by=='w' else h)
    T=lambda q:((q[0]-cx)*k,-(q[1]-cy)*k,0)
    inside=lambda q,b:b[0]<=q[0]<=b[2] and b[1]<=q[1]<=b[3]
    good=[]
    for s in subs:
        if len(s)>1 and math.dist(s[0][0],s[-1][0])<1e-3*w:s[0][1]=s[-1][1];s.pop()
        if len(s)<3 and not any(q[1] for q in s):continue
        X=[q[0][0] for q in s];Y=[q[0][1] for q in s];good.append((s,(min(X),min(Y),max(X),max(Y))))
    good.sort(key=lambda g:-(g[1][2]-g[1][0])*(g[1][3]-g[1][1]))
    groups=[]
    for s,b in good:
        for G in groups:
            B=G[0][1]
            if B[0]<b[0] and B[1]<b[1] and B[2]>b[2] and B[3]>b[3] and holes:G.append((s,b));break
        else:groups.append([(s,b)])
    root=empty(p,loc);root.rotation_euler=(math.pi/2,0,0);bpy.data.curves.remove(cu)
    for G in groups:
        cu=bpy.data.curves.new('svg','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.resolution_u=10
        for s,_ in G:
            sp=cu.splines.new('BEZIER');sp.bezier_points.add(len(s)-1);sp.use_cyclic_u=True
            for b,q in zip(sp.bezier_points,s):
                b.handle_left_type=b.handle_right_type='FREE';b.co=T(q[0]);b.handle_left=T(q[1] or q[0]);b.handle_right=T(q[2] or q[0])
        cu.extrude=depth/2;cu.bevel_depth=bev;cu.bevel_resolution=1
        add(cu,m,root,(0,0,0))
    return root
_f={}
def text(s,size,m,p=None,loc=(0,0,0),w=800,depth=.06,align='CENTER',bev=.006):
    cu=bpy.data.curves.new('t','FONT');cu.body=s;cu.size=size
    if w not in _f:_f[w]=bpy.data.fonts.load(HERE+f'/inter{w}.ttf')
    cu.font=_f[w];cu.align_x=align;cu.align_y='CENTER';cu.extrude=depth/2;cu.bevel_depth=bev;cu.resolution_u=6
    return add(cu,m,p,loc,(math.pi/2,0,0))
def cable(m,r=.055,n=24):
    cu=bpy.data.curves.new('cab','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=4
    s=cu.splines.new('POLY');s.points.add(n-1);s.use_smooth=True;return add(cu,m,None,(0,0,0))
def set_cable(o,a,b,c,d):
    P=o.data.splines[0].points;n=len(P)
    for i,q in enumerate(P):
        t=i/(n-1);u=1-t
        q.co=tuple(u**3*a[k]+3*u*u*t*b[k]+3*u*t*t*c[k]+t**3*d[k] for k in range(3))+(1,)
def path_d(f):
    import re;return re.findall(r'<path[^>]*? d="([^"]+)"',open(HERE+'/'+f).read())
NOKIA=path_d('logo/nokia.svg')[0];APPLE=path_d('logo/apple.svg')[0]
# easing
def cl(x,a=0,b=1):return max(a,min(b,x))
def P(t,a,b):return cl((t-a)/(b-a))
def ss(x):return x*x*(3-2*x)
def io(x):return 4*x**3 if x<.5 else 1-(-2*x+2)**3/2
def out(x):return 1-(1-x)**3
def back(x,s=1.7):return 1+(s+1)*(x-1)**3+s*(x-1)**2
def spr(t,f=3.2,d=6):return 0 if t<=0 else 1-math.exp(-d*t)*math.cos(2*math.pi*f*t)
def lp(a,b,x):return a+(b-a)*x
def kick(t,t0,f=4,d=7):return 0 if t<t0 else math.exp(-d*(t-t0))*math.sin(2*math.pi*f*(t-t0))
def wt(word,n=0,e=False):
    h=[x for x in W if x['w'].strip('.,?!').lower()==word.lower()];return h[n]['e' if e else 's']
