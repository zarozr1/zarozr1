#!/bin/bash
# build.sh source.mp4 workdir out.mp4   (needs ffmpeg, node+playwright, python3 with numpy + opencv<5; PY overrides python)
set -e; cd "$(dirname "$0")"; SRC=$1 W=$2 OUT=$3 PY=${PY:-python3}; mkdir -p "$W/src"
[ -f "$W/src/0001.jpg" ] || ffmpeg -v error -i "$SRC" -r 24000/1001 -q:v 2 "$W/src/%04d.jpg"
[ -f "$W/face.json" ] || $PY face.py "$W/src" "$W/face.json"
$PY overlay.py "$W/overlay.json"; rm -rf "$W/ov"
$PY footage.py "$W/src" "$W/face.json" "$W/foot.mp4" & A=$!
$PY audio.py "$SRC" ../assets/whoosh.mp3 "$W/mix.wav"; wait $A
node render.js "$W/overlay.json" "$W/ov"
ffmpeg -v error -y -i "$W/foot.mp4" -framerate 24000/1001 -i "$W/ov/%04d.png" -i "$W/mix.wav" -filter_complex "[0][1]overlay=format=auto,format=yuv420p[v]" -map "[v]" -map 2:a -c:v libx264 -crf 18 -preset medium -profile:v high -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -movflags +faststart -shortest "$OUT"
