"""Voice edit + original synthesised score and effects. usage: audio.py source.mp4 whoosh.mp3 out.wav"""
import sys, subprocess, numpy as np
from timeline import *
SR = 48000; rng = np.random.default_rng(7)
def load(p, af="anull"):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vn", "-af", af, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).astype(float)
segs, total = layout(); L = int((total / FPS + CARD) * SR)
voice = np.zeros(L); music = np.zeros((L + SR * 4, 2)); fx = np.zeros((L + SR * 4, 2))
v = load(sys.argv[1], "highpass=f=85,afftdn=nr=12:nf=-42,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3400:t=q:w=1:g=2.5,acompressor=threshold=-24dB:ratio=3.5:attack=6:release=120:makeup=2.4,alimiter=limit=0.8")
def clip(a, b, t):
    x = v[int(a * SR):int(b * SR)].copy(); n = int(.012 * SR); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n)
    i = int(t * SR); x = x[:L - i]; voice[i:i + len(x)] += x
for s in segs:
    if not s["mute"]:
        end = s["a"] + s["n"] / FPS
        clip(s["a"], SHOUT[1] if s is segs[-1] else end, s["t0"])
def put(buf, x, t, g=1, pan=0):
    i = int(t * SR)
    if i < 0 or i >= len(buf): return
    x = x[:len(buf) - i]; buf[i:i + len(x), 0] += x * g * (1 - max(0, pan)); buf[i:i + len(x), 1] += x * g * (1 + min(0, pan))
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def lp(x, f):
    X = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(X / (1 + (q / f) ** 4), len(x))
def hp(x, f): return x - lp(x, f)
_c = {}
def pluck(m, d=.55, bright=.5):
    k = (m, d, bright)
    if k not in _c:
        p = int(SR / hz(m)); b = lp(rng.uniform(-1, 1, p), 2500 + 5000 * bright); n = int(d * SR); reps = n // p + 1; o = []
        for _ in range(reps): o.append(b); b = .497 * (b + np.roll(b, 1))
        x = np.concatenate(o)[:n]; x *= np.exp(-np.arange(n) / SR * 5); _c[k] = x / np.abs(x).max()
    return _c[k]
def tone(m, d, h=(1, .5, .25, .12), a=.01, r=5):
    t = np.arange(int(d * SR)) / SR
    return sum(g * np.sin(2 * np.pi * hz(m) * (i + 1) * t) for i, g in enumerate(h)) * np.minimum(1, t / a) * np.exp(-t * r)
def env(d, r): t = np.arange(int(d * SR)) / SR; return t, np.exp(-t * r)
t, e = env(.35, 13); kick = np.sin(2 * np.pi * (48 * t + 9 * (1 - np.exp(-t * 28)))) * e
t, e = env(.22, 26); clap = hp(rng.normal(0, .5, len(t)), 1200) * (e + .6 * np.exp(-np.abs(t - .018) * 300))
t, e = env(.09, 60); snap = hp(rng.normal(0, .4, len(t)), 2200) * e; t, e = env(.05, 90); hat = hp(rng.normal(0, .3, len(t)), 7000) * e
B = 60 / 112
drop = at(31.42); cardt = total / FPS; start = segs[2]["t0"]
# --- act 1: sneaky pizzicato (A minor), counted back from the drop
prog = [57, 57, 62, 64]; riff = [(0, 0), (.5, 7), (1, 12), (1.5, 10), (2.5, 7), (3, 3), (3.5, 5)]
bars = int(np.ceil((drop - start) / (4 * B)))
stop0, stop1 = at(13.02), at(15.62)                 # music drops out for the punchline
for b in range(bars):
    T = drop - (bars - b) * 4 * B; r = prog[b % 4]
    for q, n in riff: 
        tt = T + q * B + (.03 if q % 1 else 0)
        if tt >= start - .02 and not stop0 <= tt < stop1: put(music, pluck(r + n + (0 if r < 60 else 0)), tt, .30, .25)
    for q in (0, 1, 2, 3):
        tt = T + q * B
        if tt >= start - .02 and not stop0 <= tt < stop1:
            if q in (0, 2): put(music, tone(r - 24 + (7 if q == 2 else 0), .45, (1, .55, .2), r=6), tt, .34)
            else: put(music, snap, tt, .5, -.2)
            put(music, hat, tt + B / 2, .35, .4)
# --- act 2: celebration (C major)
ch = [(48, (60, 64, 67, 72)), (43, (59, 62, 67, 74)), (45, (60, 64, 69, 76)), (41, (60, 65, 69, 77))]
nb = int((L / SR - drop) / (4 * B)) + 1
for b in range(nb):
    bass, c = ch[b % 4]; T = drop + b * 4 * B
    for q in range(4):
        put(music, kick, T + q * B, .75)
        if q % 2: put(music, clap, T + q * B, .5)
        put(music, hat, T + (q + .5) * B, .8, .3); put(music, hat, T + (q + .25) * B, .3, -.3)
        put(music, tone(bass - 12, .22, (1, .6, .3), r=7), T + q * B, .30); put(music, tone(bass, .2, (1, .6, .3), r=8), T + (q + .5) * B, .26)
    for q in (0, 1.5, 3):
        for i, n in enumerate(c): put(music, tone(n, .7, (1, .6, .4, .25, .15), r=5), T + q * B, .075, (-.4, .3, -.2, .4)[i])
    for i in range(8): put(music, pluck(c[(i * 3) % 4] + 12, .5, .9), T + i * B / 2, .14, .5 if i % 2 else -.5)
# room
for buf, g in ((music, .22),):
    n = int(.9 * SR); 
    for c in (0, 1):
        ir = lp(rng.normal(0, 1, n), 5000) * np.exp(-np.arange(n) / SR * 6); ir /= np.sqrt((ir ** 2).sum()); m = len(buf) + n
        buf[:, c] += g * np.fft.irfft(np.fft.rfft(buf[:, c], m) * np.fft.rfft(ir, m), m)[:len(buf)]
# --- effects
wh = load(sys.argv[2]); wh /= np.abs(wh).max()
t, e = env(1.1, 4); boom = np.sin(2 * np.pi * (38 * t + 5 * (1 - np.exp(-t * 14)))) * e
t, e = env(.09, 45); pop = np.sin(2 * np.pi * (520 * t + 2600 * t * t)) * e
def tick(f=1800): t, e = env(.04, 130); return np.sin(2 * np.pi * f * t) * e
for s in segs[1:2]: 
    put(fx, boom, s["t0"], .5)
    for i in range(2): put(fx, tick(), s["t0"] + .08 + i * .2, .22)
put(fx, wh, start - .30, .32); put(fx, wh, cardt - .25, .35)
g0, g1 = at(12.95), at(13.72)                       # gauge falling
t = np.arange(int((g1 - g0) * SR)) / SR; f = 760 * np.exp(-t * 1.9)
put(fx, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.minimum(1, t * 30) * np.minimum(1, (t[-1] - t) * 40), g0, .085); put(fx, boom, g1, .6)
for s in (16.50, 17.88, 20.58): put(fx, pop, at(s), .28)
t = np.arange(int(1.0 * SR)) / SR; rise = hp(rng.normal(0, .3, len(t)), 900) * t ** 2.2
put(fx, rise, drop - 1.0, .34); put(fx, boom, drop, .6)
t, e = env(2.2, 2.0); crash = hp(rng.normal(0, .35, len(t)), 4500) * e; put(fx, crash, drop, .35); put(fx, crash, cardt, .3)
for i, n in enumerate((84, 88, 91, 96)): put(fx, tone(n, 1.4, (1, .3, .1), r=3), cardt + .55 + i * .07, .06, (-.4, .4, -.2, .2)[i])
# duck under speech
e = np.abs(voice); k = int(.05 * SR); e = np.convolve(e, np.ones(k) / k, "same"); g = 1 - .55 * np.clip(e / .05, 0, 1); k = int(.16 * SR); g = np.convolve(np.pad(g, k, mode="edge"), np.ones(k) / k, "same")[k:-k]
mus = music[:L]; tt = np.arange(L) / SR; lvl = np.where(tt < drop, .62, .60)
mix = voice[:, None] * 1.0 + mus * (g * lvl)[:, None] + fx[:L] * .8
mix *= np.minimum(1, np.maximum(0, (L / SR - tt)) / 1.1)[:, None]
mix /= max(1, np.abs(mix).max() / .95)
p = subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", str(SR), sys.argv[3]], input=mix.astype(np.float32).tobytes(), check=True)
