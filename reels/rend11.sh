#!/bin/bash
# rend11.sh <key>: 4 bo'lakda render, keyin mix bilan birlashtirish
cd /home/user/Bazacha/reels; k=$1
NF=$(python3 ed.py $k info 2>/dev/null | awk '{print $3}'); st=$(( (NF+3)/4 ))
rm -rf out11/parts_$k
for ((a=0; a<NF; a+=st)); do python3 ed.py $k part $a $((a+st)) 2>/dev/null & done; wait
ls out11/parts_$k/p*.mp4 | sort | sed "s#^#file '$PWD/#; s#\$#'#" > out11/l_$k.txt
ffmpeg -v error -y -f concat -safe 0 -i out11/l_$k.txt -i out11/mix_$k.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf 20 -maxrate 6M -bufsize 12M -pix_fmt yuv420p -af "loudnorm=I=-14:TP=-1.5:LRA=11" -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart out11/$k.mp4
echo "$k $(ffprobe -v error -show_entries format=duration -of csv=p=0 out11/$k.mp4) $(du -h out11/$k.mp4 | cut -f1)"
