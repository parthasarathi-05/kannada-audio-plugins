#!/bin/bash
# usage: qc.sh name url  -> downloads name.mp4, writes a frame strip, prints cuts and speech gaps
cd /home/user/kannada-audio-plugins/video/mane-maddu
S=/home/user/kannada-audio-plugins/studio
[ -n "$2" ] && { curl -sL -o "$1.mp4" "$2" || exit 1; }
ffprobe -v error -show_entries format=duration -of csv=p=0 "$1.mp4"
ffmpeg -v error -y -i "$1.mp4" -vf "select='eq(n\,12)+eq(n\,72)+eq(n\,130)+eq(n\,190)+eq(n\,250)+eq(n\,300)+eq(n\,340)',scale=240:-1,tile=7x1" -fps_mode vfr -frames:v 1 "$S/qc_$1.jpg"
echo "cuts: $(ffmpeg -i "$1.mp4" -vf "select='gt(scene,0.2)',showinfo" -f null - 2>&1 | grep -oE 'pts_time:[0-9.]+' | cut -d: -f2 | tr '\n' ' ')"
echo "gaps: $(ffmpeg -i "$1.mp4" -af "highpass=f=200,lowpass=f=3500,silencedetect=noise=-34dB:d=0.3" -f null - 2>&1 | grep -oE "silence_(start|end): [0-9.]+" | awk '{printf "%s%.2f ", ($1=="silence_start:")?"| ":"-", $2}')"
date -u +%T
echo "fine cuts: $(ffmpeg -i "$1.mp4" -vf "select='gt(scene,0.06)',showinfo" -f null - 2>&1 | grep -oE 'pts_time:[0-9.]+' | cut -d: -f2 | tr '\n' ' ')"
python3 $S/pitch.py "$1.mp4" | awk '{printf "%s ", $0} END{print ""}'
