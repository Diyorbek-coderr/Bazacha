#!/bin/bash
# chain.sh "6 1017 SOZLAMA" : a,b,c render + yig'ish
cd /tmp/claude-0/s/252544754133/scratchpad/w2
set -- $1; n=$1; fr=$2; nm=$3
for s in a b c; do rm -rf parts$n$s; ./rend.sh v$n$s.py $n$s $fr 2; ./fin.sh $n$s raw_${nm}_$s && ./wm.sh raw_${nm}_$s.mp4 ${nm}_${s^^}.mp4; done
echo CHAINDONE $n
