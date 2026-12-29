"""Power-bank reel: real hits on the frame, plus made-in-code fire, spray and cabin air."""
import numpy as np

from drone_3d import noise, ramp
from mix import db

SLUG = "power-bank"


def design(m, track):
    t = m.t

    def said(w, n=1):
        return [x["start"] for x in track["words"] if x["word"].strip("،.!؟:") == w][n - 1]

    def between(a, b, fade=.15):
        return ramp(t, a, a + fade) * (1 - ramp(t, b - fade, b))

    no, lid, cells, bad = said("ممنوع"), said("نفتحه"), said("جوّاته"), said("إذا")
    press, short, hot, chain = said("انضغطت"), said("تماس"), said("بتسخن"), said("وأول")
    light, rest, up, spray, water = said("بتولّع"), said("ورا"), said("فوق"), said("بيطفّيها"), said("وبيبرّدها")
    down, gas, choke, still, rule = said("بس", 2), said("وحتى"), said("بيخنق"), said("بس", 3), said("لهيك")
    two, wh, mah, fine, cover = said("اتنين"), said("مية"), said("يعني"), said("مسموح", 2), said("بس", 5)
    ports, plug, end, alone, you = said("الفتحات"), said("ولا"), said("يعني", 2), said("خايفين", 2), said("وإنت")

    # Fire: low rumble with crackle, only while something burns.
    crackle = noise(len(t), 900, 6000, 3) * (noise(len(t), 8, 45, 4) > 1.0)
    fire = between(light, up, .3) + .35 * between(said("الدخان"), spray + .5) + .8 * between(down, choke + .4) + between(still + .6, rule)
    m.bed((noise(len(t), 60, 320, 5) + .9 * crackle) * db(-29) * fire)
    m.bed(noise(len(t), 1500, 7000, 6) * db(-31) * (between(hot, light, .3) + between(spray, water, .08) + .8 * between(gas + .5, still + .6, .3)))  # hiss
    m.bed(noise(len(t), 500, 2600, 8) * db(-32) * between(water, down, .1))  # water
    m.bed(noise(len(t), 70, 420, 7) * db(-33) * between(up, rule, .4))  # cabin air

    m.hit("pop-a", said("مسموح"), -14, 1.1, why="allowed")
    m.hit("whoosh-round", no - .5, -17, 1, why="into the case")
    m.hit("knock-wood", no, -10, .8, why="forbidden")
    m.hit("whoosh-b", no + .2, -15, .95, .3, "thrown out")
    m.hit("knock-low", no + .42, -13, 1, why="lands on the desk")
    m.hit("pop-b", lid, -13, .8, why="the lid lets go")
    m.hit("whoosh-c", lid + .35, -14, .9, .3, "the lid flies off")
    for i in range(4):
        m.hit("pop-a", cells + .12 + i * .13, -18, .9 + i * .08, -.3 + i * .2, "a cell wakes up")
    m.hit("swish", bad, -17, .9, why="cut")
    m.hit("knock-low", press, -10, .8, -.3, "squeezed")
    for i in range(3):
        m.hit("pop-b", short + i * .13, -14 - i * 2, 1.4 + i * .15, -.3, "short circuit")
    m.hit("swish", chain, -17, 1, why="cut")
    m.hit("whoosh-a", light + .1, -13, .75, why="second cell")
    m.hit("whoosh-c", rest + .1, -14, .8, .2, "third cell")
    m.hit("whoosh-b", rest + .42, -13, .7, .4, "fourth cell")
    m.hit("whoosh-round", up + .3, -15, .85, why="camera flies into the plane")
    m.hit("whoosh-a", down + .2, -14, .8, why="camera drops into the hold")
    m.hit("swish", gas + .5, -16, .8, why="gas")
    m.hit("whoosh-round", still + .7, -14, .7, why="the fire is back")
    m.hit("swish", rule, -17, 1, why="cut")
    m.hit("knock-low", two - .05, -11, .9, -.3, "first bank")
    m.hit("knock-wood", two + .17, -11, .9, .3, "second bank")
    m.hit("pop-a", wh, -12, .9, .3, "100 Wh")
    m.hit("swish", mah, -18, 1.1, why="cut")
    m.hit("pop-b", fine, -12, 1.2, why="allowed")
    m.hit("whoosh-c", fine + .2, -17, 1.1, why="spin")
    m.hit("swish", cover, -18, .9, why="cut")
    m.hit("knock-wood", ports, -13, 1.3, why="tape on the ports")
    m.hit("knock-low", plug + .4, -12, 1.3, why="the plug bounces off")
    m.hit("swish", end, -17, .9, why="cut")
    m.hit("whoosh-round", alone + .6, -15, 1.05, why="jumps out")
    m.hit("knock-low", alone + .95, -14, 1, why="lands")
    m.hit("knock-wood", alone + 1.3, -11, .75, why="the case shuts")
    m.hit("pop-a", you, -13, 1, why="comments sticker")
