"""Writes overlay data (output-time captions and cues) for overlay.html"""
import json, sys
from timeline import *
# captions.json (kept out of git): {"captions": [[speaker, [[word, src_time]...], end, style]...], "list": [[label, src_time]...]}
T = json.load(open("captions.json")); C = T["captions"]
segs, total = layout(); caps = []
for i, (who, ws, end, st) in enumerate(C):
    f = (lambda x: x - segs[0]["a"]) if st == "teaser" else at
    caps.append(dict(who=who, st=st, end=f(end), w=[[w, f(t)] for w, t in ws]))
json.dump(dict(fps=FPS, frames=total + round(CARD * FPS), card=total / FPS, body=segs[2]["t0"], react=segs[1]["t0"], drop=at(31.42),
    gauge=[at(11.34), at(12.95), at(13.72), at(15.60)], list=[[n, at(t)] for n, t in T["list"]], listEnd=at(21.70), caps=caps), open(sys.argv[1], "w"), ensure_ascii=False)
