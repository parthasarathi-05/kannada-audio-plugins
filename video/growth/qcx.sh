#!/bin/bash
# usage: qcx.sh <projdir> <name> <url> "<pitch segs>"   -> strip, face strip, cuts, pitch
D=$1; N=$2; U=$3; SEGS=$4; S=/home/user/kannada-audio-plugins/studio
bash /home/user/kannada-audio-plugins/video/$D/qc.sh $N "$U" 2>&1 | grep -E "^[0-9.]+$|^cuts"
cd /home/user/kannada-audio-plugins/video/$D && python3 $S/f0seg.py $N.mp4 $SEGS | tail -$(echo $SEGS | wc -w)
ffmpeg -v error -y -i $N.mp4 -vf "select='eq(n\,30)+eq(n\,100)+eq(n\,170)+eq(n\,260)+eq(n\,340)',crop=768:560:0:250,scale=320:-1,tile=5x1" -frames:v 1 $S/face_$N.jpg
ffmpeg -v error -y -i $S/qc_$N.jpg -i $S/face_$N.jpg -filter_complex "[0]scale=1600:-1[a];[1]scale=1600:-1[b];[a][b]vstack" $S/qcx_$N.jpg
