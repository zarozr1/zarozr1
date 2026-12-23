#!/usr/bin/env python3
"""Mixes voice + music + sound effects into mix.m4a and writes index.html from page.tmpl + words.json."""
import json, subprocess
from pathlib import Path
R = Path(__file__).parent; SFX = R.parent.parent / "keyframes-studio/public/sfx"
W = json.loads((R / "words.json").read_text("utf8")); END = 29.4
def at(w, n=1): return [x for x in W if x["w"].strip(".،؟!") == w][n - 1]["s"]
cues = [("hit", at("مصمم"), .5), ("whoosh", at("عمله", 2) - .12, .5), ("hit", at("Claude"), .6), ("whoosh", at("من") - .1, .35),
        ("whoosh", at("بأداة") - .1, .4), ("pop", at("مجانية"), .5), ("hit", at("HyperFrames"), .5), ("whoosh", at("مفتوحة") - .1, .35),
        ("pop", at("نجمة"), .6), ("whoosh", at("كيف") - .1, .4), ("pop", at("بتكتب"), .5), ("whoosh", at("هو") - .1, .3),
        ("whoosh", at("والكود") - .1, .4), ("hit", at("فيديو") if at("فيديو") > 5 else at("بصير"), .5), ("hit", at("نصوص"), .4), ("hit", at("أرقام"), .4),
        ("hit", at("رسوم"), .4), ("whoosh", at("بدون") - .1, .35), ("snip", at("مونتاج"), .6), ("whoosh", at("وتركيبها") - .1, .35),
        ("pop", at("واحد"), .5), ("whoosh", at("بدك") - .1, .35), ("pop", at("وبوصلوك"), .6), ("whoosh", at("واحفظه") - .1, .3), ("hit", at("واحفظه") + .25, .5)]
cues += [("tick", at("بتكتب") + .1 * i, .25) for i in range(14)] + [("tick", at("سطر") + .06 * i, .25) for i in range(16)]
cmd = ["ffmpeg", "-v", "error", "-y", "-i", R / "voice.mp3", "-stream_loop", "-1", "-i", SFX / "beat.wav"]
f = ["[0:a]aresample=48000,loudnorm=I=-15:TP=-1.5,aresample=48000[v]", "[1:a]aresample=48000,volume=0.13[m]"]; mix = "[v][m]"
for i, (n, t, v) in enumerate(cues):
    cmd += ["-i", SFX / f"{n}.wav"]; f.append(f"[{i+2}:a]aresample=48000,volume={v*.6:.2f},adelay={max(0,int(t*1000))}:all=1[s{i}]"); mix += f"[s{i}]"
f.append(f"{mix}amix=inputs={len(cues)+2}:normalize=0:duration=longest,atrim=0:{END},afade=t=out:st={END-.5}:d=0.5,alimiter=limit=0.89:level=0[o]")
subprocess.run([str(c) for c in cmd + ["-filter_complex", ";".join(f), "-map", "[o]", "-c:a", "aac", "-b:a", "192k", R / "mix.m4a"]], check=True)
starts = [0] + [round(at(w, n) - .05, 3) for w, n in [("عمله", 2), ("من", 1), ("بأداة", 1), ("مفتوحة", 1), ("كيف", 1), ("بتكتب", 1), ("هو", 1), ("والكود", 1),
    ("نصوص", 1), ("أرقام", 1), ("رسوم", 1), ("بدون", 1), ("وتركيبها", 1), ("بدك", 1), ("واحفظه", 1)]] + [END]
page = (R / "page.tmpl").read_text("utf8").replace("/*WORDS*/", json.dumps(W, ensure_ascii=False)).replace("/*STARTS*/", json.dumps(starts))
for i in range(16):  # each scene stays up 0.5 s under the next one's entrance
    d = min(starts[i + 1] + .5, END) - starts[i]
    page = page.replace(f'clip" id="s{i+1}"', f'clip" id="s{i+1}" data-start="{starts[i]}" data-duration="{d:.3f}" style="z-index:{i+1}"')
(R / "index.html").write_text(page, "utf8")
