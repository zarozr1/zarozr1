#!/usr/bin/env bash
# New sound on a finished render, in seconds: use it when only the effects changed.
#   scripts/remix.sh <composition id> <slug> <voice>
# Same levels as the render: a mono voice 3 dB down in each ear, effects as they are.
set -euo pipefail
cd "$(dirname "$0")/.."
ffmpeg -v error -y -i "out/$1.mp4" -i "public/$2/$3.mp3" -i "public/$2/sfx-$3.wav" -filter_complex \
  "[1:a]aresample=48000,pan=stereo|c0=0.7071*c0|c1=0.7071*c0,apad[v];[2:a][v]amix=inputs=2:duration=first:normalize=0[a]" \
  -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart "out/$1.tmp.mp4"
mv "out/$1.tmp.mp4" "out/$1.mp4"
