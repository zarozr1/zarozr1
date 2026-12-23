#!/usr/bin/env bash
# Synthesizes the sound effects and a simple beat (no samples, no licences).
# Usage: npm run sfx
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p public/sfx
gen() { # name, duration, expression, filters
  ffmpeg -v error -y -f lavfi -i "aevalsrc='$3':s=44100:d=$2" -af "$4" -ac 1 "public/sfx/$1.wav"
}
gen whoosh 0.45 "(random(0)*2-1)*pow(sin(PI*t/0.45),3)" "bandpass=f=1100:w=1400,volume=1.6"
gen pop 0.16 "sin(2*PI*(420*t+1400*t*t))*exp(-26*t)" "volume=0.8"
gen tick 0.05 "(random(0)*2-1)*exp(-160*t)+0.5*sin(2*PI*2600*t)*exp(-120*t)" "highpass=f=900,volume=0.9"
gen snip 0.22 "(random(0)*2-1)*(exp(-70*t)+0.9*exp(-70*abs(t-0.11)))" "highpass=f=2600,volume=0.9"
gen hit 1.1 "0.8*sin(2*PI*(52*t+9*(1-exp(-18*t))))*exp(-4*t)+0.12*(random(0)*2-1)*exp(-30*t)" "alimiter=limit=0.9"
# 2 s loop at 120 bpm: kick on the beat, hat off the beat, soft bass.
gen beat 2 "0.8*sin(2*PI*(48*mod(t,0.5)+5*(1-exp(-30*mod(t,0.5)))))*exp(-9*mod(t,0.5))+0.10*(random(0)*2-1)*exp(-45*mod(t+0.25,0.5))+0.16*sin(2*PI*if(lt(t,1),55,65.5)*t)" "alimiter=limit=0.9"
ls public/sfx
