"""3D shots for the drone-propellers reel. Times are seconds of the voice."""
import math

import bpy

from drone import BLUE, GOLD, GREY, Drone, cylinder, material


def ease(t, a, b):
    x = min(1.0, max(0.0, (t - a) / (b - a)))
    return x * x * (3 - 2 * x)


# Word times (seconds) the motion lands on.
T = dict(spin=5.36, why=7.44, each=9.36, down=10.08, up=11.52, but=13.28, push=14.68, end=17.5)


def hook(st):
    """All four spin clockwise, so the body is thrown the other way."""
    st.floor()
    d = Drone((GOLD,) * 4, (1, 1, 1, 1), arrows=True)

    def pose(t):
        d.spin(t, turns=2.3)
        k = max(0.0, t - T["spin"])
        shake = ease(t, 3.0, T["spin"])
        d.root.rotation_euler = (math.sin(t * 9) * 0.05 * shake + min(k, 1) * 0.12 * math.sin(k * 7),
                                 math.cos(t * 7) * 0.05 * shake,
                                 math.sin(t * 8) * 0.08 * shake + (4.2 * k * k if k < 1 else 4.2 + 8.4 * (k - 1)))
        d.root.location.z = math.sin(t * 2.2) * 0.06
        push = ease(t, -0.6, 0.9)
        st.orbit(1.1 - t * 0.09, 17.6 - 3.8 * push + 1.3 * ease(t, T["spin"] - 0.4, T["spin"] + 0.6), 6.4 + 1.6 * ease(t, 2, 5))
    return pose


def why(st):
    """Hero close-up while the question hangs."""
    st.floor()
    d = Drone((GREY,) * 4)

    def pose(t):
        k = t - T["why"]
        d.spin(t, turns=2.3)
        d.root.rotation_euler = (math.sin(t * 2) * 0.03, math.cos(t * 1.7) * 0.03, 0)
        d.root.location.z = math.sin(t * 2.2) * 0.05
        st.orbit(1.95 - k * 0.22, 7.6 - k * 0.7, 0.7 + k * 0.25, (0, 0.2, 0))
    return pose


def lift(st):
    """Air goes down, the drone goes up."""
    st.floor(-2.6)
    d = Drone((BLUE,) * 4)
    mat = material("air", BLUE, emit=1.5)
    air = []
    for i, hub in enumerate(d.props):
        for k in range(10):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=1, segments=12, ring_count=8)
            o = bpy.context.object
            o.data.materials.append(mat)
            a = k * 2.4 + i
            r = 0.25 + 0.62 * ((k * 0.37) % 1)
            air.append((o, hub.location.x + r * math.cos(a), hub.location.y + r * math.sin(a), (k * 0.61 + i * 0.13) % 1))

    def pose(t):
        rise = ease(t, T["up"], T["up"] + 1.3)
        z = -0.7 + math.sin(t * 2.2) * 0.05 + 1.35 * rise
        d.spin(t, turns=2.3 + 0.2 * rise)
        d.root.location.z = z
        d.root.rotation_euler = (0, math.sin(t * 2) * 0.025, 0)
        on = ease(t, T["down"] - 0.1, T["down"] + 0.35)
        for o, x, y, phase in air:
            p = (t * 1.25 + phase) % 1
            s = 0.055 * on * math.sin(math.pi * p) ** 0.6
            o.scale = (s, s, s * 5) if s > 1e-4 else (0, 0, 0)
            o.location = (x, y, z + 0.3 - p * 2.1)
        st.orbit(1.25 - (t - T["each"]) * 0.07, 14.2, 1.7, (0, 0, -0.35 + 0.35 * rise))
    return pose


def torque(st):
    """One propeller clockwise, body pushed counter-clockwise."""
    st.floor()
    shown = Drone((GOLD, GREY, GREY, GREY), (1, 1, 1, 1))
    from drone import arrow
    holder = bpy.data.objects.new("holder", None)
    bpy.context.collection.objects.link(holder)
    holder.location = (0, 0, -0.9)
    back = [arrow(2.9, BLUE, -1, holder, 0), arrow(2.9, BLUE, -1, holder, 0)]
    back[1].rotation_euler.z = math.pi

    def pose(t):
        k = max(0.0, t - T["push"])
        shown.spin(t, (1, 0, 0, 0), turns=2.3)
        shown.root.rotation_euler = (0, 0, 0.55 * k * k if k < 1.2 else 0.792 + 1.32 * (k - 1.2))
        shown.root.location.z = math.sin(t * 2.2) * 0.05
        g = ease(t, T["push"], T["push"] + 0.4)
        holder.scale = (g, g, g)
        holder.rotation_euler.z = k * 0.9
        near = ease(t, T["push"] - 0.5, T["push"] + 0.3)
        x, y = shown.props[0].location.x * (1 - near), shown.props[0].location.y * (1 - near)
        st.orbit(1.0 - (t - T["but"]) * 0.08, 7.0 + 6.2 * near, 5.0 + 4.2 * near, (x, y, 0.1 * (1 - near)))
    return pose


SHOTS = {
    "hook": (0, T["why"], hook),
    "why": (T["why"], T["each"], why),
    "lift": (T["each"], T["but"], lift),
    "torque": (T["but"], T["end"], torque),
}
