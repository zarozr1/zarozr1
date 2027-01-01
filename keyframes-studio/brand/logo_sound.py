"""Sound for the logo animation: a shimmer that follows the light, a soft hit when the ring closes, a two-note chime."""
import pathlib, wave
import numpy as np
SR = 48000; t = np.arange(4 * SR) / SR; rng = np.random.default_rng(3)
close, name, tech, glint = 46 / 60, 50 / 60, 68 / 60, 112 / 60
def note(at, f, d, g): n = np.clip(t - at, 0, None); return g * (t >= at) * np.minimum(1, n / .006) * np.exp(-n / d) * (np.sin(2 * np.pi * f * n) + .3 * np.sin(4 * np.pi * f * n) + .12 * np.sin(6 * np.pi * f * n))
def air(lo, hi): s = np.fft.rfft(rng.normal(size=len(t))); q = np.fft.rfftfreq(len(t), 1 / SR); s[(q < lo) | (q > hi)] = 0; x = np.fft.irfft(s, len(t)); return x / np.abs(x).max()
p = np.clip(t / close, 0, 1)
x = air(1200, 7000) * .5 * p ** 2 * (t < close) * np.minimum(1, (close - t).clip(0) / .01)
n = np.clip(t - close, 0, None)
x += (t >= close) * np.minimum(1, n / .004) * (.6 * np.sin(2 * np.pi * (52 * n + 3 * (1 - np.exp(-25 * n)))) * np.exp(-n * 5) + .2 * np.sin(2 * np.pi * 160 * n) * np.exp(-n * 10))
x += note(name, 587.33, .55, .16) + note(tech, 880, .8, .2) + note(tech, 440, .9, .1)
x += air(4000, 11000) * .09 * np.exp(-((t - glint - .4) / .22) ** 2)
x *= np.minimum(1, (4 - t) / .4); x *= .7 / np.abs(x).max()
w = wave.open(str(pathlib.Path(__file__).parent.parent / "public/brand/logo.wav"), "wb"); w.setparams((1, 2, SR, 0, "NONE", "")); w.writeframes((x * 32767).astype("<i2").tobytes()); w.close()
