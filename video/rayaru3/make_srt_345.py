C={3:[(0.3,4.6,"ತಂಜಾವೂರು ಅನ್ನೋ ಊರಲ್ಲಿ, ಬಹಳ ವರ್ಷ ಮಳೆನೇ ಬರಲಿಲ್ಲವಂತೆ.","In a town called Thanjavur, it did not rain for many years."),
 (6.1,9.0,"ರಾಯರು ಯಾಗ ಮಾಡಿ ದೇವರನ್ನ ಪ್ರಾರ್ಥಿಸಿದರು.","Rayaru performed a yaga and prayed to God."),
 (11.8,15.7,"ಆಗ ಧೋ ಅಂತ ಮಳೆ ಬಂತಂತೆ! ಹೊಲ ಎಲ್ಲಾ ಹಸಿರಾಯ್ತು.","Then heavy rain poured down! All the fields turned green."),
 (16.0,21.5,"ಖುಷಿಯಾದ ರಾಜ ಮುತ್ತಿನ ಹಾರ ಕೊಟ್ಟ. ರಾಯರು ಅದನ್ನ ಯಾಗದ ಬೆಂಕಿಗೆ ಹಾಕಿದ್ರು!","The happy king gave a pearl necklace. Rayaru put it into the yaga fire!"),
 (22.0,24.4,"ಹಾರ ಇನ್ನೂ ಹೊಳೀತಿತ್ತಂತೆ!","The necklace shone even brighter!"),
 (26.0,30.5,"ಕಥೆ ಇಷ್ಟ ಆದ್ರೆ ಲೈಕ್, ಶೇರ್, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!","If you liked the story, like, share and subscribe!")],
4:[(0.3,2.6,"ಅಜ್ಜಿ, ಇನ್ನೊಂದು ಕಥೆ ಹೇಳಿ!","Ajji, tell me one more story!"),
 (3.5,7.7,"ಒಂದು ಸಲ ರಾಯರು ಒಬ್ಬ ಭಕ್ತರ ಮನೆಗೆ ಊಟಕ್ಕೆ ಬಂದಿದ್ರು.","Once, Rayaru came to a devotee's house for a meal."),
 (10.7,14.8,"ಆ ಮನೆ ಮಗು ಸೀಕರಣೆ ಪಾತ್ರೆಗೆ ಬಿದ್ದು, ಉಸಿರು ನಿಂತೋಯ್ತು.","The child of that house fell into the seekarane vessel and stopped breathing."),
 (15.0,17.0,"ಅಯ್ಯೋ! ಆಮೇಲೆ?","Oh no! Then what?"),
 (17.3,20.3,"ರಾಯರು ಕಮಂಡಲದ ನೀರು ಚಿಮುಕಿಸಿದರು.","Rayaru sprinkled water from his kamandala."),
 (23.3,26.0,"ಮಗು ಎದ್ದು, ಅಮ್ಮನ ಹತ್ರ ಓಡಿತಂತೆ!","The child got up and ran to its mother!"),
 (26.3,29.7,"ಕಥೆ ಇಷ್ಟ ಆದ್ರೆ ಲೈಕ್, ಶೇರ್, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!","If you liked the story, like, share and subscribe!")],
5:[(0.3,2.8,"ಅಜ್ಜಿ, ಬೃಂದಾವನ ಯಾವ ಕಲ್ಲು?","Ajji, what stone is the Brindavana made of?"),
 (3.3,7.9,"ರಾಯರ ಬೃಂದಾವನದ ಕಲ್ಲು, ಮಾಧವರಂ ಅನ್ನೋ ಊರಿಂದ ತಂದಿದ್ದು.","The stone of Rayaru's Brindavana was brought from a village called Madhavaram."),
 (11.0,14.8,"ಶ್ರೀರಾಮ ಕೂತಿದ್ದ ಕಲ್ಲು ಅದು ಅಂತ, ರಾಯರೇ ಹೇಳಿದ್ರಂತೆ.","Rayaru himself said Sri Rama had sat on that stone."),
 (15.0,17.0,"ರಾಮ ಕೂತಿದ್ದ ಕಲ್ಲಾ!","The stone Rama sat on!"),
 (17.5,21.4,"ಬಾ ಪಾರ್ಥಾ, ಓಂ ಶ್ರೀ ರಾಘವೇಂದ್ರಾಯ ನಮಃ ಅನ್ನು.","Come Partha, say Om Sri Raghavendraya Namaha."),
 (22.3,25.0,"ಓಂ ಶ್ರೀ ರಾಘವೇಂದ್ರಾಯ ನಮಃ.","Om Sri Raghavendraya Namaha."),
 (25.5,29.7,"ಕಥೆ ಇಷ್ಟ ಆದ್ರೆ ಲೈಕ್, ಶೇರ್, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!","If you liked the story, like, share and subscribe!")]}
def ts(t): h=int(t//3600); m=int(t%3600//60); s=t%60; return f"{h:02}:{m:02}:{int(s):02},{int(round((s%1)*1000)):03}"
for n,cues in C.items():
    for tag,f in (("kn",lambda k,e:k),("en",lambda k,e:e),("kn-en",lambda k,e:k+"\n"+e)):
        with open(f"gowris-kitchen-rayara-kathe-{n}-subtitles-{tag}.srt","w") as o:
            for i,(a,b,k,e) in enumerate(cues,1): o.write(f"{i}\n{ts(a)} --> {ts(b)}\n{f(k,e)}\n\n")
print("ok")
