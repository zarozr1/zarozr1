"""Comic 3D shots for the power-bank reel. Every time is read from the spoken words."""
import json
import math
import os

import bpy
from toon import Paint, Studio, ball, box, cable, can, drop, ease, empty, finish, pop, ring, text

STUDIO = Studio
HERE = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(HERE, "../src/videos/power-bank/voice.json")))["words"]


def said(word, n=1):
    return [w["start"] for w in WORDS if w["word"].strip("،.!؟:") == word][n - 1]


T = dict(ok=said("مسموح"), no=said("ممنوع"), why=said("ليش"), open=said("تعال"), lift=said("نفتحه"), inside=said("جوّاته"),
         full=said("مليانة"), bad=said("إذا"), squeeze=said("انضغطت"), short=said("تماس"), hot=said("بتسخن"), chain=said("وأول"),
         next=said("بتولّع"), rest=said("ورا"), up=said("فوق"), smoke=said("الدخان"), spray=said("بيطفّيها"), water=said("وبيبرّدها"),
         down=said("بس", 2), nobody=said("ما"), gas=said("وحتى"), choke=said("بيخنق"), still=said("بس", 3), rule=said("لهيك"),
         two=said("اتنين"), wh=said("مية"), mah=said("يعني"), fine=said("مسموح", 2), cover=said("بس", 5), ports=said("الفتحات"),
         charge=said("ولا"), end=said("يعني", 2), alone=said("خايفين", 2), you=said("وإنت"), stop=WORDS[-1]["end"] + 0.7)


# --- things ---------------------------------------------------------------
class Bank:
    """20,000 mAh: four 5,000 mAh cells side by side. 1.5 wide, 2.5 long (y), ports at -y."""
    W, L, H = 1.5, 2.5, 0.44

    def __init__(self, loc=(0, 0, 0.06), rot=0.0, guts=True, parent=None):
        self.r = empty(loc, parent)
        self.r.rotation_euler.z = math.radians(rot)
        W, L, H = self.W, self.L, self.H
        shell, edge = Paint("#f3f1ea", shade=0.66), Paint("#ffffff", shade=0.85)
        kw = dict(bevel=0.04, edge=edge)
        box((W, L, 0.08), (0, 0, 0.04), shell, self.r, **kw)
        for s in (-1, 1):
            box((0.07, L, H - 0.05), (s * (W / 2 - 0.035), 0, H / 2), shell, self.r, **kw)
            box((W, 0.07, H - 0.05), (0, s * (L / 2 - 0.035), H / 2), shell, self.r, **kw)
        dark = Paint("#1c1f27")
        for x, w in ((-0.42, 0.3), (0.0, 0.2), (0.42, 0.3)):
            box((w, 0.03, 0.11), (x, -L / 2 - 0.005, 0.22), dark, self.r, bevel=0.02, line=0.008)
        self.lid = empty((0, 0, H), self.r)
        box((W, L, 0.09), (0, 0, 0), shell, self.lid, bevel=0.045, edge=edge)
        box((1.2, 1.75, 0.02), (0, 0.12, 0.045), Paint("#232c4a"), self.lid, bevel=0.03, line=0.008)
        text("Leesh.tech", 0.24, (0, 0.5, 0.06), Paint("#ffc93c", shade=0.85), self.lid)
        self.cap = text("20,000", 0.33, (0, 0.05, 0.06), Paint("#ffffff", shade=0.9), self.lid)
        text("mAh", 0.2, (0, -0.28, 0.06), Paint("#ffffff", shade=0.9), self.lid)
        self.leds = [Paint("#4be08a", shade=0.9) for _ in range(4)]
        for i, p in enumerate(self.leds):
            can(0.045, 0.03, (-0.21 + i * 0.14, -1.0, 0.05), p, self.lid, bevel=0, line=0.007)
        self.cells = []
        if guts:
            thin = dict(line=0.01)
            box((1.3, 0.42, 0.05), (0, -0.98, 0.14), Paint("#1f9d6b"), self.r, bevel=0.005, **thin)
            for i, (x, c) in enumerate(((-0.4, "#22252d"), (-0.1, "#e8803a"), (0.15, "#22252d"), (0.42, "#f4c430"))):
                box((0.17, 0.17, 0.12), (x, -0.95, 0.22), Paint(c, shade=0.6), self.r, bevel=0.02, **thin)
            for i in range(4):
                e = empty((-0.51 + i * 0.34, 0.22, 0.25), self.r)
                wrap, cap = Paint("#2f7bea", shade=0.6), Paint("#d9dee8", shade=0.7)
                can(0.16, 1.7, (0, 0, 0), wrap, e, rot=(math.pi / 2, 0, 0), **thin)
                can(0.165, 0.09, (0, -0.72, 0), Paint("#ffd34d", shade=0.7), e, rot=(math.pi / 2, 0, 0), bevel=0, line=0)
                can(0.13, 0.06, (0, -0.87, 0), cap, e, rot=(math.pi / 2, 0, 0), bevel=0.005, **thin)
                box((0.05, 0.3, 0.02), (0, 0.45, 0.155), Paint("#ffffff", shade=0.9), e, bevel=0, line=0)
                box((0.18, 0.05, 0.02), (0, -0.35, 0.155), Paint("#ffffff", shade=0.9), e, bevel=0, line=0)
                self.cells.append((e, wrap))
            box((1.36, 0.07, 0.05), (0, 1.1, 0.27), Paint("#d9dee8", shade=0.7), self.r, bevel=0.005, **thin)

    def heat(self, i, k):
        p = self.cells[i][1]
        p.blend("#2f7bea", "#ff3d14", k)
        p.glow(0.6 * k)


class Case:
    """An open travel suitcase lying down: 3.2 wide, 2.2 deep, lid hinged at the back."""

    def __init__(self, loc=(0, 0, 0.06), rot=0.0, color="#f4b72f", clothes=True):
        self.r = empty(loc)
        self.r.rotation_euler.z = math.radians(rot)
        W, D, H = 3.2, 2.2, 0.62
        shell, edge = Paint(color, shade=0.58), Paint("#ffe08a", shade=0.8)
        inner = Paint("#7a5a8c", shade=0.6)
        self.lid = empty((0, D / 2, H), self.r)
        for e, s in ((self.r, 1), (self.lid, -1)):
            y = 0 if s > 0 else -D / 2
            z0 = 0.04 if s > 0 else H - 0.04
            box((W, D, 0.08), (0, y, z0), shell, e, bevel=0.03, edge=edge)
            box((W - 0.2, D - 0.2, 0.02), (0, y, z0 + 0.05 * s), inner, e, bevel=0, line=0)
            for x in (-1, 1):
                box((0.1, D, H), (x * (W / 2 - 0.05), y, H / 2), shell, e, bevel=0.04, edge=edge)
                box((W, 0.1, H), (0, y + x * (D / 2 - 0.05), H / 2), shell, e, bevel=0.04, edge=edge)
        for i in range(5):  # ribs, seen when it is shut
            box((0.1, D - 0.3, 0.05), (-1.1 + i * 0.55, -D / 2, H + 0.01), edge, self.lid, bevel=0.02, line=0.01)
        for x in (-0.3, 0.3):
            box((0.1, 0.22, 0.1), (x, -D / 2 - 0.1, H - 0.1), Paint("#23262e"), self.r, bevel=0.02)
        box((0.7, 0.1, 0.12), (0, -D / 2 - 0.22, H - 0.1), Paint("#23262e"), self.r, bevel=0.04)
        if clothes:
            for x, y, w, d, z, c in ((-1.0, 0.45, 0.95, 0.95, 0.3, "#e2443a"), (-1.0, 0.45, 0.85, 0.85, 0.42, "#ffffff"), (1.02, 0.4, 0.9, 1.0, 0.32, "#35a7c9"),
                                     (1.02, 0.4, 0.8, 0.85, 0.46, "#f28fb0"), (0.0, 0.62, 0.95, 0.6, 0.28, "#8bc34a"), (-1.0, -0.6, 0.9, 0.75, 0.28, "#4a69bd"), (1.0, -0.62, 0.9, 0.7, 0.28, "#f0e4c8")):
                box((w, d, 0.14), (x, y, z), Paint(c, shade=0.6), self.r, bevel=0.06, line=0.012)

    def angle(self, deg):
        """0 = shut, 100 = open."""
        self.lid.rotation_euler.x = -math.radians(deg)


class Puffs:
    """Round comic smoke (or spray) that travels from a to b and grows on the way."""

    def __init__(self, a, b, n=8, r=0.2, color="#8d8f9c", spread=0.25, shade=0.75):
        self.a, self.b, self.r, self.spread = a, b, r, spread
        self.p = Paint(color, shade=shade)
        self.o = [ball(1, (0, 0, 0), self.p, line=0.09) for _ in range(n)]

    def run(self, t, on=1.0, speed=0.6):
        n = len(self.o)
        for i, o in enumerate(self.o):
            u = (t * speed + i / n) % 1
            s = self.r * on * (0.35 + 0.65 * u) * min(1, u * 7, (1 - u) * 3.5)
            o.scale = (max(s, 1e-4),) * 3
            w = self.spread * u
            o.location = [x + (y - x) * u for x, y in zip(self.a, self.b)]
            o.location.x += w * math.sin(i * 2.4)
            o.location.y += w * 0.7 * math.cos(i * 3.7)


class Fire:
    """Flat comic flame: three tongues, orange with a yellow heart."""

    def __init__(self, loc, size=1.0, parent=None):
        self.r = empty(loc, parent)
        self.size, self.t = size, []
        for x, h in ((0, 1.0), (-0.24, 0.66), (0.25, 0.72)):
            e = empty((x, 0, 0), self.r)
            can(0.24 * (0.7 + 0.3 * h), h, (0, 0, h / 2), Paint("#ff6a1f", shade=0.95), e, r2=0.0, bevel=0, line=0.02)
            can(0.13, h * 0.6, (0, -0.16, h * 0.3), Paint("#ffd21f", shade=0.97), e, r2=0.0, bevel=0, line=0)
            self.t.append(e)

    def burn(self, t, k):
        s = max(self.size * k, 1e-4)
        self.r.scale = (s, s, s)
        for i, e in enumerate(self.t):
            e.scale = (1, 1, 1 + 0.22 * math.sin(t * 17 + i * 2.1))
            e.rotation_euler.y = 0.16 * math.sin(t * 11 + i * 1.7)


def hide(e, on):
    e.scale = (1e-4,) * 3 if on else (1, 1, 1)


def arc(R, d, x0, x1, a0, a1, paint, parent, n=28):
    """A piece of tube along x. Angles in degrees: 0 = back (+y), 90 = up."""
    v, f = [], []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        for r in (R, R - d):
            v += [(x0, r * math.cos(a), r * math.sin(a)), (x1, r * math.cos(a), r * math.sin(a))]
    for i in range(n):
        p = i * 4
        f += [(p, p + 4, p + 5, p + 1), (p + 2, p + 3, p + 7, p + 6), (p, p + 2, p + 6, p + 4), (p + 1, p + 5, p + 7, p + 3)]
    f += [(0, 1, 3, 2), (n * 4, n * 4 + 2, n * 4 + 3, n * 4 + 1)]
    m = bpy.data.meshes.new("arc")
    m.from_pydata(v, [], f)
    o = bpy.data.objects.new("arc", m)
    bpy.context.collection.objects.link(o)
    bpy.ops.object.select_all(action="DESELECT")
    o.select_set(True)
    bpy.context.view_layer.objects.active = o
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.mesh.normals_make_consistent(inside=False)
    bpy.ops.object.mode_set(mode="OBJECT")
    o["sharp"] = True
    return finish(o, paint, parent)


def person(loc, shirt, hair, parent, crew=False, rot=0.0):
    e = empty(loc, parent)
    e.rotation_euler.z = math.radians(rot)
    skin, s, h = Paint("#f0b98a", shade=0.62), Paint(shirt, shade=0.58), Paint(hair, shade=0.6)
    thin = dict(line=0.012)
    if crew:
        for x in (-0.09, 0.09):
            box((0.13, 0.14, 0.42), (x, 0, 0.21), Paint("#1d2540", shade=0.6), e, bevel=0.03, **thin)
        can(0.24, 0.56, (0, 0, 0.66), s, e, r2=0.17, **thin)
        box((0.1, 0.03, 0.13), (0, -0.21, 0.82), Paint("#ff4b3a", shade=0.7), e, bevel=0.01, **thin)
        z = 1.1
    else:
        can(0.23, 0.5, (0, 0, 0.3), s, e, r2=0.18, **thin)
        z = 0.72
    ball(0.19, (0, 0, z), skin, e, **thin)
    ball(0.2, (0, 0.045, z + 0.05), h, e, **thin)
    for x in (-0.07, 0.07):
        ball(0.026, (x, -0.175, z), Paint("#15171d"), e, line=0)
    return e


class Plane:
    """A model of a jet cut open along its length: cabin above the floor, luggage hold below."""
    R, X, FLOOR = 2.0, 2.7, 0.0

    def __init__(self, loc=(0, 0.6, 2.75)):
        r = self.r = empty(loc)
        R, X, F = self.R, self.X, self.FLOOR
        white = Paint("#f6f4ee", shade=0.68)
        arc(R, 0.13, -X, X, -98, 72, white, r)
        arc(R + 0.012, 0.03, -X, X, -14, -4, Paint("#ff7a2f", shade=0.7), r)
        box((X * 2, 3.75, 0.12), (0, 0.0, F), Paint("#8a93a8", shade=0.6), r, bevel=0.01)
        box((X * 2 - 0.1, 3.6, 0.02), (0, 0, F + 0.065), Paint("#4a6fb5", shade=0.6), r, bevel=0, line=0)
        box((X * 2, 1.5, 0.08), (0, 0.0, -1.6), Paint("#6d7485", shade=0.6), r, bevel=0.01)
        for i in range(5):
            x = -2.1 + i * 1.05
            box((0.46, 0.05, 0.6), (x, 1.72, 0.98), Paint("#ffffff", shade=0.8), r, bevel=0.1, rot=(0.5, 0, 0), line=0.012)
            box((0.34, 0.05, 0.47), (x, 1.68, 0.98), Paint("#7fd0f5", shade=0.95), r, bevel=0.08, rot=(0.5, 0, 0), line=0.01)
        box((X * 2, 0.7, 0.36), (0, 1.0, 1.55), Paint("#dfe3ec", shade=0.66), r, bevel=0.08)  # overhead lockers
        for x in (-2.2, 2.2):  # stand
            box((0.3, 1.1, 0.75), (x, 0, -R - 0.3), Paint("#3a3f4e", shade=0.6), r, bevel=0.04)
        # Nose and tail, so it reads as an aircraft before the camera moves in.
        can(R, 1.7, (-X - 0.85, 0, 0), white, r, rot=(0, -math.pi / 2, 0), r2=0.95)
        ball(0.97, (-X - 1.62, 0, -0.02), white, r)
        for y, z in ((-0.95, 0.75), (-0.62, 1.05)):
            box((0.42, 0.06, 0.3), (-X - 1.0, y - 0.28, z), Paint("#23314f", shade=0.8), r, bevel=0.03, rot=(-0.75, 0, -0.35), line=0.012)
        can(R, 2.9, (X + 1.45, 0, 0), white, r, rot=(0, math.pi / 2, 0), r2=0.6)
        orange = Paint("#ff7a2f", shade=0.65)
        box((1.25, 0.16, 2.3), (X + 2.3, 0, 1.95), orange, r, bevel=0.05, rot=(0, 0.42, 0))
        box((0.95, 1.7, 0.12), (X + 2.4, -1.0, 0.35), orange, r, bevel=0.04, rot=(0, 0, 0.35))
        for i in range(5):
            self.seat(-2.1 + i * 1.05, 0.95)
        cols = (("#e2443a", "#3a2417"), ("#8bc34a", "#d9a441"), None, ("#9b59b6", "#23180f"), ("#f28fb0", "#5b3a20"))
        for i, c in enumerate(cols):
            if c:
                person((-2.1 + i * 1.05, 0.72, F + 0.37), c[0], c[1], r)

    def seat(self, x, y):
        p, F = Paint("#31508f", shade=0.6), self.FLOOR
        box((0.62, 0.55, 0.2), (x, y - 0.18, F + 0.3), p, self.r, bevel=0.06, line=0.012)
        box((0.62, 0.18, 1.0), (x, y + 0.16, F + 0.72), p, self.r, bevel=0.07, rot=(-0.1, 0, 0), line=0.012)
        box((0.4, 0.08, 0.2), (x, y + 0.06, F + 1.12), Paint("#f6f4ee", shade=0.75), self.r, bevel=0.03, line=0.01)

    def luggage(self):
        F = -1.56
        for x, w, h, c, a in ((-2.15, 0.62, 0.72, "#e2443a", 0), (-1.45, 0.55, 0.55, "#35a7c9", 0.05), (1.5, 0.6, 0.7, "#8bc34a", -0.04), (2.2, 0.6, 0.56, "#9b59b6", 0)):
            e = empty((x, 0.1, F), self.r)
            e.rotation_euler.z = a
            p = Paint(c, shade=0.58)
            box((w, 0.45, h), (0, 0, h / 2), p, e, bevel=0.06, line=0.014)
            for k in (-0.15, 0.15):
                box((0.05, 0.47, h - 0.14), (k, 0, h / 2), Paint("#ffffff", shade=0.6), e, bevel=0.01, line=0)
            box((0.22, 0.08, 0.05), (0, 0, h + 0.05), Paint("#23262e"), e, bevel=0.01, line=0.01)
        e = self.hot = empty((0.02, -0.05, F), self.r)
        self.hot_p = Paint("#f4b72f", shade=0.58)
        box((1.15, 0.5, 0.78), (0, 0, 0.39), self.hot_p, e, bevel=0.07, line=0.016)
        for k in (-0.35, 0, 0.35):
            box((0.06, 0.52, 0.62), (k, 0, 0.39), Paint("#ffe08a", shade=0.8), e, bevel=0.01, line=0)
        box((0.32, 0.08, 0.06), (0, 0, 0.83), Paint("#23262e"), e, bevel=0.01, line=0.01)


def world(p, loc):
    """Plane coordinates to scene coordinates."""
    return tuple(a + b for a, b in zip(p.r.location, loc))


# --- shots ----------------------------------------------------------------
def hook(st):
    st.workshop()
    c = Case((0.1, 1.0, 0.06), -6)
    c.angle(105)
    b = Bank((0, -1.9, 0.06), 14, guts=False)

    def pose(t):
        # Held up on "allowed", dropped in the case, thrown out on "forbidden".
        lift = ease(t, -0.4, 0.35) * (1 - ease(t, T["no"] - 0.75, T["no"] - 0.4))
        go = ease(t, T["no"] - 0.75, T["no"] - 0.25)
        out = ease(t, T["no"], T["no"] + 0.42)
        inn = go * (1 - out)  # smaller while it lies in the case, so it fits
        x, y = 0.12 * inn, -1.9 + 2.9 * inn
        z = 0.06 + (0.75 + 0.07 * math.sin(t * 5)) * lift + 1.5 * math.sin(math.pi * go) * (go < 1) + 0.42 * (go >= 1) * (1 - out) + 1.7 * math.sin(math.pi * out) * (0 < out < 1)
        b.r.location = (x, y, z)
        b.r.rotation_euler = (0.5 * lift - math.tau * out, 0.16 * math.sin(t * 3.4) * lift, math.radians(14 - 20 * go + 16 * out))
        b.r.scale = (0.94 - 0.18 * inn,) * 3
        sq = 0.1 * math.exp(-9 * (t - T["no"])) if t >= T["no"] else 0
        c.r.scale = (1 + sq, 1 + sq, 1 - sq)
        c.angle(105 - 14 * math.sin(math.pi * min(1, max(0, (t - T["no"]) / 0.3))))
        w = ease(t, T["no"] - 1.0, T["no"] - 0.2)
        near = ease(t, T["why"] - 0.15, T["why"] + 0.4)
        st.orbit(-18 + 3.4 * t, 8.4 + 2.0 * w - 1.7 * near, 4.6 + 1.0 * w, (0.22 * (1 - w), -1.35 + 1.0 * w - 0.95 * near, 0.25 + 0.35 * w - 0.35 * near))
    return pose


def opened(st):
    st.workshop()
    b = Bank((0, 0, 0.06), 30)

    def pose(t):
        k = max(0, t - T["lift"])
        b.lid.location.z = Bank.H + 0.12 * pop(t, T["lift"] - 0.12, 0.2) + 9 * k * k
        b.lid.rotation_euler = (2.2 * k * k, 0.8 * k * k, 0.5 * k)
        for i, (e, _) in enumerate(b.cells):
            s = 0.8 + 0.2 * pop(t, T["lift"] + 0.15 + i * 0.05)
            e.scale = (s, s, s)
        st.orbit(16 - (t - T["open"]) * 12, 7.6 - 1.3 * ease(t, T["open"], T["inside"]), 6.2, (0, 0, 0.2))
    return pose


def inside(st):
    st.workshop()
    b = Bank((0, 0, 0.06), 0)
    hide(b.lid, True)
    bolts = [ball(0.055, (0, 0, 0), Paint("#ffd21f", shade=0.92), line=0.014) for _ in range(20)]

    def pose(t):
        for i, (e, p) in enumerate(b.cells):
            k = pop(t, T["inside"] + 0.1 + i * 0.13, 0.35)
            e.location.z = 0.25 + 0.34 * math.sin(math.pi * min(1, max(0, (t - T["inside"] - 0.1 - i * 0.13) / 0.5)))
            f = ease(t, T["full"], T["full"] + 0.4)
            p.glow(0.35 * f * (0.7 + 0.3 * math.sin(t * 8 + i)))
            e.scale = (0.9 + 0.1 * k,) * 3
        f = ease(t, T["full"], T["full"] + 0.35)
        for i, o in enumerate(bolts):  # energy running up and down the cells
            u = (t * 0.7 + i * 0.137) % 1
            o.scale = (max(1e-4, f * min(1, u * 6, (1 - u) * 6)),) * 3
            o.location = (-0.51 + (i % 4) * 0.34, -0.55 + 1.55 * (u if i % 2 else 1 - u), 0.56 + 0.05 * math.sin(t * 9 + i))
        st.orbit(-20 + (t - T["inside"]) * 9, 6.0 - 0.8 * f, 5.0, (0, 0.05, 0.25))
    return pose


def bad(st):
    st.workshop()
    b = Bank((0, 0, 0.06), 0)
    hide(b.lid, True)
    smoke = Puffs((-0.51, 0.3, 0.5), (-0.6, 0.6, 2.1), 9, 0.26)
    press = empty((-0.51, 0.35, 3))
    box((0.7, 0.8, 0.5), (0, 0, 0.45), Paint("#e2443a", shade=0.6), press, bevel=0.08, edge=Paint("#ff8d7f", shade=0.8))
    can(0.16, 0.24, (0, 0, 0.1), Paint("#c9ced6", shade=0.65), press)
    zig = []
    for k in range(6):
        a = k * math.tau / 6
        o = box((0.05, 0.34, 0.05), (-0.51 + 0.3 * math.cos(a), -0.52 + 0.3 * math.sin(a), 0.62), Paint("#ffd21f", shade=0.97), bevel=0, rot=(0, 0, a - math.pi / 2), line=0.014)
        zig.append(o)

    def pose(t):
        hit = ease(t, T["squeeze"] - 0.22, T["squeeze"] + 0.02)
        back = ease(t, T["squeeze"] + 0.55, T["squeeze"] + 0.95)
        press.location.z = 0.42 + 3 * (1 - hit) + 4 * back
        dent = ease(t, T["squeeze"] - 0.02, T["squeeze"] + 0.05)
        e = b.cells[0][0]
        e.scale = (1 + 0.1 * dent, 1, 1 - 0.28 * dent)
        s = t - T["short"]
        for i, o in enumerate(zig):
            k = pop(t, T["short"], 0.15) * (1 - ease(t, T["short"] + 0.7, T["short"] + 0.9)) * (0.7 + 0.5 * math.sin(t * 40 + i * 2))
            o.scale = (max(k, 1e-4),) * 3
        h = 0.25 * ease(t, T["short"], T["short"] + 0.2) + 0.75 * ease(t, T["hot"], T["hot"] + 0.6)
        b.heat(0, h * (0.9 + 0.1 * math.sin(t * 14)))
        smoke.run(t, ease(t, T["hot"], T["hot"] + 0.5), 0.7)
        j = 0.015 * h * math.sin(t * 45)
        e.location.x = -0.51 + j
        near = ease(t, T["short"] - 0.3, T["short"] + 0.4)
        shake = 0.05 * math.exp(-8 * (t - T["squeeze"])) * math.sin(t * 60) if t > T["squeeze"] else 0
        st.orbit(22 - (t - T["bad"]) * 6.5, 6.2 - 0.9 * near, 4.6 - 0.4 * near, (-0.15 * near, 0, 0.4 + shake + 0.2 * near))
    return pose


def chain(st):
    st.workshop()
    b = Bank((0, 0, 0.06), 0)
    hide(b.lid, True)
    at = [T["chain"] - 1, T["next"], T["rest"], T["rest"] + 0.32]
    smoke = [Puffs((-0.51 + i * 0.34, 0.5, 0.5), (-0.7 + i * 0.45, 0.9, 2.7), 6, 0.3, "#6f7280") for i in range(4)]
    fire = [Fire((-0.51 + i * 0.34, -0.15, 0.4), 0.95) for i in range(4)]

    def pose(t):
        for i in range(4):
            k = ease(t, at[i], at[i] + 0.25)
            b.heat(i, k * (0.92 + 0.08 * math.sin(t * 15 + i)))
            e = b.cells[i][0]
            e.scale = (1 + 0.12 * math.sin(math.pi * min(1, max(0, (t - at[i]) / 0.3))),) * 3
            fire[i].burn(t + i, pop(t, at[i] + 0.05, 0.3) * (0.75 if i == 0 else 1))
            smoke[i].run(t + i * 0.3, k, 0.75)
        st.orbit(-26 + (t - T["chain"]) * 9, 6.4 + 1.6 * ease(t, T["rest"] - 0.2, T["rest"] + 0.5), 3.6, (0, 0, 0.6 + 0.25 * ease(t, T["rest"], T["rest"] + 0.4)))
    return pose


def set_plane(st):
    st.workshop(tools=False)
    st.sun_from(-2.2, -6, 4.2)
    p = Plane()
    p.luggage()
    return p


def up(st):
    p = set_plane(st)
    F = Plane.FLOOR
    tiny = Bank((0.0, 0.42, F + 0.5), 0, guts=False, parent=p.r)
    tiny.r.scale = (0.24,) * 3
    spot = world(p, (0.0, 0.42, F + 0.65))
    smoke = Puffs(spot, (spot[0] - 0.1, spot[1], spot[2] + 1.15), 8, 0.17, "#6f7280", 0.2)
    fire = Fire(spot, 0.5)
    crew = person((1.35, -0.75, F + 0.07), "#2f5fc4", "#2b1a12", p.r, crew=True, rot=-48)
    red = Paint("#e8322a", shade=0.62)
    ext = empty((-0.28, -0.2, 0.62), crew)
    can(0.11, 0.42, (0, 0, 0), red, ext, line=0.012), can(0.05, 0.1, (0, 0, 0.26), Paint("#23262e"), ext, line=0.01)
    ball(0.075, (0.02, 0.05, 0.12), Paint("#f0b98a", shade=0.62), ext, line=0.01)
    bottle = empty((-0.28, -0.2, 0.72), crew)
    can(0.09, 0.32, (0, 0, 0), Paint("#6fd3ff", shade=0.8), bottle, line=0.012), can(0.045, 0.1, (0, 0, 0.2), Paint("#ffffff", shade=0.8), bottle, line=0.01)
    ball(0.075, (0.02, 0.05, -0.02), Paint("#f0b98a", shade=0.62), bottle, line=0.01)
    hand = world(p, (0.95, -0.55, F + 0.98))
    foam = Puffs(hand, spot, 9, 0.13, "#ffffff", 0.1, 0.85)
    drops = Puffs(hand, spot, 10, 0.075, "#38b6ff", 0.1, 0.9)

    def pose(t):
        off = ease(t, T["spray"] + 0.25, T["spray"] + 0.75)
        a, w = ease(t, T["spray"], T["spray"] + 0.12), ease(t, T["water"], T["water"] + 0.12)
        fire.burn(t, ease(t, T["up"] + 0.2, T["smoke"]) * (1 - off))
        smoke.run(t, ease(t, T["up"], T["up"] + 0.3) * (1 - 0.55 * off - 0.4 * ease(t, T["water"] + 0.4, T["water"] + 1.2)), 0.7)
        foam.run(t, a * (1 - ease(t, T["water"] - 0.15, T["water"])), 1.8)
        drops.run(t, w, 1.7)
        hide(ext, t >= T["water"] - 0.06), hide(bottle, t < T["water"] - 0.06)
        come = ease(t, T["up"] + 0.35, T["smoke"] + 0.1)
        crew.location = (2.6 - 1.25 * come, -0.75, F + 0.07 + 0.09 * abs(math.sin(t * 9)) * (0 < come < 1))
        near = ease(t, T["up"] + 0.25, T["smoke"] + 0.15)
        st.orbit(-14 + (t - T["up"]) * 3.6, 27 - 17.1 * near, 4.5 - 2.9 * near, world(p, (0.35, 0, 0.2 + 0.35 * near)))
    return pose


def down(st):
    p = set_plane(st)
    x, y, z = world(p, (0.02, -0.05, -1.56))
    smoke = Puffs((x, y, z + 0.8), (x - 0.5, y - 0.45, z + 1.5), 9, 0.22, "#5d606d", 0.55)
    fire = [Fire((x - 0.3 + 0.3 * i, y - 0.05, z + 0.72), 0.42) for i in range(3)]
    gas = [Puffs(world(p, (gx, -0.2, -0.16)), (x + gx * 0.4, y - 0.3, z + 0.7), 8, 0.2, "#e9f6ff", 0.35, 0.88) for gx in (-1.3, 1.3)]
    for gx in (-1.3, 1.3):
        can(0.09, 0.14, (gx, -0.2, -0.13), Paint("#e8322a", shade=0.65), p.r, line=0.012)

    def pose(t):
        g = ease(t, T["gas"] + 0.5, T["gas"] + 0.9) * (1 - ease(t, T["still"] + 0.3, T["still"] + 0.8))
        for a in gas:
            a.run(t, g, 1.0)
        low = ease(t, T["choke"], T["choke"] + 0.6)
        back = ease(t, T["still"] + 0.55, T["still"] + 0.95)
        for i, f in enumerate(fire):
            f.burn(t + i, ease(t, T["down"], T["nobody"]) * (1 - low) + 1.25 * back)
        p.hot_p.blend("#f4b72f", "#ff4a1c", 0.35 * ease(t, T["down"], T["nobody"]) + 0.6 * ease(t, T["still"], T["still"] + 0.4))
        p.hot_p.glow(0.5 * ease(t, T["still"], T["still"] + 0.4) * (0.7 + 0.3 * math.sin(t * 13)))
        smoke.run(t, ease(t, T["down"] + 0.1, T["nobody"]), 0.6)
        fall = ease(t, T["down"] - 0.1, T["down"] + 0.55)  # the camera drops through the floor
        near = ease(t, T["gas"], T["gas"] + 0.8)
        st.orbit(-4 + (t - T["down"]) * 2.6, 9.9 - 0.9 * fall - 0.7 * near, 1.6 - 0.9 * fall, world(p, (0.1, 0, 0.55 - 1.4 * fall)))
    return pose


def rule(st):
    st.workshop()
    b = [Bank((x, y, 0.06), r, guts=False) for x, y, r in ((-1.0, 0.35, 6), (0.95, 0.1, -8))]

    def pose(t):
        for i, o in enumerate(b):
            at = (T["rule"] + 0.2, T["two"])[i]
            o.r.location.z = 0.06 + drop(t, at, 5)
            hide(o.r, t < at - 0.32)
            if t >= at - 0.32:
                k = 1 + 0.07 * math.sin(math.pi * min(1, max(0, (t - T["wh"] - i * 0.1) / 0.35)))
                o.r.scale = (k, k, k)
        near = ease(t, T["wh"] - 0.4, T["wh"] + 0.4)
        st.orbit(-16 + (t - T["rule"]) * 4.5, 10.8 - 0.9 * near, 7.4 - 0.4 * near, (0.05, 0.2, 0.2))
    return pose


def mah(st):
    st.workshop()
    b = Bank((0, 0, 0.06), 0, guts=False)

    def pose(t):
        k = 1 + 0.25 * math.sin(math.pi * min(1, max(0, (t - T["mah"] - 0.25) / 0.45)))
        b.cap.scale = (k, k, 1)
        j = max(0, t - T["fine"])
        b.r.location.z = 0.06 + (0.7 * math.sin(math.pi * min(1, j / 0.45)) if j else 0)
        b.r.rotation_euler.z = math.radians(-12) + math.tau * ease(t, T["fine"], T["fine"] + 0.45)
        st.orbit(10 - (t - T["mah"]) * 5, 7.6 - 0.8 * ease(t, T["mah"], T["fine"]) + 0.7 * ease(t, T["fine"] - 0.1, T["fine"] + 0.15), 6.0, (0, 0.05, 0.25))
    return pose


def cover(st):
    st.workshop()
    b = Bank((0, 0.4, 0.06), 0, guts=False)
    tape = empty((0, 0, 0))
    box((1.42, 0.03, 0.27), (0, 0, 0), Paint("#ff7a2f", shade=0.7), tape, bevel=0.01, line=0.016)
    plug = empty((0, 0, 0))
    dark = Paint("#3a3f4e", shade=0.62)
    box((0.3, 0.42, 0.2), (0, 0, 0), dark, plug, bevel=0.05), box((0.17, 0.2, 0.08), (0, 0.28, 0), Paint("#c9ced6", shade=0.7), plug, bevel=0.02, line=0.01)
    cable([(0, -0.2, 0), (0.1, -0.9, -0.05), (0.9, -1.8, -0.12), (2.6, -2.6, -0.14)], 0.055, dark, plug)

    def pose(t):
        k = ease(t, T["ports"] - 0.3, T["ports"] + 0.04)
        tape.location = (1.9 * (1 - k), -0.9 - 1.3 * (1 - k), 0.28 + 0.9 * (1 - k))
        tape.rotation_euler = (0, 0.7 * (1 - k), 0.8 * (1 - k))
        c = t - T["charge"]
        go = ease(t, T["charge"], T["charge"] + 0.4)  # tries to plug in, bounces off
        off = ease(t, T["charge"] + 0.4, T["charge"] + 0.75)
        plug.location = (0.05 * go, -2.9 + 1.5 * go - 1.0 * off, 0.3 + 0.25 * math.sin(math.pi * off))
        plug.rotation_euler.z = -0.5 * off + (0.05 * math.sin(t * 30) if off >= 1 and c < 1.2 else 0)
        hide(plug, c < -0.05)
        st.orbit(-24 + (t - T["cover"]) * 8, 6.6, 2.9, (0.05, -0.65, 0.3))
    return pose


def end(st):
    st.workshop()
    c = Case((0.35, 1.45, 0.06), -5)
    b = Bank((-0.1, -1.6, 0.06), 12, guts=False)

    def pose(t):
        # Lonely in the case, then it jumps out to you and the case shuts.
        out = ease(t, T["alone"] + 0.35, T["alone"] + 0.95)
        b.r.location = (0.35 - 0.45 * out, 1.42 - 3.02 * out, 0.5 - 0.44 * out + 1.6 * math.sin(math.pi * out))
        b.r.rotation_euler = (math.tau * out if out < 1 else 0, 0, math.radians(-5 + 17 * out))
        b.r.scale = (0.76 + 0.18 * out,) * 3
        shut = ease(t, T["alone"] + 1.0, T["alone"] + 1.3)
        c.angle(105 * (1 - shut))
        j = 0.07 * math.exp(-8 * (t - T["alone"] - 1.3)) if t > T["alone"] + 1.3 else 0
        c.r.scale = (1 + j, 1 + j, 1 - j)
        wide = ease(t, T["alone"] - 0.1, T["alone"] + 0.8)
        near = ease(t, T["you"] - 0.2, T["you"] + 0.6)
        st.orbit(14 - (t - T["end"]) * 3.4, 7.0 + 3.2 * wide - 0.7 * near, 5.4 + 0.3 * wide, (0.25 - 0.1 * wide, 1.0 - 1.25 * wide - 0.4 * near, 0.4 - 0.3 * wide))
    return pose


SHOTS = {
    "hook": (0, T["open"], hook), "open": (T["open"], T["inside"], opened), "inside": (T["inside"], T["bad"], inside),
    "bad": (T["bad"], T["chain"], bad), "chain": (T["chain"], T["up"], chain), "up": (T["up"], T["down"], up),
    "down": (T["down"], T["rule"], down), "rule": (T["rule"], T["mah"], rule), "mah": (T["mah"], T["cover"], mah),
    "cover": (T["cover"], T["end"], cover), "end": (T["end"], T["stop"], end),
}
