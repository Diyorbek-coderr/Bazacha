#!/bin/bash
# q.sh <script> <tag> <frames>: 4 ta bo'sh yadro chiqquncha kutib, keyin render qiladi
cd /tmp/claude-0/s/252544754133/scratchpad/w2
while [ $(pgrep -fc " part [0-9]") -gt 2 ]; do sleep 5; done
./rend.sh $1 $2 $3 2
