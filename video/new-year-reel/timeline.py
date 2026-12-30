"""Edit decision list for the New Year reel. Times are source seconds."""
FPS = 24000 / 1001
# (in, out, zoom_start, zoom_end, muted)
CUTS = [
    (9.55, 11.25, 1.10, 1.16, 0),    # teaser: the question
    (14.15, 14.62, 1.36, 1.40, 1),   # teaser: her reaction
    (1.32, 2.92, 1.04, 1.07, 0),
    (3.12, 4.88, 1.20, 1.23, 0),
    (5.38, 8.80, 1.06, 1.12, 0),
    (9.55, 11.25, 1.20, 1.25, 0),
    (11.32, 12.55, 1.06, 1.10, 0),
    (12.60, 14.25, 1.30, 1.38, 0),
    (14.62, 15.62, 1.05, 1.07, 0),
    (15.62, 17.02, 1.18, 1.21, 0),
    (17.32, 18.38, 1.10, 1.13, 0),
    (19.02, 21.72, 1.18, 1.24, 0),
    (21.80, 23.80, 1.06, 1.12, 0),
    (24.18, 25.85, 1.16, 1.18, 0),
    (26.25, 27.22, 1.28, 1.31, 0),
    (27.74, 28.75, 1.08, 1.11, 0),
    (29.05, 30.34, 1.22, 1.26, 0),
    (30.34, 31.42, 1.02, 1.02, 0),
    (31.42, 34.42, 1.00, 1.06, 0),
]
CARD = 5.2          # end card length (last shout plays under it)
SHOUT = (34.36, 35.75)

def layout():
    out, t = [], 0
    for a, b, z0, z1, m in CUTS:
        n = round((b - a) * FPS)
        out.append(dict(f=round(a * FPS), n=n, t0=t / FPS, a=round(a * FPS) / FPS, z0=z0, z1=z1, mute=m, start=t))
        t += n
    return out, t

def at(src, skip=2):
    """output time for a source time, ignoring the teaser cuts"""
    for s in layout()[0][skip:]:
        if s["a"] - 0.06 <= src <= s["a"] + s["n"] / FPS + 0.06:
            return s["t0"] + src - s["a"]
    raise ValueError(src)
