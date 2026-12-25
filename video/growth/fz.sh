#!/bin/bash
# fz.sh <dir> <name> t1 t2 t3 t4  -> face zoom strip $S/fz_<name>.jpg
S=/home/user/kannada-audio-plugins/studio
cd /home/user/kannada-audio-plugins/video/$1; N=$2; shift 2; i=0
for t in "$@"; do ffmpeg -v error -y -ss $t -i $N.mp4 -frames:v 1 -vf "scale=768:-1,crop=400:300:20:250" $S/fzt_$i.jpg; i=$((i+1)); done
ffmpeg -v error -y -i $S/fzt_0.jpg -i $S/fzt_1.jpg -i $S/fzt_2.jpg -i $S/fzt_3.jpg -filter_complex "hstack=4" $S/fz_$N.jpg
