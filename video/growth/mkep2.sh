#!/bin/bash
# Info-episode build (26 Dec, user: no 5 s hook clip; start with the signature opening, Ajji explains the info).
# 26 Dec (user chose option 3): first 5 s = a shot that starts like the reference video (our own visuals), clip r0.mp4, then op1.
# NOOP=1 skips the signature opening (30 Dec, New Year: user said no entry scene).
# usage: PILL="..." PARTS="p1 p2 p3" [PRE=r0] [BR=1800k] mkep2.sh <dir> <key> "<thumb title>" "<thumb sub>" <thumbclip> <thumbtime>
# needs <dir>/<part>.mp4 (15 s each), <dir>/lines.json {"L":[[part,start,end,kn,key,en],...]} (O is computed here)
V=/home/user/kannada-audio-plugins/video; S=/home/user/kannada-audio-plugins/studio; D=$V/$1; P=gowris-kitchen-$1
cd $D || exit 1
cp -n $V/opening/op1.mp4 $V/ending/end1.mp4 . 2>/dev/null; mkdir -p titles; cp -n $V/day01/titles/end.png titles/ 2>/dev/null
rm -rf subs; NOOP=$NOOP OPMAX=$OPMAX ENDMAX=$ENDMAX python3 - "$PARTS" "$PRE" <<'PY'
import json,sys,subprocess,os
parts=['op1']+sys.argv[1].split()+['end1']
dur=lambda f:float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f+'.mp4']))
pre=[[sys.argv[2],[[0,min(5.0,dur(sys.argv[2]))]],1]] if sys.argv[2] else []
E=pre+([] if os.environ.get('NOOP') else [["op1",[[0,min(float(os.environ.get("OPMAX",8.0)),dur("op1"))]],1]])+[[p,[[0,min(15.04,dur(p))]],1] for p in parts[1:-1]]+[["end1",[[0,min(float(os.environ.get("ENDMAX",13.5)),dur("end1"))]],1]]
O={};t=0
for i,e in enumerate(E):
    O[e[0]]=round(t,2);t+=e[1][0][1]-0.25
json.dump({"parts":E,"titles":[["end",len(E)-1,0,10.9,None]],"words":[]},open('edit.json','w'))
d=json.load(open('lines.json'));d['O']=O;json.dump(d,open('lines.json','w'),ensure_ascii=False)
print(O, 'total', round(t+0.25,2))
PY
node $S/hlsubs.js lines.json subs >/dev/null && sed "s/day01/$1/" $V/day01/make_srt.py > make_srt.py && python3 make_srt.py
(cd $S/ov && node $V/growth/overlays.js $S/ov >/dev/null 2>&1)
cd $V && bash growth/finish.sh $1 $P $D/titles hook_$2 save_$2 epthumb.js "$3" "$4" $5 $6 60 >/dev/null 2>&1
rm -f $V/$P-v2-share.mp4
cd $D && python3 - "$P" <<'PY'
import json,subprocess,sys
P=sys.argv[1];d=json.load(open('lines.json'));O=d['O']
ins=['-i',f'{P}-v2-1080x1920.mp4'];f=[];cur='0:v'
for i,(p,a,b,*_) in enumerate(d['L']):
    ins+=['-i',f'subs/l{i:02d}.png'];f.append(f"[{cur}][{i+1}:v]overlay=enable='between(t,{O[p]+a:.2f},{O[p]+b:.2f})'[v{i}]");cur=f'v{i}'
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(f),'-map',f'[{cur}]','-map','0:a','-c:v','libx264','-crf','16','-preset','medium','-c:a','copy',f'{P}-v3-1080x1920.mp4'],check=True)
PY
B=${BR:-1800k}
ffmpeg -v error -y -i $P-v3-1080x1920.mp4 -c:v libx264 -preset slow -b:v $B -pass 1 -passlogfile $S/xpass_$1 -pix_fmt yuv420p -an -f null /dev/null && ffmpeg -v error -y -i $P-v3-1080x1920.mp4 -c:v libx264 -preset slow -b:v $B -maxrate 3200k -bufsize 6400k -pass 2 -passlogfile $S/xpass_$1 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart $P-v2-share.mp4
ffmpeg -v error -y -i $P-v3-1080x1920.mp4 -i $P-thumbnail.jpg -map 0 -map 1 -c copy -disposition:v:1 attached_pic $P-v2-best.mp4
L=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $P-v2-share.mp4)
mkdir -p $S/qc_$1; rm -f $S/qc_$1/z*.png; TS=$(python3 -c "print(' '.join(f'{$L*(i+0.5)/14:.1f}' for i in range(14)))")
for t in $TS; do ffmpeg -v error -y -ss $t -i $P-v2-share.mp4 -frames:v 1 -vf scale=140:-1 $S/qc_$1/z$t.png; done
ffmpeg -v error -y $(for t in $TS; do echo -i $S/qc_$1/z$t.png; done) -filter_complex hstack=14 $S/qc_$1/final.jpg
ffmpeg -v error -y -i $P-thumbnail.jpg -vf scale=300:-1 $S/qc_$1/th.jpg
ls -la $P-v2-share.mp4; echo "dur $L"
