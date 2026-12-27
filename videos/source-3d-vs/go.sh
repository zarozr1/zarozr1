cd /tmp/claude-0/s/651421283161/scratchpad/vs
while [ $(ls ../nk/ff | wc -l) -lt 956 ]; do sleep 5; done
sh w0.sh > w0.log 2>&1 & sh w1.sh > w1.log 2>&1; wait; ls ff | wc -l
