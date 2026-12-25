#!/bin/bash
# usage: apply.sh <master.mp4> <hook.png> <save.png> <out_prefix> <thumbnail.jpg>
in=$1; hook=$2; save=$3; out=$4; thumb=$5
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$in")
s=$(python3 -c "print(round($d-4.5,3))")
ffmpeg -v error -y -i "$in" -loop 1 -t 3 -i "$hook" -loop 1 -t 5 -i "$save" -filter_complex \
"[1:v]format=rgba,fade=t=in:st=0:d=0.25:alpha=1,fade=t=out:st=2.5:d=0.3:alpha=1[h];[2:v]format=rgba,fade=t=in:st=0:d=0.35:alpha=1,setpts=PTS+$s/TB[sv];[0:v][h]overlay=eof_action=pass[a];[a][sv]overlay=eof_action=pass,format=yuv420p[v]" \
-map "[v]" -map 0:a -c:v libx264 -preset slow -crf 19 -maxrate 8000k -bufsize 14000k -pix_fmt yuv420p -c:a copy -movflags +faststart "${out}-v2-1080x1920.mp4"
ffmpeg -v error -y -i "${out}-v2-1080x1920.mp4" -c:v libx264 -preset slow -b:v 3200k -maxrate 3800k -bufsize 7000k -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart "${out}-v2-share.mp4"
ffmpeg -v error -y -i "${out}-v2-1080x1920.mp4" -i "$thumb" -map 0 -map 1 -c copy -disposition:v:1 attached_pic "${out}-v2-best.mp4"
ls -la "${out}"-v2-*
