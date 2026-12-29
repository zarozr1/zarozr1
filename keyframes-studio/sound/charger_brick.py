"""Charger-brick reel: real hits and whooshes on the frame, plus made-in-code
electricity (hum with crackle), warm air and laptop fans."""
import numpy as np

from drone_3d import noise, ramp
from mix import db

SLUG = "charger-brick"


def design(m, track):
    t = m.t
    clean = lambda w: w.strip("،.!؟:")

    def said(w, n=1):
        return [x["start"] for x in track["words"] if clean(x["word"]) == w][n - 1]

    def between(a, b, fade=.15):
        return ramp(t, a, a + fade) * (1 - ramp(t, b - fade, b))

    board, less, soft, but = said("كهربا"), said("تنزّلها"), said("وتنعّمها"), said("بس")
    heat, full, feed, run = said("وحرارة"), said("طيب"), said("لأنه"), said("يشغّل")
    card, draw, pull, lag, end = said("كرت"), said("بيسحب"), said("شيله"), said("واللعبة"), said("يعني", 2)

    # Wall power: rough hum that gets lower and cleaner as the parts do their job.
    hum = sum(np.sin(2 * np.pi * 100 * k * t) / k for k in (1, 2, 3, 5, 7))
    m.bed(hum * db(-31) * between(board, but) * (1 - .5 * ramp(t, less, less + .3) - .35 * ramp(t, soft, soft + .4)))
    crackle = noise(len(t), 1800, 7000, 3) * (noise(len(t), 5, 40, 4) > 1.1)
    m.bed(crackle * db(-27) * (between(board, soft) + .7 * between(feed, card) + between(draw, pull)))
    m.bed(noise(len(t), 500, 3500, 5) * db(-34) * between(heat, full, .5))
    # Fans spin up with the graphics card and die when the plug comes out.
    fan = ramp(t, run, run + .8) * .5 + ramp(t, card, card + .5) * .5
    fan = fan * (1 - ramp(t, pull + .3, pull + 1.4))
    m.bed((noise(len(t), 250, 2200, 6) + .5 * np.sin(2 * np.pi * np.cumsum(240 + 380 * fan) / 48000)) * db(-33) * fan)

    m.hit("whoosh-round", .35, -20, .9, why="camera pulls back")
    m.hit("whoosh-a", said("ولابتوب") - .1, -14, .85, .5, "whip to the gaming laptop")
    m.hit("knock-low", said("طوبة") + .1, -10, .75, why="the brick lands")
    m.hit("knock-wood", said("طوبة") + .1, -16, .7, why="the brick lands")
    m.hit("pop-b", said("نفتحها"), -13, .8, why="the lid lets go")
    m.hit("whoosh-c", said("نفتحها") + .35, -14, .9, .3, "the lid flies off")
    m.hit("swish", board, -17, .9, why="cut")
    for i in range(6):
        m.hit("pop-a", said("فكل") + .2 + i * .15, -21, .9 + i * .07, -.3 + i * .12, "a part wakes up")
    m.hit("knock-wood", less + .1, -14, 1.2, why="transformer")
    m.hit("pop-b", soft + .1, -14, 1.2, why="capacitors")
    m.hit("swish", but, -16, 1.1, why="cut")
    m.hit("pop-a", said("مية"), -13, 1.1, -.3, "140 W")
    m.hit("whoosh-b", said("وهاد") - .1, -17, .9, .3, "camera makes room")
    m.hit("knock-low", said("وهاد") + .1, -8, .8, .3, "the brick lands")
    m.hit("pop-a", said("تلتمية"), -12, .8, .3, "380 W")
    m.hit("swish", said("يعني"), -17, .85, why="cut")
    m.hit("knock-wood", said("أكبر"), -13, .9, why="the parts grow")
    m.hit("whoosh-round", heat + .3, -16, .8, why="heat")
    m.hit("swish", full, -17, 1, why="cut")
    for i in range(4):
        m.hit("pop-b", full + .2 + i * .16, -18, .9 + i * .12, why="battery bar")
    m.hit("whoosh-round", said("ليش", 2) + .2, -17, 1, why="pull back to the brick")
    m.hit("whoosh-c", run + .1, -15, 1, why="the laptop lights up")
    m.hit("whoosh-a", card, -16, .8, -.4, "cut, inside the laptop")
    m.hit("pop-a", said("مية", 3), -12, .9, -.2, "175 W")
    m.hit("knock-wood", said("أكتر", 2) + .45, -14, 1.2, .4, "the small charger lands")
    m.hit("pop-b", pull + .2, -9, .7, -.4, "plug out")
    m.hit("whoosh-b", pull + .4, -15, .8, -.4, "the cable falls away")
    m.hit("knock-low", lag + .4, -17, 1.4, why="a frame is lost")
    m.hit("knock-low", lag + .82, -16, 1.4, why="a frame is lost")
    m.hit("swish", end, -17, .9, why="cut")
    m.hit("knock-wood", said("هاي") + .28, -11, .75, why="the lid shuts")
    m.hit("whoosh-round", said("وإنت", 2), -16, 1, why="camera makes room")
    m.hit("pop-a", said("شاحن", 3), -13, 1, why="comments sticker")
