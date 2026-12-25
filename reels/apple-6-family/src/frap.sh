cd /home/user/zarozr1/reels; S=/tmp/claude-0/s/355067940433/scratchpad
(cd $S && python3 gen_a$2.py >/dev/null) && python3 $S/spec_ap.py $2 && python3 $S/compose.py $1 $S/ra$2 && python3 build.py $1
grep -o ' id="[a-zA-Z0-9]*"' $1/index.html | sort | uniq -d; node $S/fr2.js $1 e$2_; cd $S; ffmpeg -v error -y -i e$2_%02d.png -vf "scale=360:-2,tile=5x2:padding=6" -frames:v 1 e$2.jpg
