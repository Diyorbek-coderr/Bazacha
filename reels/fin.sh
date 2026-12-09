#!/bin/bash
# fin.sh <tag> <name>
k=$1; n=$2; ls parts$k/p*.mp4 | sort | sed "s#^#file '#; s#\$#'#" > parts$k.txt
ffmpeg -v error -y -f concat -safe 0 -i parts$k.txt -i mix$k.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf 22 -maxrate 5M -bufsize 10M -pix_fmt yuv420p -af "loudnorm=I=-14:TP=-1.5:LRA=11" -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart $n.mp4
ls -la $n.mp4; ffprobe -v error -show_entries format=duration -of csv=p=0 $n.mp4
ffmpeg -v error -y -i $n.mp4 -vf "fps=1.5,scale=150:-1,tile=12x4" -frames:v 1 sheet$k.jpg
