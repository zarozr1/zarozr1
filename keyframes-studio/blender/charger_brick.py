"""Comic 3D shots for the charger-brick reel. Times are seconds of the voice."""
import math
import random

from toon import Paint, Studio, ball, box, cable, can, drop, ease, empty, pop, ring, text

STUDIO = Studio
T = dict(gamer=3.0, brick=4.2, open=4.88, lift=5.1, inside=6.24, parts=8.64, down=10.52, smooth=11.32, compare=12.44,
         mac=14.96, that=16.44, w380=17.24, bigger=18.8, big=19.32, heat=19.92, full=22.86, why=24.88, feed=26.44,
         run=28.08, gpu=30.05, draw=31.36, more=33.64, pull=35.65, weak=38.0, stutter=39.12, end=40.3, you=43.8, stop=47.7)


def small_charger(loc=(0, 0, 0), rot=0.0):
    """140 W: a white square block."""
    r = empty(loc)
    r.rotation_euler.z = math.radians(rot)
    w, e = Paint("#f3f1ea", shade=0.66), Paint("#ffffff", shade=0.8)
    box((0.76, 0.3, 0.76), (0, 0, 0.38), w, r, bevel=0.08, edge=e)
    box((0.2, 0.03, 0.09), (0, -0.155, 0.3), Paint("#3a3d45"), r, bevel=0.02, line=0.008)
    for x in (-0.12, 0.12):
        box((0.045, 0.3, 0.16), (x, 0.28, 0.45), Paint("#c9ced6"), r, bevel=0.01, line=0.01)
    return r


class Brick:
    """380 W: 2.1 long (y), 1.05 wide, open on top once the lid is gone."""
    L, W, H = 2.1, 1.05, 0.42

    def __init__(self, loc=(0, 0, 0.06), rot=0.0, inside=True, read=-1):
        self.r = empty(loc)
        self.r.rotation_euler.z = math.radians(rot)
        L, W, H = self.L, self.W, self.H
        shell, edge = Paint("#2b2f3a", shade=0.55), Paint("#59607a", shade=0.7)
        kw = dict(bevel=0.03, edge=edge)
        box((W, L, 0.08), (0, 0, 0.04), shell, self.r, **kw)
        for s in (-1, 1):
            box((0.06, L, H - 0.05), (s * (W / 2 - 0.03), 0, H / 2), shell, self.r, **kw)
            box((W, 0.06, H - 0.05), (0, s * (L / 2 - 0.03), H / 2), shell, self.r, **kw)
        self.lid = empty((0, 0, H), self.r)
        turn = (0, 0, read * math.pi / 2)  # which side the label is read from
        box((W, L, 0.1), (0, 0, 0), shell, self.lid, bevel=0.045, edge=edge)
        box((0.66, 1.34, 0.02), (0, 0.08, 0.05), Paint("#1d2028"), self.lid, bevel=0.02, line=0.008)
        text("Leesh.tech", 0.23, (-0.08 * read, 0.08, 0.066), Paint("#ffc93c", shade=0.8), self.lid, rot=turn)
        text("380W", 0.13, (0.16 * read, 0.08, 0.066), Paint("#ffffff", shade=0.8), self.lid, rot=turn)
        # Inlet at the front (-y), output cable at the back (+y).
        box((0.42, 0.3, 0.3), (0, -L / 2 - 0.13, 0.22), Paint("#1c1f27"), self.r, bevel=0.04, edge=edge)
        can(0.09, 0.3, (0, L / 2 + 0.12, 0.22), Paint("#1c1f27"), self.r, rot=(math.pi / 2, 0, 0))
        self.parts, self.paints = {}, {}
        if inside:
            self.guts()

    def part(self, name, x, y):
        e = self.parts[name] = empty((x, y, 0.12), self.r)
        return e

    def paint(self, name, c, **k):
        p = Paint(c, **k)
        self.paints.setdefault(name, []).append((p, c))
        return p

    def guts(self):
        P, L = self.paint, self.L
        thin = dict(line=0.009)
        box((0.9, 1.94, 0.04), (0, 0, 0.1), Paint("#1f9d6b"), self.r, bevel=0.005, **thin)
        steel = P("sink", "#aeb6c4", shade=0.6)
        for x in (-0.4, 0.4):
            e = self.part(f"sink{x}", x, 0.15)
            box((0.05, 1.45, 0.24), (0, 0, 0.12), steel, e, bevel=0.01, **thin)
            for k in range(6):
                box((0.1, 0.05, 0.2), (0, -0.6 + k * 0.24, 0.1), steel, e, bevel=0.005, **thin)
        # Transformer
        e = self.part("trafo", 0, 0.42)
        copper = P("trafo", "#e8803a", shade=0.6)
        box((0.56, 0.5, 0.26), (0, 0, 0.13), P("trafo", "#33363f"), e, bevel=0.03, **thin)
        box((0.58, 0.24, 0.29), (0, 0, 0.145), P("trafo", "#ffd34d", shade=0.6), e, bevel=0.02, **thin)
        for y in (-0.16, 0.16):
            for k in range(3):
                can(0.035, 0.5, (0, y - 0.07 + k * 0.07, 0.272), copper, e, rot=(0, math.pi / 2, 0), bevel=0, line=0.008, verts=12)
        # Big input capacitor lying down, plus the smoothing row
        e = self.part("cap", -0.16, -0.33)
        can(0.13, 0.62, (0, 0, 0.13), P("cap", "#3f6fd8", shade=0.55), e, rot=(math.pi / 2, 0, 0), **thin)
        box((0.05, 0.56, 0.02), (0.04, 0, 0.255), P("cap", "#dfe8ff", shade=0.8), e, bevel=0, line=0)
        can(0.115, 0.03, (0, -0.32, 0.13), P("cap", "#d9dee8", shade=0.7), e, rot=(math.pi / 2, 0, 0), bevel=0.005, **thin)
        for i, (x, y) in enumerate(((-0.24, 0.84), (-0.08, 0.84), (0.08, 0.84), (0.24, 0.84))):
            e = self.part(f"out{i}", x, y)
            can(0.07, 0.24, (0, 0, 0.12), P("cap", "#3f6fd8", shade=0.55), e, **thin)
            can(0.058, 0.02, (0, 0, 0.245), P("cap", "#d9dee8", shade=0.7), e, bevel=0.004, **thin)
        # Coils
        for i, (x, y, s) in enumerate(((0.16, -0.2, 1), (0.17, -0.5, 0.85), (-0.12, 0.02, 0.0))):
            if not s:
                continue
            e = self.part(f"coil{i}", x, y)
            ring(0.1 * s, 0.05 * s, (0, 0, 0.13), P("coil", "#e8803a", shade=0.6), e, rot=(math.pi / 2, 0, 0), **thin)
            for k in range(10):
                a = k * math.tau / 10
                ring(0.056 * s, 0.013, (0.1 * s * math.cos(a), 0, 0.13 + 0.1 * s * math.sin(a)), P("coil", "#ffc07a", shade=0.7), e, rot=(0, math.pi / 2 - a + math.pi / 2, 0), line=0)
        # Small colourful parts
        for i, (x, y, c) in enumerate(((0.12, -0.74, "#f2503f"), (0.28, -0.74, "#f2503f"), (-0.18, -0.78, "#ffd34d"))):
            e = self.part(f"red{i}", x, y)
            box((0.11, 0.17, 0.16), (0, 0, 0.08), P("red", c, shade=0.6), e, bevel=0.03, **thin)
        for i, (x, y) in enumerate(((-0.02, -0.68), (0.0, 0.06), (0.22, 0.05))):
            e = self.part(f"blue{i}", x, y)
            can(0.06, 0.035, (0, 0, 0.08), P("blue", "#38b6ff", shade=0.6), e, rot=(math.pi / 2, 0, 0.4), **thin)
        for i in range(5):
            e = self.part(f"chip{i}", -0.26 + i * 0.11, 0.72 if i % 2 else 0.09)
            box((0.08, 0.05, 0.05), (0, 0, 0.025), P("chip", "#22252d"), e, bevel=0.006, line=0.006)

    def heat(self, k):
        for name, l in self.paints.items():
            for p, c in l:
                p.blend(c, "#ff4a1c", 0.9 * k)
                p.glow(0.55 * k)


class Laptop:
    """Open gaming laptop, 3.9 wide. The deck slides away to show fans and GPU."""

    def __init__(self, loc=(0, 0, 0.06), rot=0.0, cut=False):
        self.r = empty(loc)
        self.r.rotation_euler.z = math.radians(rot)
        body, edge = Paint("#2b2f3a", shade=0.55), Paint("#59607a", shade=0.7)
        W, D = 3.9, 2.6
        box((W, D, 0.2), (0, 0, 0.1), body, self.r, bevel=0.05, edge=edge)
        self.glow = Paint("#ff3b6b", shade=0.8)
        box((W - 0.5, 0.04, 0.05), (0, -D / 2 - 0.005, 0.09), self.glow, self.r, bevel=0.01, line=0.006)
        self.keys, self.fans = [], []
        if cut:
            box((W - 0.3, D - 0.3, 0.03), (0, 0, 0.205), Paint("#1f7a5a"), self.r, bevel=0.01, line=0.01)
            for x in (-1.25, 1.25):
                can(0.58, 0.1, (x, 0.45, 0.26), Paint("#3d4353"), self.r, line=0.012)
                f = empty((x, 0.45, 0.33), self.r)
                self.fans.append(f)
                for k in range(9):
                    a = k * math.tau / 9
                    box((0.4, 0.09, 0.03), (0.3 * math.cos(a), 0.3 * math.sin(a), 0), Paint("#8f98ab"), f, bevel=0.01, rot=(0.4, 0, a + 0.5), line=0.008)
                can(0.13, 0.08, (0, 0, 0.01), Paint("#ff3b6b", shade=0.7), f, line=0.01)
            for y in (0.95, 0.75):
                cable([(-1.25, y, 0.27), (0, y - 0.35, 0.28), (1.25, y, 0.27)], 0.05, Paint("#e8803a", shade=0.6), self.r, line=0.01)
            box((0.9, 0.9, 0.06), (0, -0.05, 0.25), Paint("#1c6b4f"), self.r, bevel=0.02, line=0.012)
            self.gpu = Paint("#8e97a8", shade=0.6)
            self.chip = empty((0, -0.05, 0.28), self.r)
            box((0.6, 0.6, 0.09), (0, 0, 0.045), self.gpu, self.chip, bevel=0.02, line=0.014)
            text("GPU", 0.2, (0, 0, 0.095), Paint("#15171d"), self.chip)
            for k in range(8):
                box((0.2, 0.12, 0.05), (-0.62 if k < 4 else 0.62, -0.38 + (k % 4) * 0.22, 0.25), Paint("#22252d"), self.r, bevel=0.01, line=0.008)
            box((1.5, 0.42, 0.06), (0, -0.92, 0.25), Paint("#3a3f4e"), self.r, bevel=0.03, line=0.012)
        else:
            box((3.3, 1.2, 0.02), (0, 0.32, 0.2), Paint("#171a21"), self.r, bevel=0.01, line=0.008)
            for row in range(5):
                for col in range(14):
                    p = Paint("#ff3b6b", shade=0.8)
                    box((0.19, 0.18, 0.05), (-1.5 + col * 0.231, 0.8 - row * 0.235, 0.225), p, self.r, bevel=0.02, line=0.007)
                    self.keys.append((p, col, row))
            box((1.2, 0.62, 0.012), (0, -0.82, 0.203), Paint("#3a3f4e"), self.r, bevel=0.01, line=0.008)
        # Screen, hinged at the back and tilted
        self.s = empty((0, D / 2 - 0.05, 0.2), self.r)
        self.s.rotation_euler.x = math.radians(-14)
        box((W, 0.1, 2.5), (0, 0, 1.27), body, self.s, bevel=0.05, edge=edge)
        self.screen = Paint("#152247", shade=0.95)
        box((W - 0.24, 0.02, 2.2), (0, -0.055, 1.3), self.screen, self.s, bevel=0, line=0.008)

    def face(self, x, z, y=-0.075):
        """An empty lying on the screen: x right, z up."""
        e = empty((x, y, z), self.s)
        e.rotation_euler.x = math.pi / 2
        return e

    def battery(self):
        e = self.battery_e = self.face(0, 1.75)
        w = Paint("#ffffff", shade=0.95)
        box((1.5, 0.66, 0.01), (0, 0, 0), w, e, bevel=0.0, line=0)
        box((1.38, 0.54, 0.012), (0, 0, 0.004), self.screen, e, bevel=0, line=0)
        box((0.09, 0.26, 0.01), (0.8, 0, 0), w, e, bevel=0, line=0)
        self.bar = Paint("#4be08a", shade=0.95)
        self.bars = [box((0.28, 0.42, 0.012), (-0.495 + i * 0.33, 0, 0.012), self.bar, e, bevel=0, line=0) for i in range(4)]
        self.pct = text("100%", 0.62, (0, -0.92, 0.004), w, e)
        text("Leesh.tech", 0.23, (0, -1.38, 0.004), Paint("#ffc93c", shade=0.95), e)

    def game(self):
        """A little racing game, so there is something to stutter."""
        e = self.face(0, 1.3)
        box((3.6, 0.95, 0.004), (0, -0.6, 0), Paint("#474c5c", shade=0.95), e, bevel=0, line=0)
        box((3.6, 0.3, 0.005), (0, 0.0, 0.001), Paint("#4bb35a", shade=0.95), e, bevel=0, line=0)
        self.stripes = [box((0.5, 0.07, 0.006), (0, -0.62, 0.004), Paint("#ffffff", shade=0.95), e, bevel=0, line=0) for _ in range(5)]
        self.trees = [can(0.24, 0.006, (0, 0.24, 0.004), Paint("#2f8d47", shade=0.95), e, bevel=0, line=0, verts=7) for _ in range(5)]
        c = self.car = empty((0, -0.45, 0.02), e)
        red = Paint("#ff4b3a", shade=0.95)
        box((1.0, 0.2, 0.01), (0, 0, 0), red, c, bevel=0, line=0.012)
        box((0.45, 0.2, 0.01), (-0.05, 0.18, 0), red, c, bevel=0, line=0.012)
        for x in (-0.3, 0.32):
            can(0.13, 0.016, (x, -0.11, 0.008), Paint("#15171d"), c, bevel=0, line=0)
        self.low = empty((1.2, 0.72, 0.01), e)
        box((0.86, 0.42, 0.01), (0, 0, 0), Paint("#e8322a", shade=0.95), self.low, bevel=0, line=0.02)
        text("12%", 0.32, (0, 0, 0.008), Paint("#ffffff", shade=0.95), self.low)

    def play(self, d):
        for i, s in enumerate(self.stripes):
            x = (i * 0.9 - d) % 4.5 - 2.25
            s.location.x, s.scale = x, (1, 1, 1) if abs(x) < 1.5 else (0, 0, 0)
        for i, s in enumerate(self.trees):
            x = (i * 0.95 - d * 0.6) % 4.75 - 2.37
            s.location.x, s.scale = x, (1, 1, 1) if abs(x) < 1.5 else (0, 0, 0)
        self.car.location.y = -0.45 + 0.02 * math.sin(d * 9)


def macbook(loc, rot=0.0):
    r = empty(loc)
    r.rotation_euler.z = math.radians(rot)
    g, e = Paint("#b9bec8", shade=0.62), Paint("#eef1f6", shade=0.8)
    box((3.4, 2.35, 0.1), (0, 0, 0.05), g, r, bevel=0.04, edge=e)
    box((3.4, 2.35, 0.06), (0, 0, 0.14), g, r, bevel=0.03, edge=e)
    return r


class Sparks:
    """Yellow drops of electricity running along a path."""

    def __init__(self, path, n=8, r=0.06, color="#ffd21f"):
        self.path, self.r = path, r
        self.b = [ball(1, (0, 0, 0), Paint(color, shade=0.9), line=0.22) for _ in range(n)]

    def at(self, u):
        u = min(max(u, 0), 0.9999) * (len(self.path) - 1)
        a, b, f = self.path[int(u)], self.path[int(u) + 1], u % 1
        return [x + (y - x) * f for x, y in zip(a, b)]

    def run(self, t, speed=0.55, on=1.0, jitter=0.0):
        for i, b in enumerate(self.b):
            u = (t * speed + i / len(self.b)) % 1
            x, y, z = self.at(u)
            s = self.r * on * min(1, u * 8, (1 - u) * 8)
            b.scale = (s, s, s)
            j = jitter * math.sin(t * 31 + i * 2.4)
            b.location = (x + j, y, z + j * 0.6)


def hide(e, on):
    e.scale = (1e-4, 1e-4, 1e-4) if on else (1, 1, 1)


# --- shots ----------------------------------------------------------------
def hook(st):
    st.workshop()
    small_charger((-3.3, -1.7, 0.06), 20)
    macbook((-3.2, 0.7, 0.06), -10)
    cable([(-3.35, -1.86, 0.36), (-3.5, -2.25, 0.16), (-4.1, -2.35, 0.13), (-4.95, -1.4, 0.13), (-5.1, 0.2, 0.13), (-4.9, 0.9, 0.13)], 0.035, Paint("#f3f1ea", shade=0.66))
    l = Laptop((3.0, 1.3, 0.06), 8)
    l.battery()
    b = Brick((3.0, -1.5, 0.06), 62, inside=False)

    def pose(t):
        b.r.location.z = 0.06 + drop(t, T["brick"], 5)
        sq = 0.12 * math.exp(-9 * max(0, t - T["brick"])) if t >= T["brick"] else 0
        b.r.scale = (1 + sq, 1 + sq, 1 - sq)
        if t < T["brick"] - 0.32:  # still waiting above the frame
            hide(b.r, True)
        w = ease(t, T["gamer"] - 0.35, T["gamer"] + 0.2)
        shake = 0.09 * math.exp(-7 * (t - T["brick"])) * math.sin((t - T["brick"]) * 60) if t >= T["brick"] else 0
        hide(l.r, t < 2.4)  # its corner would peek into the first frames
        # Starts right on the little charger, pulls back to show the whole laptop.
        c, back = ease(t, 1.7, 2.3) * (1 - w), ease(t, -0.5, 1.7)
        dist = 5.0 + 4.0 * back - 1.4 * c
        st.orbit(-34 + 22 * back + 22 * w - t, dist * (1 - w) + 11.2 * w, (3.6 + 2.8 * back - 0.8 * c) * (1 - w) + 6.8 * w,
                 (-3.3 + 6.3 * w, (-1.4 + 1.3 * back - 0.6 * c) * (1 - w) + 0.1 * w, 0.4 + 0.3 * w + shake))
    return pose


def opened(st):
    st.workshop()
    b = Brick((0, 0, 0.06), 48)

    def pose(t):
        k = max(0, t - T["lift"])
        b.lid.location.z = Brick.H + (0.12 * pop(t, T["lift"] - 0.12, 0.2) + 9 * k * k)
        b.lid.rotation_euler = (2.2 * k * k, 0.8 * k * k, 0.5 * k)
        for i, e in enumerate(b.parts.values()):
            s = 0.55 + 0.45 * pop(t, T["lift"] + 0.12 + (i % 7) * 0.035)
            e.scale = (1, 1, s)
        st.orbit(12 - (t - T["open"]) * 14, 6.2 - 1.2 * ease(t, T["open"], T["inside"]), 5.6, (0, 0, 0.15))
    return pose


def inside(st):
    st.workshop()
    b = Brick((0, 0, 0.06), 0)
    b.lid.scale = (0, 0, 0)
    cable([(0, -1.3, 0.28), (0.1, -2.4, 0.12), (-0.5, -4.2, 0.12), (0.4, -7, 0.12)], 0.08, Paint("#1c1f27"))
    cable([(0, 1.3, 0.28), (0.1, 2.2, 0.12), (1.2, 3.6, 0.12), (4, 4.2, 0.12)], 0.06, Paint("#1c1f27"))
    wall = Sparks([(0.4, -7, 0.4), (-0.5, -4.2, 0.4), (0.1, -2.4, 0.42), (0, -1.25, 0.6), (0, -0.75, 0.62), (0, 0.1, 0.62)], 9, 0.1)
    calm = Sparks([(0, 0.55, 0.66), (0, 0.85, 0.62), (0, 1.3, 0.55), (0.1, 2.2, 0.4), (1.2, 3.6, 0.4)], 6, 0.055, "#6ee7ff")

    def pose(t):
        wall.run(t, 0.75, ease(t, T["inside"], T["inside"] + 0.4), 0.07)
        calm.run(t, 0.35, ease(t, T["down"] + 0.2, T["down"] + 0.7))
        for name, e in b.parts.items():
            base = 1.0
            if t >= T["parts"]:
                i = (e.location.y + 1) / 2
                base += 0.22 * math.sin(math.pi * min(1, max(0, (t - T["parts"] - i * 0.9) / 0.4)))
            if name == "trafo" and t >= T["down"]:
                base += 0.35 * pop(t, T["down"], 0.3) * (1 - ease(t, T["smooth"], T["smooth"] + 0.3))
            if (name.startswith("out") or name == "cap") and t >= T["smooth"]:
                base += 0.35 * pop(t, T["smooth"], 0.3)
            e.scale = (base,) * 3
        for key, a, z in (("trafo", T["down"], T["smooth"]), ("cap", T["smooth"], 99)):
            for p, c in b.paints[key]:
                p.glow(0.45 * ease(t, a, a + 0.15) * (1 - ease(t, z, z + 0.3)))
        y = -1.9 + 1.5 * ease(t, 7.6, 9.2) + 0.75 * ease(t, 9.6, T["down"] + 0.2) + 0.15 * ease(t, T["smooth"] - 0.1, T["smooth"] + 0.4)
        st.orbit(-24 + (t - T["inside"]) * 6.5, 5.6 - 0.9 * ease(t, T["down"] - 0.4, T["down"] + 0.2), 4.4, (0, y, 0.25))
    return pose


def compare(st):
    st.workshop()
    for x, w in ((-0.95, 1.2), (0.8, 1.45)):
        box((w, 1.2, 0.4), (x, 0.4, 0.26), Paint("#f0e4c8", shade=0.62), bevel=0.05, edge=Paint("#fffaf0", shade=0.8))
    s = small_charger((-0.95, 0.3, 0.46), 10)
    b = Brick((0.8, 0.6, 0.46), 0, inside=False, read=1)  # standing on its end, label to the camera
    b.r.rotation_euler = (math.radians(90), 0, 0)

    def pose(t):
        s.location.z = 0.46 + 0.25 * abs(math.sin((t - T["mac"]) * 6)) * math.exp(-4 * (t - T["mac"])) if t > T["mac"] else 0.46
        b.r.location.z = 0.46 + 1.05 + 0.26 + drop(t, T["that"] + 0.1, 6)
        shake = 0.06 * math.exp(-7 * (t - T["that"] - .1)) * math.sin(t * 60) if t >= T["that"] + .1 else 0
        wide = ease(t, T["mac"] + 0.8, T["that"] + 0.05)  # close on the small one, then room for the big one
        st.orbit(-26 + (t - T["compare"]) * 5, 6.0 - 0.5 * ease(t, T["compare"], T["mac"]) + 3.9 * wide, 2.6 + 0.7 * wide,
                 (-0.8 + 0.8 * wide, 0.4, 0.75 + 0.5 * wide + shake))
    return pose


def hot(st):
    st.workshop()
    b = Brick((0, 0, 0.06), -24)
    b.lid.scale = (0, 0, 0)
    waves = []
    for i in range(7):
        pts = [(0.07 * math.sin(k * 1.5 + i), 0, k * 0.17) for k in range(7)]
        w = cable(pts, 0.03, Paint("#ff7a3c", shade=0.95), line=0.012)
        waves.append((w, -0.35 + 0.35 * (i % 3), -0.8 + i * 0.27, i * 0.37))

    def pose(t):
        g = ease(t, T["bigger"] + 0.1, T["bigger"] + 0.2)
        for i, e in enumerate(b.parts.values()):
            k = 0.5 + 0.62 * pop(t, T["big"] - 0.2 + (i % 5) * 0.04)
            e.scale = (k * g + (1 - g) * .5,) * 3
        h = ease(t, T["heat"], T["heat"] + 0.7)
        b.heat(h * (0.85 + 0.15 * math.sin(t * 9)))
        for w, x, y, p in waves:
            u = (t * 0.8 + p) % 1
            a = math.radians(-24)
            w.location = (x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a), 0.55 + u * 1.1)
            f = h * math.sin(math.pi * u)
            w.scale = (f, f, f) if f > 0.01 else (0, 0, 0)
        st.orbit(18 - (t - T["bigger"]) * 7, 4.7 + 1.0 * ease(t, T["heat"], T["full"]), 4.0, (0, 0, 0.3 + 0.3 * h))
    return pose


def full(st):
    st.workshop()
    l = Laptop((0, 1.2, 0.06), 0)
    l.battery()
    b = Brick((0.75, -2.35, 0.06), 78, inside=False)
    path = [(-0.35, -2.1, 0.2), (-1.4, -1.95, 0.12), (-2.4, -1.1, 0.12), (-2.45, 0.35, 0.14), (-1.95, 0.9, 0.18)]
    cable(path, 0.06, Paint("#1c1f27"))
    e = Sparks([(x, y, z + 0.16) for x, y, z in path], 8, 0.1)

    def pose(t):
        for i, bar in enumerate(l.bars):
            k = pop(t, T["full"] + 0.15 + i * 0.16)
            bar.scale = (max(k, 1e-3),) * 3
        k = 1 + 0.12 * math.sin(math.pi * min(1, max(0, (t - 23.8) / 0.35)))
        l.pct.scale = (k,) * 3
        on = ease(t, T["feed"], T["feed"] + 0.3)
        e.run(t, 0.7, on)
        run = max(0, t - T["run"])
        for p, col, row in l.keys:
            lit = ease(run, (col + row) * 0.045, (col + row) * 0.045 + 0.12)
            p.blend("#4a5164", ("#ff3b6b", "#ffb02e", "#35d0ff")[(col + row + int(max(0, t - 29) * 6)) % 3], lit)
        l.glow.blend("#4a5164", "#ff3b6b", ease(run, 0, 0.2))
        out = ease(t, T["why"] - 0.2, T["why"] + 0.9)
        near = ease(t, T["run"] - 0.3, T["run"] + 0.5)
        st.orbit(-9 + (t - T["full"]) * 2.6, 9.0 + 5.2 * out - 1.8 * near, 4.4 + 3.4 * out, (0, 1.6 - 1.3 * out + 0.4 * near, 1.7 - 0.9 * out))
    return pose


def gpu(st):
    st.workshop()
    l = Laptop((0, 0.4, 0.06), 0, cut=True)
    l.battery()
    s = Sparks([(-1.9, 0.9, 0.55), (-1.2, -0.2, 0.55), (-0.62, -0.15, 0.55), (-0.42, -0.05, 0.5)], 6, 0.085)
    s2 = Sparks([(1.9, 0.9, 0.55), (1.2, -0.2, 0.55), (0.62, -0.15, 0.55), (0.42, -0.05, 0.5)], 6, 0.085)
    c = small_charger((1.25, -1.9, 0.06), -14)

    def pose(t):
        for i, f in enumerate(l.fans):
            f.rotation_euler.z = t * (9 if i else -9)
        k = ease(t, T["draw"] - 0.1, T["draw"] + 0.3)
        for x in (s, s2):
            x.run(t, 1.0, k)
        l.gpu.blend("#8e97a8", "#ff5a2b", k * (0.8 + 0.2 * math.sin(t * 10)))
        l.gpu.glow(0.7 * k)
        z = 1 + 0.35 * pop(t, T["gpu"] + 0.05) + 0.06 * k * math.sin(t * 12)
        l.chip.scale = (z, z, z)
        c.location.z = 0.06 + drop(t, T["more"] + 0.45, 6)
        near = 1 - ease(t, T["more"] - 0.2, T["more"] + 0.5)
        st.orbit(-16 + (t - T["gpu"]) * 4.4, 9.4 - 2.2 * near, 6.6 - 0.9 * near, (0, 0.1 - 0.4 * (1 - near), 0.35))
    return pose


def unplug(st):
    st.workshop()
    l = Laptop((0, 1.2, 0.06), 0)
    l.game()
    p = empty((0, 0, 0))
    dark = Paint("#1c1f27")
    box((0.5, 0.2, 0.17), (-2.2, 0.75, 0.2), dark, p, bevel=0.04, edge=Paint("#59607a", shade=0.7))
    cable([(-2.4, 0.75, 0.2), (-3.0, 0.5, 0.14), (-3.1, -1.0, 0.12), (-2.2, -2.6, 0.12), (-2.6, -5, 0.12)], 0.06, dark, p)

    def pose(t):
        k = ease(t, T["pull"] + 0.12, T["pull"] + 0.42)
        p.location = (-1.6 * k, -0.7 * k, 0.6 * k * (1 - k) * 4)
        p.rotation_euler.z = 0.25 * k
        d = t * 3.4
        if t > T["weak"]:  # the game loses frames: it only moves a few times a second
            step = 0.28 if t < T["stutter"] else 0.42
            d = T["weak"] * 3.4 + math.floor((t - T["weak"]) / step) * step * 1.3
        l.play(d)
        low = ease(t, 37.2, 37.4)
        l.low.scale = (low * (1 + 0.15 * math.sin(t * 14)),) * 3
        dim = 0.55 * ease(t, T["weak"], T["weak"] + 0.2)
        l.screen.blend("#7fd0f5", "#3c6f94", dim)
        for q, col, row in l.keys:
            on = 1 - ease(t, T["pull"] + 0.4, T["pull"] + 0.7)
            q.blend("#4a5164", ("#ff3b6b", "#ffb02e", "#35d0ff")[(col + row + int(t * 6)) % 3], on)
        l.glow.blend("#4a5164", "#ff3b6b", 1 - k)
        near = ease(t, T["pull"] + 0.7, T["pull"] + 1.6)
        jolt = 0.03 * math.sin(math.floor(t / 0.21) * 9) if t > T["stutter"] else 0
        st.orbit(-20 + 18 * near, 12.2 - 3.4 * near, 6.6 - 2.6 * near, (-0.7 + 0.7 * near + jolt, 0.7 + 1.0 * near, 0.7 + 0.8 * near))
    return pose


def end(st):
    st.workshop()
    b = Brick((0.25, 0.25, 0.06), 62)
    s = small_charger((-0.75, -1.35, 0.06), 18)

    def pose(t):
        up = ease(t, T["end"], T["end"] + 0.5) * (1 - ease(t, 42.3, 42.6))
        b.lid.location.z = Brick.H + 0.75 * up
        b.lid.rotation_euler = (0.1 * up, 0.16 * up, 0)
        n = max(0, t - 42.6)
        k = 0.1 * math.exp(-8 * n) if n else 0
        b.r.scale = (1 + k, 1 + k, 1 - k)
        s.scale = (max(1e-3, pop(t, T["you"] + 0.8)),) * 3
        b.heat(0.5 * up)
        wide = ease(t, T["you"] - 0.2, T["you"] + 0.7)
        st.orbit(16 - (t - T["end"]) * 3.4, 5.6 + 1.5 * wide, 4.2 + 0.9 * wide, (0.45 - 0.3 * wide, 0.1 - 0.45 * wide, 0.35))
    return pose


SHOTS = {
    "hook": (0, T["open"], hook), "open": (T["open"], T["inside"], opened), "inside": (T["inside"], T["compare"], inside),
    "compare": (T["compare"], T["bigger"], compare), "hot": (T["bigger"], T["full"], hot), "full": (T["full"], T["gpu"], full),
    "gpu": (T["gpu"], T["pull"], gpu), "unplug": (T["pull"], T["end"], unplug), "end": (T["end"], T["stop"], end),
}
