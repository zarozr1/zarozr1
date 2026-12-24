n=$1; o=$2; read D F < $n.dur; H=$((F/2))
python3 ${n}_mus.py & python3 ${n}_fx.py & node v3.js $n ${n}_0.mp4 0 $H & node v3.js $n ${n}_1.mp4 $H $F & wait
printf "file ${n}_0.mp4\nfile ${n}_1.mp4\n" > $n.txt
ffmpeg -y -loglevel error -f concat -i $n.txt -i $n/voice.mp3 -i ${n}_mus.wav -i ${n}_fx.wav -filter_complex "[1:a]loudnorm=I=-16:TP=-2,aresample=48000,apad=whole_dur=$D[v];[2:a]aresample=48000,volume=0.14[m];[3:a]aresample=48000,volume=0.28[f];[v][m][f]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5,aresample=48000[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -t $D -movflags +faststart $o
ffprobe -v error -show_entries stream=codec_name,nb_frames,duration -of compact $o
ffmpeg -hide_banner -nostats -i $o -af ebur128=peak=true -f null - 2>&1 | grep -E ' I:  |Peak:'
ffmpeg -y -loglevel error -i $o -vf "fps=2,scale=140:-2,tile=12x5:padding=3" -frames:v 1 chk_$n.png
