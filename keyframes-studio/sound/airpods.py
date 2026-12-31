"""AirPods reel. The heartbeat follows the heart on screen (two thumps every 44 frames),
and the street noise is cut off on "three times", which is what noise cancelling does."""
import numpy as np

from drone_3d import noise, ramp
from mix import FPS, SR, db

SLUG = "airpods"


def design(m, track):
    t = m.t
    clean = lambda w: w.strip("،.!؟")

    def said(w, n=1):
        return [x["start"] for x in track["words"] if clean(x["word"]) == w][n - 1]

    def heart(a, b, level):
        """Low double thump with enough upper body for a phone speaker."""
        a = round(a * FPS) / FPS
        for k in range(20):
            for d, g in ((4, 1), (15, .65)):
                at = a + (k * 44 + d) / FPS
                if at > b - .05:
                    return
                n = t - at + .012
                on = (n >= 0) & (n < .3)
                x = np.zeros(len(t))
                x[on] = (np.sin(2 * np.pi * (62 * n[on] + 5 * (1 - np.exp(-n[on] * 40)))) + .45 * np.sin(2 * np.pi * 150 * n[on])) * np.exp(-n[on] * 17) * np.minimum(1, n[on] / .006)
                m.bed(x * db(level) * g)

    quiet, cut = said("بس", 2), said("تلات")
    m.hit("knock-low", .27, -13, 1, why="both cases land")
    m.hit("pop-a", said("نفس"), -14, .9, why="the chip")
    m.hit("whoosh-c", said("بس"), -17, .7, why="lights go down")
    heart(said("بتقيس"), said("طيب"), -7)
    m.hit("whoosh-a", said("طيب"), -14, .8, -.3, "cut")
    m.hit("swish", said("AirPods 5"), -15, 1, .5, "cut, the new one rises")
    m.hit("whoosh-round", said("ولا"), -15, 1.1, -.4, "cut, the pair turns")
    m.hit("knock-wood", said("شوف") + 4 / FPS, -17, 1.1, why="first tile")
    m.hit("pop-b", said("ونفس"), -15, .9, why="second tile")
    m.hit("swish", quiet, -17, .8, .3, "cut")
    # Street: rumble, hiss and slow waves. It stops dead on the word.
    street = noise(len(t), 90, 420, 3) * 1.2 + noise(len(t), 500, 3800, 5) * .5
    m.bed(street * (.75 + .25 * np.sin(2 * np.pi * 1.7 * t)) * db(-23) * ramp(t, quiet, quiet + .25) * (1 - ramp(t, cut - .03, cut + .02)))
    m.hit("knock-low", cut, -16, .8, why="silence, 3x")
    m.hit("whoosh-b", said("البطارية"), -15, .8, -.4, "cut")
    m.hit("whoosh-c", said("خمس"), -18, 1.1, .3, "first bar grows")
    m.hit("whoosh-round", said("والبرو") + .35, -16, 1.2, -.3, "second bar grows")
    m.hit("swish", said("البرو", 2), -16, .9, .4, "cut")
    for i in range(5):
        m.hit("pop-a" if i % 2 else "pop-b", said("خمس", 2) + i * 7 / FPS, -17, 1.25 - i * .09, -.5 + i * .25, "one tip size")
    m.hit("whoosh-a", said("و‏AirPods 5"), -16, .75, -.3, "cut")
    m.hit("pop-b", said("وأخف"), -16, 1.1, .3, "weights")
    who, pro = said("طيب", 2), said("البرو", 3)
    m.hit("whoosh-c", who, -26, .7, why="lights go down")
    heart(said("ومين"), pro, -14)  # quieter: it runs under a question
    m.hit("whoosh-b", pro, -14, .9, .4, "cut, the answer")
    m.hit("pop-a", said("نبضك"), -15, .9, why="the pill")
    m.hit("swish", said("وفيها"), -16, .85, -.4, "cut")
    m.hit("knock-wood", said("يعني"), -16, 1, .3, "first choice")
    m.hit("knock-wood", said("بدك", 2), -16, .85, -.3, "second choice")
    m.hit("whoosh-round", said("وإنت", 2), -15, 1, why="cut")
    m.hit("pop-a", said("وإنت", 2) + 20 / FPS, -14, .85, why="the question")
