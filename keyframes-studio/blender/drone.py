"""Builds the Leesh.tech 3D drone. Run through render.py."""
import math
import bpy
from mathutils import Vector

GOLD = (0.88, 0.50, 0.06)
BLUE = (0.07, 0.22, 1.0)
GREY = (0.32, 0.36, 0.45)
# front-right, front-left, back-left, back-right. Nose points to +Y.
CORNERS = [(1, 1), (-1, 1), (-1, -1), (1, -1)]
REACH = 1.75


def material(name, color, rough=0.4, metal=0.0, emit=0.0, alpha=1.0, coat=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"].inputs
    p["Base Color"].default_value = (*color, 1)
    p["Roughness"].default_value = rough
    p["Metallic"].default_value = metal
    p["Coat Weight"].default_value = coat
    p["Emission Color"].default_value = (*color, 1)
    p["Emission Strength"].default_value = emit
    p["Alpha"].default_value = alpha
    return m


def finish(obj, mat, parent=None, bevel=0.0, subsurf=0):
    obj.data.materials.clear()
    obj.data.materials.append(mat)
    if bevel:
        b = obj.modifiers.new("bevel", "BEVEL")
        b.width, b.segments = bevel, 4
    if subsurf:
        s = obj.modifiers.new("sub", "SUBSURF")
        s.levels = s.render_levels = subsurf
    for f in obj.data.polygons:
        f.use_smooth = True
    if parent:
        obj.parent = parent
    return obj


def cube(size, loc, mat, parent=None, bevel=0.05, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    o = bpy.context.object
    o.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return finish(o, mat, parent, bevel=bevel)


def cylinder(r, depth, loc, mat, parent=None, rot=(0, 0, 0), bevel=0.02, verts=64):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=depth, location=loc, rotation=rot, vertices=verts)
    return finish(bpy.context.object, mat, parent, bevel=bevel)


def tube(points, r, mat, parent=None):
    c = bpy.data.curves.new("tube", "CURVE")
    c.dimensions, c.bevel_depth, c.bevel_resolution = "3D", r, 6
    c.use_fill_caps = True
    s = c.splines.new("BEZIER")
    s.bezier_points.add(len(points) - 1)
    for bp, p in zip(s.bezier_points, points):
        bp.co = p
        bp.handle_left_type = bp.handle_right_type = "AUTO"
    o = bpy.data.objects.new("tube", c)
    bpy.context.collection.objects.link(o)
    c.materials.append(mat)
    o.parent = parent
    return o


def blade_mesh():
    """A twisted two-blade propeller, radius 1."""
    verts, faces, n = [], [], 14
    for side in (0, math.pi):
        base = len(verts)
        for i in range(n):
            t = i / (n - 1)
            r = 0.06 + 0.94 * t
            chord = 0.05 + 0.13 * math.sin(math.pi * min(1, t * 0.9 + 0.12)) * (1 - 0.45 * t)
            twist = 0.55 * (1 - t) + 0.12
            for s in (-0.4, 0.6):
                p = Vector((r, s * chord * math.cos(twist), -s * chord * math.sin(twist)))
                ca, sa = math.cos(side), math.sin(side)
                verts.append((p.x * ca - p.y * sa, p.x * sa + p.y * ca, p.z))
        faces += [(base + 2 * i, base + 2 * i + 2, base + 2 * i + 3, base + 2 * i + 1) for i in range(n - 1)]
    me = bpy.data.meshes.new("blade")
    me.from_pydata(verts, [], faces)
    return me


def arrow(radius, color, direction, parent, z):
    """Curved arrow above a propeller. direction 1 = clockwise seen from above."""
    mat = material("arrow", color, rough=0.6, emit=0.75)
    root = bpy.data.objects.new("arrow", None)
    bpy.context.collection.objects.link(root)
    root.parent, root.location = parent, (0, 0, z)
    a0, a1 = math.radians(160), math.radians(20)
    if direction < 0:
        a0, a1 = a1, a0
    pts = [(radius * math.cos(a0 + (a1 - a0) * i / 10), radius * math.sin(a0 + (a1 - a0) * i / 10), 0) for i in range(11)]
    tube(pts, 0.035, mat, root)
    tip = a1 - 0.02 * direction
    bpy.ops.mesh.primitive_cone_add(radius1=0.13, radius2=0, depth=0.28, vertices=32)
    cone = finish(bpy.context.object, mat, root)
    cone.location = (radius * math.cos(tip), radius * math.sin(tip), 0)
    tangent = Vector((math.sin(tip), -math.cos(tip), 0)) * direction
    cone.rotation_mode = "QUATERNION"
    cone.rotation_quaternion = tangent.to_track_quat("Z", "Y")
    return root


class Drone:
    """root carries the pose; props[i] is spun by the shot."""

    def __init__(self, colors=(GREY,) * 4, dirs=(1, -1, 1, -1), arrows=False):
        shell = material("shell", (0.82, 0.84, 0.88), rough=0.25, coat=0.6)
        dark = material("dark", (0.025, 0.03, 0.045), rough=0.35)
        metal = material("metal", (0.55, 0.58, 0.64), rough=0.25, metal=1)
        glass = material("glass", (0.01, 0.015, 0.03), rough=0.05, coat=1)
        lens = material("lens", BLUE, emit=2.0)
        self.root = bpy.data.objects.new("drone", None)
        bpy.context.collection.objects.link(self.root)
        self.dirs, self.props, self.prop_mats = dirs, [], []
        # body
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1, segments=64, ring_count=32)
        b = bpy.context.object
        for v in b.data.vertices:  # superellipsoid: soft box
            v.co = Vector([math.copysign(abs(c) ** 0.62, c) for c in v.co])
        b.scale = (0.5, 0.92, 0.24)
        finish(b, shell, self.root)
        cube((0.5, 0.95, 0.1), (0, -0.12, 0.235), dark, self.root, bevel=0.045)
        for i in range(4):
            cube((0.05, 0.05, 0.02), (-0.12 + 0.08 * i, -0.45, 0.292), lens, self.root, bevel=0.01)
        # camera on its gimbal
        cube((0.14, 0.14, 0.2), (0, 0.72, -0.25), metal, self.root)
        cube((0.36, 0.3, 0.27), (0, 0.8, -0.42), shell, self.root, bevel=0.08)
        cylinder(0.115, 0.14, (0, 0.97, -0.42), dark, self.root, rot=(math.pi / 2, 0, 0))
        cylinder(0.085, 0.15, (0, 0.972, -0.42), glass, self.root, rot=(math.pi / 2, 0, 0))
        # legs
        for s in (-1, 1):
            tube([(s * 0.3, 0.4, -0.14), (s * 0.52, 0.45, -0.55), (s * 0.58, 0.42, -0.78), (s * 0.58, -0.42, -0.78),
                  (s * 0.52, -0.45, -0.55), (s * 0.3, -0.4, -0.14)], 0.045, shell, self.root)
        blades = blade_mesh()
        for i, (sx, sy) in enumerate(CORNERS):
            x, y = sx * REACH * 0.8, sy * REACH * 0.8
            tube([(sx * 0.3, sy * 0.45, 0.02), (x * 0.65, y * 0.72, 0.07), (x, y, 0.05)], 0.105, shell, self.root)
            cylinder(0.19, 0.2, (x, y, 0.06), shell, self.root)
            cylinder(0.155, 0.2, (x, y, 0.24), metal, self.root)
            led = material("led", (1.0, 0.12, 0.03) if sy > 0 else (0.05, 1.0, 0.25), emit=6)
            cylinder(0.12, 0.05, (x, y, -0.06), led, self.root)
            hub = bpy.data.objects.new("prop", None)
            bpy.context.collection.objects.link(hub)
            hub.parent, hub.location = self.root, (x, y, 0.4)
            mat = material(f"prop{i}", colors[i], rough=0.3, emit=0.25)
            self.prop_mats.append(mat)
            pb = bpy.data.objects.new("blades", blades.copy())
            bpy.context.collection.objects.link(pb)
            pb.scale = (0.98, 0.98 * dirs[i], 0.98)
            finish(pb, mat, hub)
            sol = pb.modifiers.new("solid", "SOLIDIFY")
            sol.thickness = 0.022
            cylinder(0.08, 0.1, (0, 0, 0.01), dark, hub)
            self.props.append(hub)
            disc = material("disc", colors[i], emit=0.5, alpha=0.13)
            cylinder(1.0, 0.004, (x, y, 0.4), disc, self.root, bevel=0)
            if arrows:
                holder = bpy.data.objects.new("holder", None)
                bpy.context.collection.objects.link(holder)
                holder.parent, holder.location = self.root, (x, y, 0.46)
                arrow(1.14, colors[i], dirs[i], holder, 0)

    def spin(self, t, speeds=(1, 1, 1, 1), turns=5.3):
        for hub, d, s, k in zip(self.props, self.dirs, speeds, range(4)):
            hub.rotation_euler.z = -d * s * t * turns * 2 * math.pi + k * 0.7
