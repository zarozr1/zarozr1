"""Renders one 3D shot as numbered PNG frames.

  python blender/render.py <video> <shot> <outdir> [--frames a-b] [--step n] [--scale 0.5]

Needs the `bpy` package (Blender as a Python module). Shots live in
blender/<video>.py: SHOTS[name] = (start_seconds, end_seconds, setup), where
setup(ctx) builds the scene and returns pose(t), t in seconds of the voice.
"""
import argparse
import importlib
import math
import os
import sys

import bpy
from mathutils import Vector

sys.path.insert(0, os.path.dirname(__file__))
FPS = 30


class Studio:
    """Dark reflective floor, three soft lights, a camera that looks at a point."""

    def __init__(self, scale, samples):
        bpy.ops.wm.read_factory_settings(use_empty=True)
        s = self.scene = bpy.context.scene
        s.render.engine = "CYCLES"
        s.cycles.samples, s.cycles.use_denoising = samples, True
        s.cycles.max_bounces, s.cycles.transparent_max_bounces = 3, 8
        s.render.resolution_x, s.render.resolution_y = 1080, 1920
        s.render.resolution_percentage = int(scale * 100)
        s.render.use_persistent_data = True
        s.view_settings.look = "AgX - Medium High Contrast"
        world = bpy.data.worlds.new("world")
        s.world = world
        world.use_nodes = True
        bg = world.node_tree.nodes["Background"].inputs
        bg[0].default_value, bg[1].default_value = (0.0025, 0.004, 0.010, 1), 1
        cam = bpy.data.cameras.new("cam")
        self.cam = bpy.data.objects.new("cam", cam)
        s.collection.objects.link(self.cam)
        s.camera = self.cam
        cam.lens = 50
        cam.shift_y = 0.05  # keeps the subject below the caption band
        self.light((4, -3, 6), 900, 4)
        self.light((-6, 2, 3), 700, 3, (0.35, 0.55, 1))
        self.light((3, 6, 4), 520, 3, (1, 0.72, 0.4))

    def light(self, loc, energy, size, color=(1, 1, 1)):
        d = bpy.data.lights.new("area", "AREA")
        d.energy, d.size, d.color = energy, size, color
        o = bpy.data.objects.new("area", d)
        self.scene.collection.objects.link(o)
        o.location = loc
        o.rotation_euler = (-o.location).to_track_quat("-Z", "Y").to_euler()

    def floor(self, z=-1.6):
        import drone
        m = drone.material("floor", (0.012, 0.018, 0.035), rough=0.5)
        bpy.ops.mesh.primitive_plane_add(size=600, location=(0, 0, z))
        bpy.context.object.data.materials.append(m)

    def look(self, loc, at=(0, 0, 0), roll=0.0):
        loc, at = Vector(loc), Vector(at)
        self.cam.location = loc
        q = (at - loc).to_track_quat("-Z", "Y").to_euler()
        self.cam.rotation_euler = q
        if roll:
            self.cam.rotation_euler.rotate_axis("Z", roll)

    def orbit(self, angle, dist, height, at=(0, 0, 0)):
        self.look((at[0] + dist * math.cos(angle), at[1] + dist * math.sin(angle), at[2] + height), at)


def ease(t, a, b):
    x = min(1.0, max(0.0, (t - a) / (b - a)))
    return x * x * (3 - 2 * x)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("video"), p.add_argument("shot"), p.add_argument("out")
    p.add_argument("--frames"), p.add_argument("--step", type=int, default=1)
    p.add_argument("--scale", type=float, default=2 / 3), p.add_argument("--samples", type=int, default=10)
    p.add_argument("--threads", type=int, default=0)
    a = p.parse_args()
    video = importlib.import_module(a.video.replace("-", "_"))
    start, end, setup = video.SHOTS[a.shot]
    studio = getattr(video, "STUDIO", Studio)(a.scale, a.samples)
    if a.threads:
        studio.scene.render.threads_mode, studio.scene.render.threads = "FIXED", a.threads
    pose = setup(studio)
    if hasattr(studio, "ready"):
        studio.ready()
    lo, hi = (int(x) for x in a.frames.split("-")) if a.frames else (0, math.ceil((end - start) * FPS) - 1)
    os.makedirs(a.out, exist_ok=True)
    for f in range(lo, hi + 1, a.step):
        path = os.path.join(a.out, f"{f:04d}.png")
        if os.path.exists(path):
            continue
        pose(start + f / FPS)
        studio.scene.render.filepath = path
        bpy.ops.render.render(write_still=True)
