"""Cut, reframe on the tracked face, grade -> lossless-ish silent video. usage: footage.py SRC_FRAMES_DIR face.json out.mp4"""
import sys, json, subprocess, numpy as np, cv2
from timeline import *
src, facef, out = sys.argv[1:4]
face = json.load(open(facef)); N = len(face)
pts = {i: (f[0], f[1]) for i, f in enumerate(face) if f and 215 < f[2] < 330 and i / FPS < 31.4 or f and i / FPS > 33.6 and 215 < f[2] < 330}
for t, p in {31.5: (524, 416), 32.0: (610, 387), 32.5: (625, 400), 33.0: (592, 390), 33.4: (470, 480), 34.4: (400, 560)}.items(): pts[round(t * FPS)] = p
k = sorted(pts); X = np.interp(range(N), k, [pts[i][0] for i in k]); Y = np.interp(range(N), k, [pts[i][1] for i in k])
def med(v, r=5): return np.array([np.median(v[max(0, i - r):i + r + 1]) for i in range(len(v))])
def smooth(v):
    g = np.exp(-np.arange(-24, 25) ** 2 / (2 * 9.0 ** 2)); g /= g.sum()
    return np.convolve(np.pad(med(v), 24, mode="edge"), g, "valid")
X, Y = smooth(X), smooth(Y)
W, H = 1080, 1920
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
vig = (1 - .16 * np.clip(((xx / W - .5) ** 2 * 1.5 + (yy / H - .42) ** 2 * 1.3) * 1.7, 0, 1))[..., None]
# gentle S-curve, lifted warmth, tamed highlights
x = np.arange(256) / 255.
base = np.clip(x - .028 * np.sin(x * 2 * np.pi) + .02 * np.sin(x * np.pi), 0, 1)
lut = np.stack([np.clip(base * .992, 0, 1), base, np.clip(base * 1.006, 0, 1)], -1)
lut = (lut * 255).astype(np.uint8).reshape(1, 256, 3)
ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "24000/1001", "-i", "-", "-c:v", "libx264", "-crf", "12", "-preset", "veryfast", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
segs, total = layout()
last = None
for s in segs:
    for j in range(s["n"]):
        i = min(s["f"] + j, N - 1); im = cv2.imread(f"{src}/{i+1:04d}.jpg")
        u = j / max(1, s["n"] - 1); z = s["z0"] + (s["z1"] - s["z0"]) * u
        z *= 1 + .05 * np.exp(-j / 2.2)              # punch on every cut
        w, h = 720 / z, 1280 / z
        cx = np.clip(X[i], w / 2, 720 - w / 2); cy = np.clip(Y[i] + .085 * h, h / 2, 1280 - h / 2)
        M = np.float32([[W / w, 0, W / 2 - cx * W / w], [0, H / h, H / 2 - cy * H / h]])
        o = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
        o = cv2.addWeighted(o, 1.25, cv2.GaussianBlur(o, (0, 0), 2.0), -.25, 0)
        o = cv2.LUT(o, lut)
        hsv = cv2.cvtColor(o, cv2.COLOR_BGR2HSV); hsv[..., 1] = cv2.multiply(hsv[..., 1], 1.05); o = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
        o = (o * vig).astype(np.uint8)
        ff.stdin.write(o.tobytes()); last = o
for j in range(round(CARD * FPS)):                    # blurred backdrop under the end card
    if j < 14: o = cv2.GaussianBlur(last, (0, 0), 1 + j * 3)
    ff.stdin.write(o.tobytes())
ff.stdin.close(); ff.wait(); print(total / FPS, "+", CARD)
