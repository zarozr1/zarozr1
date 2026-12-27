from phones import *
import importlib.util
def setup():
    sc.render.engine='CYCLES';c=sc.cycles;c.samples=24;c.use_denoising=True;c.max_bounces=5;sc.render.resolution_x=900;sc.render.resolution_y=1000
    sc.view_settings.view_transform='Khronos PBR Neutral';sc.render.image_settings.file_format='JPEG'
setup()
box(14,12,.3,mat('#E9E9EC',.85),None,(0,2.5,3),r=0);box(14,.4,8,mat('#D9DADF',.35,coat=.5),None,(0,-1,-.2),r=0)
a=iphone18();a.location=(-1.05,0,1.68);a.rotation_euler=(0,0,.28)
s=s26();s.location=(1.0,0,1.68);s.rotation_euler=(0,0,-.32)
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);col.objects.link(co);sc.camera=co;cam.angle=math.radians(24);co.location=(0,-10.2,2.1);co.rotation_euler=(math.radians(87.5),0,0)
def area(loc,size,pw,c):
    l=bpy.data.lights.new('l','AREA');l.size=size;l.energy=pw;l.color=hexc(c)[:3];o=bpy.data.objects.new('l',l);col.objects.link(o);o.location=loc;o.rotation_euler=(Vector((0,0,1.6))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
area((-4.5,-6,7),2.5,700,'#FFF3E2');area((5,-7,3.5),5,450,'#DCE8FF');area((0,-5,8),3,250,'#FFFFFF')
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=hexc('#F2F4FA');w.node_tree.nodes['Background'].inputs[1].default_value=.6
sc.render.filepath=HERE+'/pt.jpg';bpy.ops.render.render(write_still=True)
