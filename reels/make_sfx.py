#!/usr/bin/env python3
"""make_sfx.py: writes the ten effects of SOUNDS.md to sfx/*.wav. Everything is synthesised here, nothing is sampled."""
import wave
from pathlib import Path
import numpy as np
SR = 48000; R = np.random.default_rng(7); OUT = Path(__file__).resolve().parent / "sfx"; OUT.mkdir(exist_ok=True)
T = lambda d: np.arange(int(d * SR)) / SR
def band(x, lo, hi):
    f = np.fft.rfftfreq(len(x), 1 / SR); g = 1 / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4)
    return np.fft.irfft(np.fft.rfft(x) * g, len(x))
def noise(d, lo, hi):
    x = band(R.standard_normal(int(d * SR)), lo, hi); return x / np.abs(x).max()
def bell(d, peak, w1, w2):  # rises to the peak time, then falls
    t = T(d); return np.where(t < peak, np.exp(-((t - peak) / w1) ** 2), np.exp(-(t - peak) / w2))
def put(d, *parts):
    y = np.zeros(int(d * SR))
    for at, x in parts:
        i = int(at * SR); n = min(len(x), len(y) - i); y[i:i + n] += x[:n]
    return y
def sweep(d, a, b, k=1.0):
    t = T(d); return np.sin(2 * np.pi * np.cumsum(a * (b / a) ** ((t / d) ** k)) / SR)
def boom(d, a=95, b=38, fall=.35): return sweep(d, a, b, .4) * np.exp(-T(d) / fall)
def click(d=.03, lo=900, hi=9000, fall=.006): return noise(d, lo, hi) * np.exp(-T(d) / fall)
def save(name, x, peak=.8):
    x = np.tanh(1.3 * x / np.abs(x).max()); n = int(.004 * SR); x[:n] *= np.linspace(0, 1, n); x[-n * 4:] *= np.linspace(1, 0, n * 4)
    x = x / np.abs(x).max() * peak
    with wave.open(str(OUT / f"{name}.wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype("<i2").tobytes())
# transitions
save("swish", noise(.42, 700, 7000) * bell(.42, .22, .09, .06))
save("click", put(.12, (0, click()), (.045, .5 * click(fall=.004))))
save("flash", put(1.0, (0, click(.05, 500, 9000, .012)), (.01, .9 * boom(.6, 140, 55, .12)), (.03, .22 * noise(.9, 200, 6000) * np.exp(-T(.9) / .3)), (.06, .08 * sweep(.7, 3500, 9000) * np.exp(-T(.7) / .35))))
save("shutter", put(.22, (0, click(.04, 600, 8000, .009)), (.075, .8 * click(.05, 400, 7000, .012)), (.082, .25 * boom(.1, 220, 120, .03))))
save("select", sum(a * np.sin(2 * np.pi * f * T(.8)) * np.exp(-T(.8) / q) for a, f, q in ((1, 1318.5, .2), (.45, 2637, .13), (.2, 5274, .07))))
# suspense
t = T(1.3); save("bigwhoosh", (noise(1.3, 60, 420) + .35 * noise(1.3, 400, 4000)) * bell(1.3, .45, .17, .2))
k = T(1.5); save("keen", sum(a * np.sin(2 * np.pi * f * k + .5 * np.sin(2 * np.pi * 5 * k)) for a, f in ((1, 988), (.8, 1047), (.6, 1661), (.35, 2489), (.2, 3951))) * (k / 1.5) ** 1.3)
m = T(1.6); save("riser", (sum(a * sweep(1.6, f, f * 1.9) for a, f in ((.35, 523), (.3, 741), (.25, 1318), (.18, 2093))) + .8 * noise(1.6, 150, 5000)) * (m / 1.6) ** 2)
save("whooshhit", put(2.0, (0, .8 * noise(.55, 200, 5000) * (T(.55) / .55) ** 2.2), (.55, 1.3 * boom(1.4, 100, 36, .4)), (.55, .8 * click(.12, 100, 4000, .03)), (.55, .3 * noise(1.4, 40, 900) * np.exp(-T(1.4) / .35))))
save("impact", put(2.6, (0, 1.4 * boom(2.5, 85, 32, .55)), (0, .9 * click(.15, 80, 5000, .03)), (0, .35 * noise(2.5, 40, 500) * np.exp(-T(2.5) / .7)), (0, .12 * np.sin(2 * np.pi * 208 * T(2.5)) * np.exp(-T(2.5) / .8))))
