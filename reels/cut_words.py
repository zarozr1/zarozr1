#!/usr/bin/env python3
"""cut_words.py <reel folder> <first word index> <index after the last>: removes those words from voice.mp3 and words.json"""
import json, subprocess, sys
from pathlib import Path
R = Path(sys.argv[1]); i, j = int(sys.argv[2]), int(sys.argv[3])
W = json.loads((R / "words.json").read_text("utf8")); a, b = W[i]["s"] - .03, W[j]["s"] - .03
f = f"[0:a]atrim=0:{a},afade=t=out:st={a-.02}:d=0.02[x];[0:a]atrim=start={b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02[y];[x][y]concat=n=2:v=0:a=1[o]"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", R / "voice.mp3", "-filter_complex", f, "-map", "[o]", "-b:a", "192k", R / "cut.mp3"], check=True)
(R / "cut.mp3").replace(R / "voice.mp3")
for w in W[j:]: w["s"], w["e"] = round(w["s"] - b + a, 3), round(w["e"] - b + a, 3)
(R / "words.json").write_text(json.dumps(W[:i] + W[j:], ensure_ascii=False), "utf8"); print("removed", round(b - a, 3), "s")
