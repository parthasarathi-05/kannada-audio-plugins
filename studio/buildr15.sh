cd /home/user/kannada-audio-plugins/video
PRE=r0 PILL="ಅಜ್ಜಿಯ ಮಹಾಭಾರತ ಕಥೆ 🏹" PARTS="p1 p2 p3 p5" BR=1500k bash growth/mkep2.sh ref15 r15 "ಶತ್ರುವನ್ನೇ ಹೊಗಳಿದ್ರು! 🏹" "ಕರ್ಣ · ಅರ್ಜುನ · ಕೃಷ್ಣ" p3 7.0 || exit 1
cd ref15; ls -l gowris-kitchen-ref15-v2-share.mp4; ffprobe -v error -show_entries format=duration -of csv=p=0 gowris-kitchen-ref15-v2-share.mp4
