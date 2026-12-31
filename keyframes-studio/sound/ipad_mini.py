"""iPad mini reel: a thin electric hum for the line, a riser into the reveal, rain for the water,
and one sound for each thing that lands on a spoken word."""
import numpy as np

from drone_3d import noise, ramp
from mix import FPS, SR, db

SLUG = "ipad-mini"


def design(m, track):
    t = m.t
    clean = lambda w: "".join(c for c in w if c not in "،.!؟:" and not "\u064b" <= c <= "\u0652")

    def said(w, n=1):
        return [x["start"] for x in track["words"] if clean(x["word"]) == w][n - 1]

    def boom(at, level, low=48):
        """Soft deep hit with a little body, so a phone speaker still shows it."""
        n = np.clip(t - at, 0, None)
        on = (t >= at) & (n < 1.2)
        x = np.sin(2 * np.pi * (low * n + 4 * (1 - np.exp(-n * 30)))) * np.exp(-n * 5) + .35 * np.sin(2 * np.pi * 3 * low * n) * np.exp(-n * 11)
        m.bed(x * on * np.minimum(1, n / .004) * db(level))

    def rise(a, b, level):
        """Air that opens up and stops dead on the frame it leads to."""
        p = np.clip((t - a) / (b - a), 0, 1)
        x = (noise(len(t), 300, 1500, 21) * (1 - p) + noise(len(t), 1500, 7000, 22) * p) * p ** 2.2 * (t < b)
        m.bed(x * db(level))

    flip = said("آيباد") + 6 / FPS
    hum = (np.sin(2 * np.pi * 110 * t) + .5 * np.sin(2 * np.pi * 220.7 * t) + .3 * np.sin(2 * np.pi * 331 * t)) * (.7 + .3 * np.sin(2 * np.pi * 1.1 * t))
    m.bed(hum * db(-27) * ramp(t, 0, .15) * (1 - ramp(t, flip - .05, flip)))
    rise(flip - .75, flip, -25)
    boom(flip, -9)
    m.hit("whoosh-round", flip, -15, .9, why="the line turns into an iPad")
    m.hit("swish", said("وأنحف"), -17, 1.1, .4, "cut")
    m.hit("knock-low", said("وأنحف") + 32 / FPS, -17, 1.3, why="the two lines close on the edge")
    m.hit("whoosh-a", said("iPad mini"), -16, .8, -.4, "cut, the hand comes in")
    m.hit("whoosh-c", said("أخف"), -18, 1.2, .2, "it floats up")
    m.hit("swish", said("شاشته"), -17, .9, -.4, "cut")
    m.hit("whoosh-b", said("تمانية") + .2, -20, 1.4, .3, "the diagonal draws")
    oled = said("OLED")
    rise(oled - .6, oled, -28)
    boom(oled, -11, 55)
    m.hit("pop-a", oled, -16, .8, why="colors switch on")
    m.hit("whoosh-round", said("أسرع"), -17, 1.25, .4, "cut, streaks")
    m.hit("knock-wood", said("ستين"), -16, .9, why="+60%")
    m.hit("whoosh-b", said("ستين") + .3, -19, 1.1, -.3, "the bars race")
    m.hit("swish", said("نص"), -17, 1, -.3, "cut")
    m.hit("pop-b", said("البطارية"), -17, .9, why="counter starts")
    m.hit("whoosh-c", said("عشر"), -17, .8, .3, "it fills to the top")
    wet, who = said("وكمان"), said("طيب")
    rain = noise(len(t), 1800, 9000, 7) * (.7 + .3 * noise(len(t), 1, 9, 8).clip(-1, 1))
    m.bed(rain * db(-31) * ramp(t, wet, wet + .2) * (1 - ramp(t, who - .15, who)))
    m.hit("whoosh-a", wet, -17, 1, .4, "cut")
    m.hit("knock-low", said("بيتحمل"), -14, 1.1, why="splash")
    m.hit("whoosh-round", who, -17, .8, why="two iPads slide in")
    m.hit("pop-a", said("مين"), -16, .75, why="question mark")
    m.hit("swish", said("إلك"), -18, 1.1, .4, "cut")
    for i, w in enumerate(["قراءة", "ألعاب", "ومكالمات"]):
        m.hit(["knock-wood", "pop-b", "pop-a"][i], said(w), -17, 1 + i * .08, (i - 1) * .4, "a card opens")
    m.hit("whoosh-b", said("وإلك"), -18, 1, -.4, "cut")
    m.hit("knock-wood", said("ملاحظات"), -17, 1.1, .3, "a card opens")
    pen = said("توقيع")
    scratch = noise(len(t), 1500, 6000, 31) * (.5 + .5 * np.sin(2 * np.pi * 7 * t)) * ramp(t, pen, pen + .05) * (1 - ramp(t, pen + .55, pen + .75))
    m.bed(scratch * db(-30))
    m.hit("pop-b", said("وأكتر"), -17, 1.1, -.3, "windows open")
    m.hit("swish", said("بس"), -17, .85, .3, "cut")
    m.hit("knock-low", said("لحاله"), -13, .9, why="the stamp")
    m.hit("whoosh-a", said("والسعر"), -17, .9, -.4, "cut")
    m.hit("knock-wood", said("ستمية") + 34 / FPS, -17, .8, why="the price stops")
    m.hit("whoosh-round", said("وإنت"), -17, 1.1, .3, "cut")
    m.hit("pop-a", said("للشغل"), -16, .85, -.3, "work lights up")
    m.hit("pop-b", said("للتسلية"), -16, 1, .3, "fun lights up")
    press = said("فولو") + 16 / FPS
    m.hit("swish", said("واعمل"), -17, .95, -.4, "cut")
    boom(press, -12, 60)
    m.hit("pop-a", press, -13, 1.15, why="the follow button")
    m.hit("whoosh-c", press + .2, -19, 1.3, .3, "confetti")
