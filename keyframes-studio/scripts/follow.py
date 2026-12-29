"""Cut a vertical 1080x1920 clip out of wide footage, keeping the subject in frame.

    python scripts/follow.py in.mp4 out.mp4 <start> <seconds on screen> <speed> <crop height px> "t:cx,cy t:cx,cy ..."

t is the time in the source; cx, cy is where the subject is, as a part of the frame.
"""
import json
import subprocess
import sys

src, out, start, secs, speed, crop, path = sys.argv[1:8]
start, secs, speed, crop = map(float, (start, secs, speed, crop))
w, h = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height", "-of", "csv=p=0", src],
                               capture_output=True, text=True).stdout.strip().split(",")[:2])
k = 1920 / crop
W, H = round(w * k / 2) * 2, round(h * k / 2) * 2
keys = [(float(t) - start, *map(float, c.split(","))) for t, c in (p.split(":") for p in path.split())]


def expr(i, size, view, aim):
    pos = [(t / speed, min(max(c[i] * size - view * aim, 0), size - view)) for t, *c in keys]
    e = f"{pos[-1][1]:.1f}"
    for (t0, a), (t1, b) in reversed(list(zip(pos, pos[1:]))):
        e = f"if(lt(t,{t1:.3f}),{a:.1f}+({b - a:.1f})*max(0,(t-{t0:.3f}))/{t1 - t0:.3f},{e})"
    return e


vf = (f"setpts=(PTS-STARTPTS)/{speed},fps=30,scale={W}:{H}:flags=lanczos,"
      f"crop=1080:1920:x='{expr(0, W, 1080, .5)}':y='{expr(1, H, 1920, .52)}',unsharp=5:5:0.4,setsar=1")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(start), "-t", str(secs * speed + .3), "-i", src, "-an", "-vf", vf,
                "-t", str(secs), "-c:v", "libx264", "-crf", "17", "-g", "15", "-pix_fmt", "yuv420p", out], check=True)
