#!/usr/bin/env python3
"""add_follow.py <reel folder>: puts the spoken line in follow/ ("follow me, every day something useful") after the reel's
own voice, once, and adds its words to words.json. Then add a scene ["وتابعني", 1] and raise "end" in spec.json."""
import json, subprocess, sys
from pathlib import Path
R, F = Path(sys.argv[1]), Path(__file__).resolve().parent / "follow"
W, X = (json.loads((d / "words.json").read_text("utf8")) for d in (R, F))
if any(w["w"].startswith("وتابعني") for w in W): sys.exit("already added")
t = round(W[-1]["e"] + .12, 3); n = "loudnorm=I=-16:TP=-2,aresample=48000,aformat=channel_layouts=mono"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", R / "voice.mp3", "-i", F / "voice.mp3", "-filter_complex",
  f"[0:a]{n},apad,atrim=0:{t}[a];[1:a]{n}[b];[a][b]concat=n=2:v=0:a=1[o]", "-map", "[o]", "-b:a", "192k", R / "joined.mp3"], check=True)
(R / "joined.mp3").replace(R / "voice.mp3")
(R / "words.json").write_text(json.dumps(W + [dict(w=x["w"], s=round(x["s"] + t, 3), e=round(x["e"] + t, 3)) for x in X], ensure_ascii=False), "utf8")
print("follow line starts at", t, "ends at", round(X[-1]["e"] + t, 2))
