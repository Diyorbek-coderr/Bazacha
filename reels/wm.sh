#!/bin/bash
# wm.sh in.mp4 out.mp4  — @oripov_diyorbek pill, 0.6s dan yumshoq chiqadi
cd /tmp/claude-0/s/252544754133/scratchpad/w2
ffmpeg -v error -y -i "$1" -loop 1 -i wm.png -filter_complex "[1:v]format=rgba,fade=in:st=0.6:d=0.5:alpha=1[w];[0:v][w]overlay=0:0:shortest=1" -map 0:a -c:a copy -c:v libx264 -preset slow -crf 22 -maxrate 5M -bufsize 10M -pix_fmt yuv420p -movflags +faststart "$2"
ls -la "$2"
