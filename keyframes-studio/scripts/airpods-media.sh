#!/usr/bin/env bash
# Downloads Apple's official AirPods pictures and clips for the "airpods" reel into public/airpods.
# They belong to Apple, so they are not kept in this repo. Needs curl, ffmpeg and Python with Pillow.
set -euo pipefail
cd "$(dirname "$0")/.."
out=public/airpods; mkdir -p "$out"; t=$(mktemp -d); trap 'rm -rf "$t"' EXIT
A=https://www.apple.com; P=$A/105/media/us/airpods-pro/2025/7acffb13-4adb-40b1-9393-8f1c99bc6c90/anim
clip(){ curl -sf "$2" -o "$t/$1"; ffmpeg -v error -y -i "$t/$1" -vf "$3" -an -c:v libx264 -crf 17 -pix_fmt yuv420p "$out/$1"; }
clip dance.mp4 $A/105/media/us/airpods-5/2026/1bae77a6-82ef-46c2-875f-571e880dbfe2/anim/hero-airpods/xsmall_2x.mp4 scale=1080:-2
clip hero.mp4 $P/hero/large_2x.mp4 crop=2100:2100,scale=1200:1200
clip heart.mp4 $P/heart-rate/large_2x.mp4 crop=1824:1824:1400:0,scale=1200:1200
clip fit.mp4 $P/fit-feel/large_2x.mp4 crop=1824:1824:1400:0,scale=1200:1200
clip battery.mp4 $A/105/media/us/airpods-pro/2025/ab88f834-9c62-4bab-8cf8-f5e866987d6e/anim/battery/large_2x.mp4 scale=1080:-2
curl -sf "$A/v/airpods/compare/j/images/overview/airpods_5gen_opened__gfck8awjjcia_large_2x.png" -o "$out/five-case.png"
curl -sf "$A/v/airpods-pro/t/images/overview/battery/case__b87ou7jna9de_large_2x.png" -o "$out/pro-case.png"
curl -sf "$A/v/airpods-5/a/images/overview/welcome/hero_airpods_startframe__ebnozerz0f6u_large_2x.jpg" -o "$out/five-ear.jpg"
curl -sf "$A/v/airpods/af/images/overview/consider/card_noise_cancellation__bcl69t06noci_large_2x.jpg" -o "$out/ring.jpg"
curl -sf "$A/v/airpods-pro/t/images/overview/highlights/highlights_hearing_aid__dh5og4rjwcq6_large_2x.jpg" -o "$out/hearing.jpg"
curl -sf "$A/mideast/airpods-5/a/t3/channel-images-en/anc_bg_large_2x.png" -o "$t/anc.png" && ffmpeg -v error -y -i "$t/anc.png" -q:v 2 "$out/anc.jpg"
curl -sf "$A/v/airpods/compare/j/images/overview/icon_sweatwaterresistance__wd53s2nrgz2e_large_2x.png" -o "$t/drop.png"
python3 -c "
import sys
from PIL import Image
a = Image.open(sys.argv[1]).convert('RGBA').split()[3]
w = Image.new('RGBA', a.size, (255, 255, 255, 0)); w.putalpha(a); w.save(sys.argv[2])" "$t/drop.png" "$out/drop.png"
ls "$out"
