import bpy,math,sys
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
# 1 unit = 100 px of the 512 px head picture; neck centre (254,512) is x=0,z=0
def ring(cx,cz,rx,ry,y0=0,tilt=0,n=96,e=2.0):
  o=[]
  for i in range(n):
    a=2*math.pi*i/n;c,s=math.cos(a),math.sin(a);x=rx*math.copysign(abs(c)**(2/e),c);y=ry*math.copysign(abs(s)**(2/e),s);o.append((cx+x,y0+y,cz+tilt*y/ry))
  return o
def loft(rings,name,mat,sub=2):
  n=len(rings[0]);v=[p for r in rings for p in r];f=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(len(rings)-1) for i in range(n)]
  m=bpy.data.meshes.new(name);m.from_pydata(v,[],f);m.update();o=bpy.data.objects.new(name,m);sc.collection.objects.link(o);m.materials.append(mat)
  for p in m.polygons:p.use_smooth=True
  if sub:x=o.modifiers.new('s','SUBSURF');x.levels=x.render_levels=sub
  return o
def mat(name,col,rough,bump=0,scale=60,wave=False):
  m=bpy.data.materials.new(name);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough
  b.inputs['Sheen Weight'].default_value=.5;b.inputs['Sheen Roughness'].default_value=.4
  if bump:
    co=t.nodes.new('ShaderNodeTexCoord');bu=t.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=bump;bu.inputs['Distance'].default_value=.05
    n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=4
    t.links.new(co.outputs['Object'],n.inputs['Vector']);t.links.new(n.outputs['Fac'],bu.inputs['Height']);t.links.new(bu.outputs['Normal'],b.inputs['Normal'])
  return m
knit=mat('knit',(.035,.06,.30),.85,.35,26);rib=mat('rib',(.03,.05,.25),.85,.2,40)
# sweatshirt: neck -> trapezius -> shoulders -> chest (front is -y)
R=[ring(0,.02,.80,.66,0,.16),ring(0,-.10,1.02,.80,0,.10),ring(0,-.36,1.55,.95,.02,.05),ring(0,-.66,1.95,1.05,.02),ring(0,-1.02,2.3,1.15,0,e=2.3),ring(0,-1.5,2.5,1.25,-.02,e=2.4),ring(0,-2.2,2.58,1.32,-.05,e=2.5),ring(0,-3.2,2.6,1.35,-.05,e=2.5),ring(0,-5,2.55,1.35,-.05,e=2.5)]
b=loft(R,'body',knit)
tx=bpy.data.textures.new('f','CLOUDS');tx.noise_scale=1.1;d=b.modifiers.new('d','DISPLACE');d.texture=tx;d.strength=.16;d.mid_level=.5
# ribbed collar: a fat ring with ridges
n=240;rs=[]
for k in range(17):
  a=2*math.pi*k/16;rr=[]
  for i in range(n):
    t=2*math.pi*i/n;w=.012*math.cos(60*t);rad=.135+w;x=math.cos(t);y=math.sin(t);q=rad*math.cos(a)*.75;z=rad*math.sin(a)*1.35
    rr.append(((.80+q)*x,(.68+q)*y,.06+.17*y+z))
  rs.append(rr)
loft(rs,'collar',rib,1)
# the neck itself only hides what is behind it
bpy.ops.mesh.primitive_cylinder_add(radius=.66,depth=4,location=(0,0,1.2),vertices=96);nk=bpy.context.object;nk.scale=(1,.85,1);nk.is_holdout=True
def light(loc,e,size,col):
  l=bpy.data.lights.new('l','AREA');l.energy=e;l.size=size;l.color=col;o=bpy.data.objects.new('l',l);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector((0,0,-1))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
light((3.5,-6,4.5),620,3,(1,.95,.9));light((-5,-4,1.5),160,4,(.75,.85,1));light((-4.5,3,2.2),700,2,(.35,.5,1));light((4.5,3,2.2),700,2,(.75,.35,1))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.3,.35,.5,1);w.node_tree.nodes['Background'].inputs[1].default_value=.35
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);sc.collection.objects.link(co);sc.camera=co;c.type='PERSP';c.lens=100
# 7.2 units wide, 4.2 tall, from z=+1.0 (y=412 px) down to -3.2
D=7.2*100/36;co.location=(0,-D,-1.1);co.rotation_euler=(math.pi/2,0,0)
sc.render.resolution_x=1440;sc.render.resolution_y=840;sc.render.film_transparent=True;sc.render.engine='CYCLES';sc.cycles.samples=int(sys.argv[-1]);sc.cycles.use_denoising=True
sc.view_settings.view_transform='Standard';sc.render.threads_mode='FIXED';sc.render.threads=4
sc.render.image_settings.color_mode='RGBA';sc.render.filepath='body.png';bpy.ops.render.render(write_still=True)
