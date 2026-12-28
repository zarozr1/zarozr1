import bpy,math,sys,time
import numpy as np
from mathutils import Vector,noise
K,SEED,PR=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]); ROOT='/tmp/claude-0/s/149267240311/scratchpad/'
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
v=[];f=[];uv=[];air=[];pin=[];ix={}; N=lambda *a: noise.noise(Vector(a))
def V(k,p,u,a=True,pn=False):
    if k not in ix:
        ix[k]=len(v); v.append(p); uv.append(u)
        if a: air.append(ix[k])
        if pn: pin.append(ix[k])
    return ix[k]
if K=='flow':
    SC=4; w,h,seal,nx,ny=4,1.84,.36,130,60; FR=24
    def q(i,j,s):
        x=(i/nx-.5)*w;y=(j/ny-.5)*h; e=abs(x)>=w/2-seal-1e-6 or j in(0,ny)
        return V((i,j,0 if e else s),(x,y,0 if e else s*(.004+.003*N(x*2,y*2,SEED))),(i/nx,j/ny),not e)
    seen=set()
    for s in(1,-1):
        for j in range(ny):
            for i in range(nx):
                a=(q(i,j,s),q(i+1,j,s),q(i+1,j+1,s),q(i,j+1,s)); a=a if s>0 else a[::-1]
                if frozenset(a) in seen: continue
                seen.add(frozenset(a)); f.append(a)
if K=='pouch':
    SC=2.5; w,h=1.3*SC,1.95*SC; nx,nz=100,130; FR=26; ss,st=.05*SC,.15*SC; Db=.30*SC
    def q(i,j,s):
        x=(i/nx-.5)*w; z=j/nz*h; t=j/nz; e=abs(x)>=w/2-ss or z>=h-st
        u=min(1,abs(x)/(w/2-ss)); lens=(1-u**2.2)
        fall=max(0,(1-t/(1-.15*SC/h*1.0)))**.75; y=0 if e else s*(Db*lens*fall+.006+(.030*N(x*1.3,z*1.6,SEED+s)+.012*N(x*4,z*3,SEED-s))*min(1,j/12)*lens)
        x*=1-.05*fall; z+=.07*SC*(u**2)*max(0,1-t/.12)**2*.5
        return V((i,j,0 if e else s),(x,y,z),((i/nx) if s<0 else 1-i/nx,j/nz),not e and j>0,j==0 or j>=nz-3)
    seen=set()
    for s in(-1,1):
        for j in range(nz):
            for i in range(nx):
                a=(q(i,j,s),q(i+1,j,s),q(i+1,j+1,s),q(i,j+1,s)); a=a if s<0 else a[::-1]
                if frozenset(a) in seen: continue
                seen.add(frozenset(a)); f.append(a)
if K=='carry':
    SC=1.5; w,h,D=1.8*SC,3.4*SC,.34*SC; nu,ns,nv=72,16,120; T=2*(nu+ns); FR=26
    sm=lambda x:x*x*(3-2*x)
    def pt(i,t):
        k=sm(min(1,max(0,(.84-t)/.64))); d=max(.012,D*k); gi=math.sqrt(max(0,D*D-min(d,D)**2))*.97; i%=T; sway=.05*math.sin(1.4*0+SEED)*0
        if i<nu: x=-w/2+w*i/nu;y=-d;u=x/w+.5
        elif i<nu+ns: c=(i-nu)/ns;y=-d+2*d*c;x=w/2-gi*(1-abs(2*c-1));u=1; y*=1 if c==0 else (1-.6*min(1,(1-abs(2*c-1))*6)*(1-k))
        elif i<2*nu+ns: x=w/2-w*(i-nu-ns)/nu;y=d;u=x/w+.5
        else: c=(i-2*nu-ns)/ns;y=d-2*d*c;x=-w/2+gi*(1-abs(2*c-1));u=0; y*=1 if c==0 else (1-.6*min(1,(1-abs(2*c-1))*6)*(1-k))
        y+=.05*math.sin(x*1.5+SEED)*max(0,t-.72)/.28 + (.05*N(x*1.4,t*5,SEED+y)+.02*N(x*3,t*11,SEED+y))*k*(1-(2*x/w)**4)*min(1,t/.06)
        return (x,y,t*h),u
    def q(i,j):
        t=j/nv;p,u=pt(i,t); return V((i%T,j),p,(u,t),t<.84 and j>0,t>=.875 or j==0)
    for j in range(nv):
        for i in range(T): f.append((q(i,j),q(i+1,j),q(i+1,j+1),q(i,j+1)))
me=bpy.data.meshes.new('p');me.from_pydata(v,[],f);o=bpy.data.objects.new('p',me);sc.collection.objects.link(o)
o.vertex_groups.new(name='air').add(air,1,'REPLACE')
if pin: o.vertex_groups.new(name='pin').add(pin,1,'REPLACE')
c=o.modifiers.new('c','CLOTH');S=c.settings;S.quality=4;S.mass=.05;st={'flow':25,'pouch':25,'carry':30}[K];S.tension_stiffness=S.compression_stiffness=st;S.shear_stiffness=st*.6;S.bending_stiffness={'flow':.01,'pouch':.03,'carry':.02}[K];S.tension_damping=S.compression_damping=10;S.air_damping=3
S.use_pressure=True;S.uniform_pressure_force=PR;S.vertex_group_pressure='air';S.effector_weights.gravity=0;c.collision_settings.use_collision=False;c.point_cache.frame_end=FR;sc.frame_end=FR
if pin: S.vertex_group_mass='pin'
t=time.time()
for fr in range(1,FR+1): sc.frame_set(fr)
m2=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); co=np.array([p.co[:] for p in m2.vertices])
print('SIM',K,round(time.time()-t,1),co.min(0).round(2),co.max(0).round(2),len(v))
np.savez(ROOT+f'sim/{K}{SEED}.npz',v=co/SC,f=np.array(f),uv=np.array(uv),n0=(nu if K=='carry' else 0),T=(T if K=='carry' else 0))
o.hide_render=True; r=bpy.data.objects.new('r',m2); sc.collection.objects.link(r)
for q_ in m2.polygons:q_.use_smooth=True
mt=bpy.data.materials.new('m');mt.use_nodes=True;b=mt.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.5,.3,.1,1);b.inputs['Metallic'].default_value=1;b.inputs['Roughness'].default_value=.3;m2.materials.append(mt)
wd=bpy.data.worlds.new('w');sc.world=wd;wd.use_nodes=True;e=wd.node_tree.nodes.new('ShaderNodeTexEnvironment');e.image=bpy.data.images.load(ROOT+'hdri/apartment.exr');wd.node_tree.links.new(e.outputs[0],wd.node_tree.nodes['Background'].inputs[0])
cd=bpy.data.cameras.new('c');cob=bpy.data.objects.new('c',cd);sc.collection.objects.link(cob);H=(co[:,2].max()/2 if K!='flow' else 0); cob.location=(0,-3,6) if K=='flow' else (2.6,-13,H+2.2);cob.rotation_euler=(Vector((0,0,H))-cob.location).to_track_quat('-Z','Y').to_euler();cd.lens=48 if K=='flow' else 72;sc.camera=cob
sc.render.engine='CYCLES';sc.cycles.samples=16;sc.render.resolution_x=520;sc.render.resolution_y=640 if K!='flow' else 300;sc.render.filepath=ROOT+f'r_{K}{SEED}.png';bpy.ops.render.render(write_still=True)
