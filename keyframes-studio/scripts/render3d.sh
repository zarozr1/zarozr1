#!/bin/sh
# Renders all shots of a Blender video in small parts, one per core, and joins
# them into public/<slug>/<shot>.mp4. Finished frames are kept, so it resumes.
#   PYTHON=<python with bpy> scripts/render3d.sh <video> <framesdir> [render.py flags]
set -e
cd "$(dirname "$0")/.."
video=$1; out=$2; shift 2; export video out flags="$*" PYTHON=${PYTHON:-python3}
mod=$(echo "$video" | tr - _)
list() { "$PYTHON" - <<P
import sys, math; sys.path.insert(0, "blender")
import importlib
for n, (a, b, _) in importlib.import_module("$mod").SHOTS.items(): print(n, math.ceil((b - a) * 30))
P
}
list > "$out.shots"
while read -r s n; do i=0; while [ $i -lt "$n" ]; do j=$((i + 47)); [ $j -ge "$n" ] && j=$((n - 1)); echo "$s $i-$j"; i=$((j + 1)); done; done < "$out.shots" |
  xargs -P"$(nproc)" -L1 sh -c '"$PYTHON" blender/render.py "$video" "$0" "$out/$0" --frames "$1" --threads 1 $flags 2>&1 | grep -iE "error|Traceback" || true'
mkdir -p "public/$video"
while read -r s n; do
  [ "$(ls "$out/$s" | wc -l)" -eq "$n" ] || { echo "$s: frames missing"; exit 1; }
  ffmpeg -nostdin -v error -y -framerate 30 -i "$out/$s/%04d.png" -vf "scale=1080:1920:flags=lanczos,hqdn3d=2:2:2:2" -c:v libx264 -crf 20 -preset slow -pix_fmt yuv420p "public/$video/$s.mp4"
done < "$out.shots"
