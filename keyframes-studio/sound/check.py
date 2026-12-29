"""Listen to a finished reel with numbers: is every effect on its frame, is the
voice clear of the effects, and is the loudness right for Instagram?

    python sound/check.py out/drone-3d-shami.mp4 drone-3d shami
"""
import json
import re
import subprocess
import sys

import numpy as np

from mix import FPS, ROOT, SR, level, read


def lag(a, b, span=0.1):
    """How many ms `a` is behind `b`."""
    n, k = min(len(a), len(b)), int(span * SR)
    c = np.fft.irfft(np.fft.rfft(a[:n], 2 * n) * np.conj(np.fft.rfft(b[:n], 2 * n)))
    c = np.concatenate([c[-k:], c[:k + 1]])
    return (c.argmax() - k) / SR * 1000


def cuts(video):
    """Frames where the picture really changes shot."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-vf", "scale=54:96,format=gray", "-f", "rawvideo", "-"],
                         check=True, capture_output=True).stdout
    f = np.frombuffer(raw, np.uint8).reshape(-1, 96 * 54).astype(float)
    d = np.abs(np.diff(f, axis=0)).mean(1)
    return [int(i) + 1 for i in np.where(d > 6)[0] if d[i] == d[max(0, i - 12):i + 13].max()]


def main(video, slug, voice):
    folder = ROOT / "public" / slug
    mix, say, fx = read(video), read(folder / f"{voice}.mp3"), read(folder / f"sfx-{voice}.wav")
    n = min(map(len, (mix, say, fx)))
    mix, say, fx = mix[:n], say[:n], fx[:n]
    bad = []

    a, b = lag(mix, say), lag(mix - np.roll(say, round(lag(mix, say) * SR / 1000)), fx)
    print(f"voice is {a:+.1f} ms off, effects {b:+.1f} ms off (one frame is {1000 / FPS:.1f} ms)")
    # What the render really did to each level (a mono voice comes out quieter).
    gain = np.linalg.lstsq(np.stack([say, fx], 1), mix, rcond=None)[0]
    print(f"levels in the finished video: voice {20 * np.log10(gain[0]):+.1f} dB, effects {20 * np.log10(gain[1]):+.1f} dB")
    say, fx = say * gain[0], fx * gain[1]
    if max(abs(a), abs(b)) > 1000 / FPS:
        bad.append("sound is more than a frame off")

    seen = cuts(video)
    cues = json.loads((folder / f"sfx-{voice}.json").read_text())
    print("picture cuts at frames", seen)
    for c in cues:
        if "cut" in c["why"]:
            off = min((c["frame"] - s for s in seen), key=abs, default=99)
            print(f"  {c['sound']:12} frame {c['frame']:5}  {off:+d} frames from the cut")
            if abs(off) > 1:
                bad.append(f"{c['sound']} is {off} frames from its cut")

    words = json.loads((ROOT / f"src/videos/{slug}/{voice}.json").read_text())["words"]
    room = [(level(say[int(w["start"] * SR):int(w["end"] * SR)]) - level(fx[int(w["start"] * SR):int(w["end"] * SR)]), w["word"]) for w in words]
    print("voice above effects, tightest words:", ", ".join(f"{w} {r:.0f} dB" for r, w in sorted(room)[:4]))
    bad += [f"effects cover the word {w}" for r, w in room if r < 8]

    log = subprocess.run(["ffmpeg", "-i", video, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    loud = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", log)[-1])
    peak = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", log)[-1])
    print(f"loudness {loud} LUFS, true peak {peak} dBFS")
    if not -17 <= loud <= -13:
        bad.append("loudness should be near -15 LUFS")
    if peak > -0.5:
        bad.append("peak is too close to clipping")

    print("PROBLEMS: " + "; ".join(bad) if bad else "All checks passed. A person still has to listen: this cannot judge taste.")
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:4]))
