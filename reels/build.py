#!/usr/bin/env python3
"""build.py <reel folder>: spec.json + words.json + page.tmpl + voice.mp3 -> index.html + mix.m4a

spec.json: {"end": s, "scenes": [["word", n], ...], "cues": [["sound", "word", n, offset, volume], ...]}
Every scene after the first starts at the n-th time its word is spoken."""
import json, subprocess, sys
from pathlib import Path
R = Path(sys.argv[1]).resolve(); HERE = Path(__file__).resolve().parent; SFX = HERE.parent / "keyframes-studio/public/sfx"
load = lambda n: json.loads((R / n).read_text("utf8"))
W, S = load("words.json"), load("spec.json"); END = S["end"]
def at(w, n=1):
    m = [x["s"] for x in W if x["w"].strip(".،؟!") == w]
    if len(m) < n: sys.exit(f"'{w}' is not spoken {n} time(s)")
    return m[n - 1]
cmd = ["ffmpeg", "-v", "error", "-y", "-i", R / "voice.mp3", "-stream_loop", "-1", "-i", SFX / "beat.wav"]
f = ["[0:a]loudnorm=I=-15:TP=-1.5,aresample=48000[v]", "[1:a]aresample=48000,volume=0.13[m]"]; mix = "[v][m]"
for i, (name, w, n, off, vol) in enumerate(S["cues"]):
    own = HERE / "sfx" / f"{name}.wav"; cmd += ["-i", own if own.exists() else SFX / f"{name}.wav"]
    f.append(f"[{i+2}:a]aresample=48000,volume={vol},adelay={max(0, int((at(w, n) + off) * 1000))}:all=1[s{i}]"); mix += f"[s{i}]"
f.append(f"{mix}amix=inputs={len(S['cues'])+2}:normalize=0:duration=longest,atrim=0:{END},afade=t=out:st={END-0.5}:d=0.5,alimiter=limit=0.89:level=0[o]")
subprocess.run([str(c) for c in cmd + ["-filter_complex", ";".join(f), "-map", "[o]", "-c:a", "aac", "-b:a", "192k", R / "mix.m4a"]], check=True)
starts = [0] + [round(at(w, n) - .05, 3) for w, n in S["scenes"]] + [END]
page = (R / "page.tmpl").read_text("utf8").replace("/*WORDS*/", json.dumps(W, ensure_ascii=False)).replace("/*STARTS*/", json.dumps(starts)).replace("{{END}}", str(END))
for i in range(len(starts) - 1):  # each scene stays up 0.5 s under the next one's entrance
    d = min(starts[i + 1] + .5, END) - starts[i]
    page = page.replace(f'clip" id="s{i+1}"', f'clip" id="s{i+1}" data-start="{starts[i]}" data-duration="{d:.3f}" style="z-index:{i+1}"')
(R / "index.html").write_text(page, "utf8")
