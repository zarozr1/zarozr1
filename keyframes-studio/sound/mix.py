"""Sound design for a reel: real recorded sounds, each laid on the exact frame.

    python sound/mix.py drone_3d shami      -> public/drone-3d/sfx-shami.wav

Recorded sounds live in public/sfx/real (see CREDITS.md there). Every one has a
sync point (the peak of a whoosh, the attack of a hit) and that point, not the
start of the file, goes on the frame. What nobody recorded is made in code.
"""
import importlib
import json
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
SR, FPS = 48000, 60
SYNC = json.loads((ROOT / "public/sfx/real/sync.json").read_text())


def read(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)


def db(x):
    return 10 ** (x / 20)


def level(x):
    """Loudness in dB of the parts of `x` that are not silent."""
    n = SR // 20
    p = np.array([np.mean(x[i:i + n] ** 2) for i in range(0, max(1, len(x) - n), n)]) + 1e-12
    return 10 * np.log10(np.mean(p[p > p.max() * 1e-3]))


class Mix:
    def __init__(self, seconds):
        self.out = np.zeros((int(seconds * SR), 2))
        self.t = np.arange(len(self.out)) / SR
        self.cues = []

    def hit(self, name, at, peak, speed=1.0, pan=0.0, why=""):
        """Lay a recorded sound so its sync point falls on the frame nearest `at`."""
        x = read(ROOT / f"public/sfx/real/{name}.wav")
        sync = SYNC[name]
        if speed != 1:
            x = np.interp(np.arange(0, len(x) - 1, speed), np.arange(len(x)), x)
        x = x / np.abs(x).max() * db(peak)
        at = round(at * FPS) / FPS
        i = round((at - sync / speed) * SR)
        if i < 0:
            x, i = x[-i:], 0
        x = x[:len(self.out) - i]
        fade = min(len(x), SR // 100)
        x[-fade:] *= np.linspace(1, 0, fade)
        a = (pan + 1) * np.pi / 4
        self.out[i:i + len(x)] += x[:, None] * [np.cos(a) * 2 ** 0.5, np.sin(a) * 2 ** 0.5]
        self.cues.append(dict(sound=name, at=at, frame=round(at * FPS), why=why))

    def bed(self, x):
        self.out += x if x.ndim == 2 else x[:, None]


def main(video, voice):
    mod = importlib.import_module(video)
    folder = ROOT / "public" / mod.SLUG
    track = json.loads((ROOT / f"src/videos/{mod.SLUG}/{voice}.json").read_text())
    m = Mix(track["duration"] + 0.6)
    mod.design(m, track)

    # The voice always wins: everything else dips while someone is speaking.
    speech = np.zeros(len(m.t))
    for w in track["words"]:
        speech[int(w["start"] * SR):int(w["end"] * SR)] = 1
    k = int(0.12 * SR)
    speech = np.convolve(np.pad(speech, k, mode="edge"), np.ones(k) / k, "same")[k:-k]
    m.out *= (1 - (1 - db(-10)) * speech)[:, None]

    out = folder / f"sfx-{voice}.wav"
    with wave.open(str(out), "wb") as f:
        f.setnchannels(2), f.setsampwidth(2), f.setframerate(SR)
        f.writeframes((np.clip(m.out, -1, 1) * 32767).astype("<i2").tobytes())
    (folder / f"sfx-{voice}.json").write_text(json.dumps(m.cues, ensure_ascii=False, indent=1) + "\n")

    v = read(folder / track["audio"])
    print(f"{out.name}: {len(m.cues)} cues, voice {level(v):.1f} dB, effects {level(m.out.sum(1) / 2 ** 0.5):.1f} dB, "
          f"peak of the two together {20 * np.log10(np.abs(m.out[:len(v)].sum(1) / 2 ** 0.5 + v[:len(m.out)]).max()):.1f} dB")


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).parent))
    main(*sys.argv[1:3])
