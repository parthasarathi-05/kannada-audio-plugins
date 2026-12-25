cd /home/user/kannada-audio-plugins/video/$1; P=$2; S=/home/user/kannada-audio-plugins/studio
bash /home/user/kannada-audio-plugins/video/growth/apply.sh $P-1080x1920.mp4 $S/ov/$3.png $S/ov/$4.png $P $P-thumbnail.jpg >/dev/null 2>&1
ffmpeg -v error -y -i $P-v2-1080x1920.mp4 -c:v libx264 -preset slow -b:v 2450k -pass 1 -passlogfile $S/xpass_$1 -pix_fmt yuv420p -an -f null /dev/null
ffmpeg -v error -y -i $P-v2-1080x1920.mp4 -c:v libx264 -preset slow -b:v 2450k -maxrate 3200k -bufsize 6000k -pass 2 -passlogfile $S/xpass_$1 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart $P-v2-share.mp4
ls -la $P-v2-share.mp4
