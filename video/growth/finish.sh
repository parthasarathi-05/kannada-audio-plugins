#!/bin/bash
# usage: finish.sh <dir> <prefix> <titlesdir> <hook> <save> <thumbjs> "<title>" "<sub>" <clip> <time> <cropY>
D=/home/user/kannada-audio-plugins/video/$1; P=$2; S=/home/user/kannada-audio-plugins/studio
cd $D || exit 1
TH=$S/th_$1; mkdir -p $TH
ffmpeg -v error -y -ss ${10} -i ${9}.mp4 -frames:v 1 -vf "crop=768:839:0:${11},scale=1080:1180" $TH/A.jpg; cp $TH/A.jpg $TH/P.jpg
ffmpeg -v error -y -ss ${10} -i ${9}.mp4 -frames:v 1 -vf "scale=1080:1920,gblur=sigma=20" $TH/G.jpg
(cd $S/tthumb && node $6 $TH $D/$P-thumbnail.jpg "$7" "$8")
W=$D OUT=$P EJ=edit.json TD=$3 python3 /home/user/kannada-audio-plugins/video/growth/${BUILD:-build4.py} || exit 1
bash /home/user/kannada-audio-plugins/video/growth/apply.sh $P-1080x1920.mp4 $S/ov/$4.png $S/ov/$5.png $P $P-thumbnail.jpg >/dev/null 2>&1
ffmpeg -v error -y -i $P-v2-1080x1920.mp4 -c:v libx264 -preset slow -b:v 2450k -pass 1 -passlogfile $S/xpass_$1 -pix_fmt yuv420p -an -f null /dev/null
ffmpeg -v error -y -i $P-v2-1080x1920.mp4 -c:v libx264 -preset slow -b:v 2450k -maxrate 3200k -bufsize 6000k -pass 2 -passlogfile $S/xpass_$1 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart $P-v2-share.mp4
ls -la $P-v2-share.mp4 $P-thumbnail.jpg
