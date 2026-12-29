"""Sounds for the 3D drone opening. Motion times come from blender/drone_propellers.py."""
import numpy as np

from mix import SR, db

SLUG = "drone-3d"
# Blender's own clock: where each shot starts, and the moments things move in it.
SHOT = dict(hook=0, why=7.44, lift=9.36, torque=13.28)
THROW, AIR, RISE, PUSH = 5.36, 10.08, 11.52, 14.68


def ramp(t, a, b):
    x = np.clip((t - a) / (b - a), 0, 1)
    return x * x * (3 - 2 * x)


def noise(n, lo, hi, seed):
    f = np.fft.rfftfreq(n, 1 / SR)
    spec = np.fft.rfft(np.random.default_rng(seed).normal(size=n))
    spec *= (1 / (1 + (lo / np.maximum(f, 1)) ** 4)) * (1 / (1 + (f / hi) ** 4))
    x = np.fft.irfft(spec, n)
    return x / np.sqrt(np.mean(x ** 2))


def motor(t, speed, detune, seed):
    """One motor and propeller: blade beat, its overtones, and air chopped by the blades."""
    n = len(t)
    wander = 1 + 0.006 * np.convolve(np.random.default_rng(seed).normal(size=n // 4800 + 2), [.25, .5, .25], "same")[
        np.minimum(np.arange(n) // 4800, n // 4800 + 1)]
    k = SR // 10
    wander = np.convolve(np.pad(wander, k, mode="edge"), np.ones(k) / k, "same")[k:-k]
    phase = 2 * np.pi * np.cumsum(165 * detune * speed * wander) / SR
    tone = sum(a * np.sin(h * phase + h * seed) for h, a in [(1, 1), (2, .75), (3, .5), (4, .38), (5, .2), (6, .16), (8, .1), (14, .05)])
    chop = noise(n, 500, 5200, seed + 50) * (0.55 + 0.45 * np.sin(phase))
    return 0.75 * tone / 1.05 + 0.5 * chop


def design(m, track):
    t = m.t
    said = lambda w: next(x["start"] for x in track["words"] if x["word"].strip("،.!؟") == w)
    cut = dict(hook=0.0, why=said("طيب"), lift=said("كل"), torque=said("بس"))
    on = lambda shot, moment: cut[shot] + moment - SHOT[shot]  # Blender time -> video time
    throw, air, rise, push = on("hook", THROW), on("lift", AIR), on("lift", RISE), on("torque", PUSH)

    # Four motors. They strain before the drone is thrown, drop away on the
    # question, climb when it rises, and only one is left in the last shot.
    speed = (0.7 + 0.3 * ramp(t, 0, .5) + 0.16 * ramp(t, on("hook", 3), throw) + 0.16 * ramp(t, throw, throw + 1)
             - 0.42 * ramp(t, cut["why"] - .04, cut["why"] + .12) + 0.12 * ramp(t, cut["lift"] - .05, cut["lift"] + .1)
             + 0.34 * ramp(t, rise, rise + 1.3) - 0.42 * ramp(t, cut["torque"] - .03, cut["torque"] + .08))
    loud = (ramp(t, 0, .25) * (1 + 1.2 * ramp(t, throw - .3, throw + .8)) * (1 - ramp(t, cut["why"] - .04, cut["why"] + .1))
            + .22 * ramp(t, cut["why"], cut["why"] + .1) * (1 - ramp(t, cut["lift"] - .05, cut["lift"]))
            + ramp(t, cut["lift"] - .05, cut["lift"] + .1) * (1 + .8 * ramp(t, rise, rise + 1)) * (1 - ramp(t, cut["torque"] - .03, cut["torque"] + .03)))
    one = ramp(t, cut["torque"] - .03, cut["torque"] + .05) * (1 - .45 * ramp(t, push - .5, push + .3)) * 1.5
    end = 1 - ramp(t, t[-1] - .45, t[-1])
    for i, (detune, pan) in enumerate([(1, -.5), (1.013, .5), (.991, -.2), (1.022, .3)]):
        x = motor(t, speed, detune, i + 1) * db(-32) * end * (loud + (one if i == 0 else 0))
        m.bed(x[:, None] * [1 - pan * .5, 1 + pan * .5])

    # The body whips round: one low knock, then a real whoosh each half turn.
    m.hit("knock-low", throw, -10, why="body is thrown")
    for i, k in enumerate([.865, 1.248, 1.622, 1.996]):
        if throw + k < cut["why"] - .02:
            m.hit(["whoosh-a", "whoosh-b", "whoosh-c"][i % 3], throw + k, -14 + i * .7, .72 + .08 * i, [-.6, .6][i % 2], "half turn of the body")

    m.hit("knock-wood", cut["why"], -12, why="cut to the close-up, motors drop")
    m.hit("swish", cut["lift"], -17, .8, why="cut")
    # Air pushed down for as long as it is on screen.
    gust = ramp(t, air - .1, air + .35) * (1 - ramp(t, cut["torque"] - .05, cut["torque"]))
    m.bed(noise(len(t), 250, 2600, 90) * db(-33) * gust * (1 + .25 * np.sin(2 * np.pi * 1.25 * t)))
    m.hit("whoosh-round", air + .3, -18, 1.25, why="air starts to fall")
    m.hit("whoosh-round", rise + .65, -15, 1.1, why="drone climbs")
    m.hit("pop-a", said("لفوق"), -13, why="label")

    m.hit("whoosh-c", cut["torque"], -15, .75, why="cut")
    m.hit("whoosh-round", push + .55, -14, 1.15, why="body turns the other way")
    m.hit("pop-b", said("بالعكس"), -13, .9, why="label")
