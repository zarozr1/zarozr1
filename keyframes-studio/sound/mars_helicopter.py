"""Mars helicopter reel. The hum in the middle is the real recording from Mars
(NASA/JPL-Caltech/LANL/CNES/CNRS/ISAE-SUPAERO), four and a half times higher in pitch so a
phone speaker can play it. It also runs quietly under the other Mars shots."""
import numpy as np

from drone_3d import noise, ramp
from mix import ROOT, SR, db, read

SLUG = "mars-helicopter"


def design(m, track):
    t = m.t
    clean = lambda w: w.strip("،.!؟")

    def said(w, n=1):
        return [x["start"] for x in track["words"] if clean(x["word"]) == w][n - 1]

    hear, five = said("وهاد"), said("ناسا")
    hum = read(ROOT / "public" / SLUG / "mars-real.wav")
    hum = hum / np.sqrt(np.mean(hum ** 2))

    def real(a, b, level, fade=.25):
        """The Mars recording between two times, looped with a soft seam."""
        k = SR // 2
        loop = hum[:-k].copy()
        loop[:k] = loop[:k] * np.linspace(0, 1, k) ** .5 + hum[-k:] * np.linspace(1, 0, k) ** .5
        n = np.arange(len(t)) - int(a * SR)
        m.bed(loop[n % len(loop)] * db(level) * ramp(t, a - .02, a + fade) * (1 - ramp(t, b - fade, b)))

    real(0, said("اسمها"), -29)
    # The moment itself: it swells once he stops talking.
    n = np.arange(len(t)) - int(hear * SR)
    inside = (n >= 0) & (n < len(hum))
    take = np.zeros(len(t))
    take[inside] = hum[n[inside]]
    m.bed(take * (db(-27) * ramp(t, hear + .3, hear + .8) + db(-13.5) * ramp(t, hear + 2.4, hear + 3)) * (1 - ramp(t, five - .25, five + .1)))
    real(five + .1, said("طارت"), -31)
    real(said("طارت"), said("بآخر"), -28)
    real(said("فتحت"), t[-1], -31, .6)

    # Thin wind under everything, gone for the breakage.
    out = 1 - ramp(t, said("انكسرت") - .05, said("انكسرت") + .05) * (1 - ramp(t, said("بس", 3) - .1, said("بس", 3) + .5))
    gust = .7 + .3 * np.sin(2 * np.pi * .23 * t + 1)
    m.bed(noise(len(t), 220, 1500, 7) * db(-42) * gust * out * (1 - ramp(t, t[-1] - .5, t[-1])))

    m.hit("whoosh-round", 1.1, -17, .9, why="it lifts off")
    m.hit("pop-a", said("حقيقية"), -15, why="label")
    m.hit("whoosh-b", said("اسمها"), -16, .8, -.4, "cut")
    m.hit("knock-low", said("كيلوين") + .5, -17, why="weight lands")
    m.hit("swish", said("طيب"), -17, .85, .4, "cut")
    m.hit("pop-b", said("الهوا"), -17, why="100 dots of air")
    m.hit("whoosh-round", said("واحد") + .35, -14, 1.2, why="the air goes")
    m.hit("whoosh-a", said("يعني"), -16, .7, -.5, "cut")
    m.hit("knock-wood", said("فشو"), -14, why="cut")
    m.hit("whoosh-c", said("وحدة"), -16, .8, -.6, "first rotor")
    m.hit("whoosh-b", said("عكس"), -15, .9, .6, "second rotor, other way")
    m.hit("swish", said("ألفين"), -15, 1.1, why="cut")
    m.hit("whoosh-c", hear, -17, .65, why="cut")
    m.hit("whoosh-a", five, -16, .75, .4, "cut")
    for i in range(5):
        m.hit("pop-a" if i % 2 else "pop-b", said("لخمس") + i * .15, -19, 1 + i * .06, -.4 + i * .2, "one planned flight")
    m.hit("swish", said("طارت"), -16, .8, why="cut")
    m.hit("knock-low", said("وسبعين") + .13, -9, .85, why="72")
    m.hit("whoosh-round", said("وضلّت"), -17, 1.1, .3, "cut")
    m.hit("whoosh-b", said("بآخر"), -16, .7, -.3, "cut")
    m.hit("knock-wood", said("انكسرت"), -8, .8, why="it breaks")
    m.hit("swish", said("فتحت"), -16, .9, why="cut")
    m.hit("whoosh-round", said("وإنت"), -15, 1, why="cut, the camera pulls back")
    m.hit("pop-a", said("ابدأها"), -14, .9, why="the question")
