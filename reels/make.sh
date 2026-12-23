#!/usr/bin/env bash
# make.sh <reel folder>: build, render, level the sound, check. Result: <folder>/out/<folder>.mp4 + out/sheet.jpg
set -euo pipefail
cd "$(dirname "$0")"; n=${1%/}; HF=$PWD/../claude-edit/node_modules/.bin/hyperframes
[ -x "$HF" ] || (cd ../claude-edit && npm install --no-audit --no-fund >/dev/null)
export HYPERFRAMES_NO_TELEMETRY=1
if [ -f "$n/build.py" ]; then python3 "$n/build.py"; else python3 build.py "$n"; fi
mkdir -p "$n/out"; cd "$n"
"$HF" render . -o out/raw.mp4 -f 60 --quiet --no-best-effort >out/log 2>&1 || { tail -5 out/log; exit 1; }
ffmpeg -v error -y -i out/raw.mp4 -c:v copy -af loudnorm=I=-14:TP=-1.5 -ar 48000 -c:a aac -b:a 192k -movflags +faststart "out/$n.mp4"
ffmpeg -v error -y -i "out/$n.mp4" -vf "fps=2,scale=180:-2,tile=12x6:padding=3" -frames:v 1 -update 1 out/sheet.jpg
ffmpeg -hide_banner -nostats -i "out/$n.mp4" -af ebur128=peak=true -vf freezedetect=n=0.0005:d=1 -f null - 2>&1 | grep -E ' I:  |Peak:|freeze_(start|dur)' | tail -6
echo "$n: $(ffprobe -v error -show_entries format=duration -of csv=p=0 "out/$n.mp4") s"
