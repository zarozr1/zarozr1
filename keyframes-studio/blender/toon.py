"""Comic look for Blender shots: two flat tones, one hard sun, ink outlines.

Everything is lit by a single sharp sun with no bounced light, so a frame has no
noise and needs no denoiser. Outlines are a second, slightly bigger black shell
seen only from behind. See keyframes/07-comic-3d.md.
"""
import math
import os

import bpy
from mathutils import Vector

FONT = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
INK = (0.022, 0.018, 0.03)


def rgb(h):
    """'#rrggbb' to the linear values Blender wants."""
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)


class Paint:
    """A two-tone material. `paint.color('#..')` and `paint.glow(0..1)` animate it."""

    def __init__(self, color, shade=0.5, pattern=None, glow=0.0):
        self.m = bpy.data.materials.new("paint")
        self.m.use_nodes = True
        self.m.cycles.emission_sampling = "NONE"  # flat colour, not a lamp: no grain
        t = self.t = self.m.node_tree
        t.nodes.clear()
        out = t.nodes.new("ShaderNodeOutputMaterial")
        add = t.nodes.new("ShaderNodeAddShader")
        toon = t.nodes.new("ShaderNodeBsdfToon")
        toon.component = "DIFFUSE"
        toon.inputs["Size"].default_value, toon.inputs["Smooth"].default_value = 0.86, 0.02
        self.lit = t.nodes.new("ShaderNodeMix")
        self.dark = t.nodes.new("ShaderNodeMix")
        for n, k in ((self.lit, (1 - shade,) * 3), (self.dark, (shade * 0.92, shade * 0.9, shade * 1.12))):
            n.data_type, n.blend_type = "RGBA", "MULTIPLY"
            n.inputs["Factor"].default_value = 1
            n.inputs[7].default_value = (*k, 1)
        glowing = t.nodes.new("ShaderNodeEmission")
        t.links.new(self.lit.outputs[2], toon.inputs["Color"])
        t.links.new(self.dark.outputs[2], glowing.inputs["Color"])
        t.links.new(toon.outputs[0], add.inputs[0])
        t.links.new(glowing.outputs[0], add.inputs[1])
        t.links.new(add.outputs[0], out.inputs["Surface"])
        self.em, self.shade = glowing, shade
        self.color(color)
        if pattern:
            c = pattern(t, color)
            t.links.new(c, self.lit.inputs[6])
            t.links.new(c, self.dark.inputs[6])
        self.glow(glow)

    def color(self, c):
        c = rgb(c) if isinstance(c, str) else c
        self.base = c
        for n in (self.lit, self.dark):
            n.inputs[6].default_value = (*c, 1)

    def blend(self, a, b, k):
        a, b = rgb(a), rgb(b)
        self.color(tuple(x + (y - x) * k for x, y in zip(a, b)))

    def glow(self, g):
        self.em.inputs["Strength"].default_value = 1 + g * (1 / self.shade - 1) * 1.35


# --- patterns -------------------------------------------------------------
def _coords(t, kind="Object"):
    return t.nodes.new("ShaderNodeTexCoord").outputs[kind]


def planks(line="#6b3d1c", grain=0.86, width=1.3, length=7):
    def make(t, color):
        b = t.nodes.new("ShaderNodeTexBrick")
        c = rgb(color)
        b.inputs["Color1"].default_value = (*c, 1)
        b.inputs["Color2"].default_value = (*[x * 0.86 for x in c], 1)
        b.inputs["Mortar"].default_value = (*rgb(line), 1)
        b.inputs["Scale"].default_value = 1
        b.inputs["Mortar Size"].default_value = 0.018
        b.inputs["Brick Width"].default_value, b.inputs["Row Height"].default_value = length, width
        t.links.new(_coords(t), b.inputs["Vector"])
        # A few long, hand-drawn grain lines.
        m = t.nodes.new("ShaderNodeMapping")
        m.inputs["Scale"].default_value = (0.22, 2.1, 1)
        n = t.nodes.new("ShaderNodeTexNoise")
        n.inputs["Scale"].default_value, n.inputs["Detail"].default_value = 1.6, 1
        t.links.new(_coords(t), m.inputs["Vector"])
        t.links.new(m.outputs[0], n.inputs["Vector"])
        r = t.nodes.new("ShaderNodeValToRGB")
        r.color_ramp.interpolation = "CONSTANT"
        e = r.color_ramp.elements
        e[0].position, e[0].color = 0, (1, 1, 1, 1)
        e[1].position, e[1].color = 0.47, (grain * 0.8,) * 3 + (1,)
        for p, v in ((0.485, 1), (0.6, grain * 0.8), (0.612, grain * 1.06)):
            x = e.new(p)
            x.color = (v, v, v, 1)
        mix = t.nodes.new("ShaderNodeMix")
        mix.data_type, mix.blend_type = "RGBA", "MULTIPLY"
        mix.inputs["Factor"].default_value = 1
        t.links.new(b.outputs[0], mix.inputs[6])
        t.links.new(r.outputs[0], mix.inputs[7])
        return mix.outputs[2]
    return make


def grid(line="#5cab92", size=0.5, w=0.009):
    def make(t, color):
        b = t.nodes.new("ShaderNodeTexBrick")
        b.offset = 0
        for k in ("Color1", "Color2"):
            b.inputs[k].default_value = (*rgb(color), 1)
        b.inputs["Mortar"].default_value = (*rgb(line), 1)
        b.inputs["Scale"].default_value, b.inputs["Mortar Size"].default_value = 1, w
        b.inputs["Brick Width"].default_value = b.inputs["Row Height"].default_value = size
        t.links.new(_coords(t), b.inputs["Vector"])
        return b.outputs[0]
    return make


def holes(dot="#5a3417", gap=0.32, r=0.17, axis="XZ"):
    def make(t, color):
        sep = t.nodes.new("ShaderNodeSeparateXYZ")
        com = t.nodes.new("ShaderNodeCombineXYZ")
        t.links.new(_coords(t), sep.inputs[0])
        t.links.new(sep.outputs[axis[0]], com.inputs[0])
        t.links.new(sep.outputs[axis[1]], com.inputs[1])
        v = t.nodes.new("ShaderNodeTexVoronoi")
        v.voronoi_dimensions = "2D"
        v.inputs["Scale"].default_value, v.inputs["Randomness"].default_value = 1 / gap, 0
        t.links.new(com.outputs[0], v.inputs["Vector"])
        r_ = t.nodes.new("ShaderNodeValToRGB")
        r_.color_ramp.interpolation = "CONSTANT"
        e = r_.color_ramp.elements
        e[0].position, e[0].color = 0, (*rgb(dot), 1)
        e[1].position, e[1].color = r, (*rgb(color), 1)
        t.links.new(v.outputs["Distance"], r_.inputs[0])
        return r_.outputs[0]
    return make


# --- shapes ---------------------------------------------------------------
_ink = None


def ink():
    global _ink
    if _ink is None or _ink.name not in bpy.data.materials:
        m = _ink = bpy.data.materials.new("ink")
        m.use_nodes = True
        m.cycles.emission_sampling = "NONE"
        t = m.node_tree
        t.nodes.clear()
        out, mix = t.nodes.new("ShaderNodeOutputMaterial"), t.nodes.new("ShaderNodeMixShader")
        clear, black = t.nodes.new("ShaderNodeBsdfTransparent"), t.nodes.new("ShaderNodeEmission")
        black.inputs[0].default_value = (*INK, 1)
        geo, path = t.nodes.new("ShaderNodeNewGeometry"), t.nodes.new("ShaderNodeLightPath")
        near = t.nodes.new("ShaderNodeMath")  # camera ray and not the near side of the shell
        near.operation, near.use_clamp = "SUBTRACT", True
        t.links.new(path.outputs["Is Camera Ray"], near.inputs[0])
        t.links.new(geo.outputs["Backfacing"], near.inputs[1])
        t.links.new(near.outputs[0], mix.inputs[0])
        t.links.new(clear.outputs[0], mix.inputs[1])
        t.links.new(black.outputs[0], mix.inputs[2])
        t.links.new(mix.outputs[0], out.inputs["Surface"])
    return _ink


LINE = 0.016  # outline width in scene units; set it before building a scene


def finish(o, paint, parent=None, bevel=0.0, edge=None, line=None, seg=3):
    o.data.materials.clear()
    o.data.materials.append(paint.m)
    o.data.materials.append((edge or paint).m)
    o.data.materials.append(ink())
    if bevel:
        b = o.modifiers.new("bevel", "BEVEL")
        b.width, b.segments, b.limit_method = bevel, seg, "ANGLE"
        b.material = 1 if edge else -1
    w = LINE if line is None else line
    if w:
        s = o.modifiers.new("ink", "SOLIDIFY")
        s.thickness, s.offset, s.use_flip_normals = w, 1, True
        s.material_offset, s.use_rim, s.use_even_offset = 2, False, False
    if o.type == "MESH":
        for f in o.data.polygons:
            f.use_smooth = True
        if bevel or o.get("sharp"):
            o.data.set_sharp_from_angle(angle=math.radians(40))
    if parent:
        o.parent = parent
    return o


def empty(loc=(0, 0, 0), parent=None):
    e = bpy.data.objects.new("empty", None)
    bpy.context.collection.objects.link(e)
    e.location, e.parent = loc, parent
    return e


def box(size, loc, paint, parent=None, bevel=0.03, rot=(0, 0, 0), **k):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    o = bpy.context.object
    o.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return finish(o, paint, parent, bevel, **k)


def can(r, depth, loc, paint, parent=None, rot=(0, 0, 0), bevel=0.02, verts=40, r2=None, **k):
    if r2 is None:
        bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=depth, location=loc, rotation=rot, vertices=verts)
    else:
        bpy.ops.mesh.primitive_cone_add(radius1=r, radius2=r2, depth=depth, location=loc, rotation=rot, vertices=verts)
    bpy.context.object["sharp"] = True
    return finish(bpy.context.object, paint, parent, bevel, **k)


def ball(r, loc, paint, parent=None, **k):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=20, ring_count=12)
    return finish(bpy.context.object, paint, parent, **k)


def ring(R, r, loc, paint, parent=None, rot=(0, 0, 0), **k):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, location=loc, rotation=rot, major_segments=40, minor_segments=12)
    return finish(bpy.context.object, paint, parent, **k)


def to_mesh(o):
    bpy.ops.object.select_all(action="DESELECT")
    o.select_set(True)
    bpy.context.view_layer.objects.active = o
    bpy.ops.object.convert(target="MESH")
    return bpy.context.object


def cable(points, r, paint, parent=None, **k):
    c = bpy.data.curves.new("cable", "CURVE")
    c.dimensions, c.bevel_depth, c.bevel_resolution, c.use_fill_caps = "3D", r, 4, True
    s = c.splines.new("BEZIER")
    s.bezier_points.add(len(points) - 1)
    for bp, p in zip(s.bezier_points, points):
        bp.co = p
        bp.handle_left_type = bp.handle_right_type = "AUTO"
    o = bpy.data.objects.new("cable", c)
    bpy.context.collection.objects.link(o)
    return finish(to_mesh(o), paint, parent, **k)


def text(s, size, loc, paint, parent=None, rot=(0, 0, 0), depth=0.008, line=0, align="CENTER"):
    c = bpy.data.curves.new("text", "FONT")
    c.body, c.size, c.extrude = s, size, depth
    c.align_x, c.align_y = align, "CENTER"
    c.font = bpy.data.fonts.load(FONT, check_existing=True)
    o = bpy.data.objects.new("text", c)
    bpy.context.collection.objects.link(o)
    o.location, o.rotation_euler = loc, rot
    return finish(to_mesh(o), paint, parent, line=line)


# --- the set --------------------------------------------------------------
class Studio:
    """The Leesh.tech workshop: wooden desk, green cutting mat, pegboard, one sun."""

    def __init__(self, scale, samples):
        bpy.ops.wm.read_factory_settings(use_empty=True)
        s = self.scene = bpy.context.scene
        s.render.engine = "CYCLES"
        c = s.cycles
        c.samples, c.use_denoising, c.use_adaptive_sampling = samples, False, False
        c.max_bounces, c.transparent_max_bounces = 0, 24
        s.render.resolution_x, s.render.resolution_y = 1080, 1920
        s.render.resolution_percentage = round(scale * 100)
        s.render.use_persistent_data = True
        s.render.dither_intensity = 0
        s.view_settings.view_transform = "Standard"
        s.world = bpy.data.worlds.new("world")
        s.world.use_nodes = True
        s.world.node_tree.nodes["Background"].inputs[0].default_value = (*rgb("#cfe6ee"), 1)
        d = bpy.data.lights.new("sun", "SUN")
        d.energy, d.angle = math.pi, 0
        self.sun = bpy.data.objects.new("sun", d)
        s.collection.objects.link(self.sun)
        self.sun_from(-3.2, -3.4, 6.5)
        cam = bpy.data.cameras.new("cam")
        self.cam = bpy.data.objects.new("cam", cam)
        s.collection.objects.link(self.cam)
        s.camera = self.cam
        cam.lens = 60

    def ready(self):
        """Bake bevels and outlines once, so each frame only moves finished meshes."""
        todo = [o for o in bpy.data.objects if o.type == "MESH" and o.modifiers]
        bpy.ops.object.select_all(action="DESELECT")
        for o in todo:
            o.select_set(True)
        bpy.context.view_layer.objects.active = todo[0]
        bpy.ops.object.convert(target="MESH")

    def sun_from(self, x, y, z):
        self.sun.rotation_euler = (-Vector((x, y, z))).to_track_quat("-Z", "Y").to_euler()

    def look(self, loc, at=(0, 0, 0), roll=0.0):
        loc, at = Vector(loc), Vector(at)
        self.cam.location = loc
        self.cam.rotation_euler = (at - loc).to_track_quat("-Z", "Y").to_euler()
        if roll:
            self.cam.rotation_euler.rotate_axis("Z", roll)

    def orbit(self, angle, dist, height, at=(0, 0, 0), roll=0.0):
        """angle in degrees, 0 = straight from the front."""
        a = math.radians(angle - 90)
        self.look((at[0] + dist * math.cos(a), at[1] + dist * math.sin(a), at[2] + height), at, roll)

    def workshop(self, tools=True):
        box((40, 26, 0.6), (0, 0, -0.3), Paint("#d98a45", pattern=planks()), bevel=0, line=0)
        box((13, 7.4, 0.06), (0, 0.2, 0.03), Paint("#2f8068", pattern=grid()), bevel=0.02)
        box((40, 0.3, 1.0), (0, 6.2, 0.5), Paint("#efd3a2"))
        box((40, 0.2, 14), (0, 6.4, 7.0), Paint("#dc9a58", pattern=holes()), bevel=0, line=0)
        if not tools:
            return
        steel, red, blue, yellow = Paint("#c9ced6"), Paint("#e2443a"), Paint("#2f74c9"), Paint("#f4b72f")
        for i, (p, x) in enumerate(((red, -3.3), (yellow, -2.5), (blue, -1.7), (red, 3.2))):  # screwdrivers
            can(0.17, 1.15, (x, 6.0, 4.6), p), can(0.05, 1.2, (x, 6.0, 3.5), steel), can(0.19, 0.12, (x, 6.0, 4.0), steel)
        ring(0.5, 0.1, (0.3, 6.05, 4.7), steel, rot=(math.pi / 2, 0, 0))  # spanner
        box((0.24, 0.14, 1.7), (0.3, 6.05, 3.5), steel)
        ring(0.42, 0.13, (1.9, 6.0, 4.5), Paint("#23262e"), rot=(math.pi / 2, 0, 0))  # tape


def ease(t, a, b):
    x = min(1.0, max(0.0, (t - a) / (b - a)))
    return x * x * (3 - 2 * x)


def pop(t, at, d=0.45):
    """0 to 1 with a comic overshoot."""
    x = (t - at) / d
    if x <= 0:
        return 0.0
    if x >= 1:
        return 1.0
    return 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2


def drop(t, at, h, d=0.32):
    """Height of something that falls from `h`, lands at `at` and bounces once."""
    if t < at:
        x = max(0.0, 1 - (at - t) / d)
        return h * (1 - x * x)
    x = (t - at) / 0.26
    return h * 0.07 * 4 * x * (1 - x) if x < 1 else 0.0
