#!/bin/bash
# rend.sh <script> <tag> <frames> [nproc]
cd /tmp/claude-0/s/252544754133/scratchpad/w2
S=$1; T=$2; N=$3; K=${4:-2}; rm -rf parts$T; step=$(( (N+K-1)/K ))
for ((a=0; a<N; a+=step)); do b=$((a+step)); [ $b -gt $N ] && b=$N; python3 $S part $a $b 2>/dev/null & done; wait
echo "done $T $(ls parts$T | wc -l)"
