#!/bin/bash
# usage: PILL="..." mkep.sh <dir> <key> "<thumb title>" "<thumb sub>" <thumbclip> <thumbtime>
# needs <dir>/h0.mp4 (5 s hook), <dir>/p1.mp4 (15 s story), <dir>/lines.json; hook_<key>/save_<key> in overlays.js
V=/home/user/kannada-audio-plugins/video; S=/home/user/kannada-audio-plugins/studio; D=$V/$1; P=gowris-kitchen-$1
cd $D || exit 1
cp -n $V/opening/op1.mp4 $V/ending/end1.mp4 . ; mkdir -p titles; cp -n $V/day01/titles/end.png titles/
echo '{"parts":[["h0",[[0,5.0]],1],["op1",[[0,8.0]],1],["p1",[[0,15.04]],1],["end1",[[0,13.5]],1]],"titles":[["end",3,0,10.9,null]],"words":[]}' > edit.json
node $S/hlsubs.js lines.json subs >/dev/null && sed "s/day01/$1/" $V/day01/make_srt.py > make_srt.py && python3 make_srt.py
(cd $S/ov && node $V/growth/overlays.js $S/ov >/dev/null 2>&1)
cd $V && bash growth/finish.sh $1 $P $D/titles hook_$2 save_$2 epthumb.js "$3" "$4" $5 $6 60 >/dev/null 2>&1
cd $D && python3 - "$P" <<'PY'
import json,subprocess,sys
P=sys.argv[1];d=json.load(open('lines.json'));O=d['O']
ins=['-i',f'{P}-v2-1080x1920.mp4'];f=[];cur='0:v'
for i,(p,a,b,*_) in enumerate(d['L']):
    ins+=['-i',f'subs/l{i:02d}.png'];f.append(f"[{cur}][{i+1}:v]overlay=enable='between(t,{O[p]+a:.2f},{O[p]+b:.2f})'[v{i}]");cur=f'v{i}'
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(f),'-map',f'[{cur}]','-map','0:a','-c:v','libx264','-crf','16','-preset','medium','-c:a','copy',f'{P}-v3-1080x1920.mp4'],check=True)
PY
ffmpeg -v error -y -i $P-v3-1080x1920.mp4 -c:v libx264 -preset slow -b:v 2450k -pass 1 -passlogfile $S/xpass_$1 -pix_fmt yuv420p -an -f null /dev/null && ffmpeg -v error -y -i $P-v3-1080x1920.mp4 -c:v libx264 -preset slow -b:v 2450k -maxrate 3600k -bufsize 7200k -pass 2 -passlogfile $S/xpass_$1 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart $P-v2-share.mp4
ffmpeg -v error -y -i $P-v3-1080x1920.mp4 -i $P-thumbnail.jpg -map 0 -map 1 -c copy -disposition:v:1 attached_pic $P-v2-best.mp4
mkdir -p $S/qc_$1; for t in 1 3 6 11 14 18 22 26 29 32 35 38 40; do ffmpeg -v error -y -ss $t -i $P-v2-share.mp4 -frames:v 1 -vf scale=140:-1 $S/qc_$1/z$t.png; done
ffmpeg -v error -y $(for t in 1 3 6 11 14 18 22 26 29 32 35 38 40; do echo -i $S/qc_$1/z$t.png; done) -filter_complex hstack=13 $S/qc_$1/final.jpg
ffmpeg -v error -y -i $P-thumbnail.jpg -vf scale=300:-1 $S/qc_$1/th.jpg
ls -la $P-v2-share.mp4; ffprobe -v error -show_entries format=duration -of csv=p=0 $P-v2-share.mp4
