cd /home/user/kannada-audio-plugins/video
PILL="ಅಜ್ಜಿಯ ಸರಳ ಸಲಹೆ ❤️" PARTS="p1 p2 p3" BR=1800k bash growth/mkep2.sh heart hrt "ಹೃದಯ ಚೆನ್ನಾಗಿರಲಿ ❤️" "ಅಜ್ಜಿಯ ಸರಳ ಸಲಹೆ" p2 13.0 || exit 1
cd heart; S=gowris-kitchen-heart-v2-share.mp4; mv $S n.mp4
ffmpeg -v error -y -i n.mp4 -filter:v setpts=PTS/1.07 -filter:a atempo=1.07 -c:v libx264 -b:v 1850k -pass 1 -passlogfile /tmp/hp -an -f mp4 /dev/null && \
ffmpeg -v error -y -i n.mp4 -filter:v setpts=PTS/1.07 -filter:a atempo=1.07 -c:v libx264 -b:v 1850k -pass 2 -passlogfile /tmp/hp -c:a aac -b:a 128k -movflags +faststart $S && rm n.mp4
ls -l $S; ffprobe -v error -show_entries format=duration -of csv=p=0 $S
