cd /home/user/kannada-audio-plugins/video
PILL="ಮಂಡ್ಯ ಹಳ್ಳಿ ಸ್ಟೈಲ್ 🥥" PARTS="p1 p2 p3" BR=1800k bash growth/mkep2.sh kobbari kob "ಸುಟ್ಟ ಕೊಬ್ಬರಿ ಬಜ್ಜಿ 🔥" "ಸೌದೆ ಒಲೆ · ಮಣ್ಣಿನ ಪಾತ್ರೆ" p3 14.0 || exit 1
cd kobbari; S=gowris-kitchen-kobbari-v2-share.mp4; mv $S n.mp4
ffmpeg -v error -y -i n.mp4 -filter:v setpts=PTS/1.07 -filter:a atempo=1.07 -c:v libx264 -b:v 1850k -pass 1 -passlogfile /tmp/kp -an -f mp4 /dev/null && \
ffmpeg -v error -y -i n.mp4 -filter:v setpts=PTS/1.07 -filter:a atempo=1.07 -c:v libx264 -b:v 1850k -pass 2 -passlogfile /tmp/kp -c:a aac -b:a 128k -movflags +faststart $S && rm n.mp4
ls -l $S; ffprobe -v error -show_entries format=duration -of csv=p=0 $S
