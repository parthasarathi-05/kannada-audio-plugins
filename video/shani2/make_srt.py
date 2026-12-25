O=[0,14.79,29.58,44.37]
L=[(0,0.1,2.4,"ವಿಕ್ರಮಾದಿತ್ಯನ ಕಥೆ ಹೇಳಜ್ಜಿ!","Tell me Vikramaditya's story, Ajji!"),
(0,2.6,7.4,"ಉಜ್ಜಯಿನಿ ಅನ್ನೋ ಊರಲ್ಲಿ ವಿಕ್ರಮಾದಿತ್ಯ ಅನ್ನೋ ದೊಡ್ಡ ರಾಜ ಇದ್ದ.","In a town called Ujjain lived a great king named Vikramaditya."),
(0,10.1,14.9,"ಒಂದಿನ ನವಗ್ರಹಗಳು, ನಮ್ಮಲ್ಲಿ ಯಾರು ದೊಡ್ಡೋರು ಅಂತ ಅವನನ್ನ ಕೇಳಿದ್ವು.","One day the nine planets asked him which of them was the greatest."),
(1,2.6,8.3,"ರಾಜ ಒಂಬತ್ತು ಲೋಹದ ಆಸನ ಇಟ್ಟ. ಶನಿಗೆ ಕೊನೇಲಿ ಕಬ್ಬಿಣದ ಆಸನ ಸಿಕ್ತು.","The king set out nine seats of different metals. Shani got the last one, made of iron."),
(1,8.6,10.5,"ಅಯ್ಯೋ! ಆಮೇಲೆ?","Oh no! Then what?"),
(1,10.6,14.9,"ಶನಿಗೆ ಸಿಟ್ಟು ಬಂತು. ರಾಜನಿಗೆ ಏಳೂವರೆ ವರ್ಷ ಕಷ್ಟ ಶುರು!","Shani got angry. Seven and a half years of trouble began for the king!"),
(2,0.1,4.7,"ಒಂದಿನ ಒಬ್ಬ ವ್ಯಾಪಾರಿ ರಾಜನಿಗೆ ಚೆಂದದ ಬಿಳಿ ಕುದುರೆ ತಂದ.","One day a trader brought the king a beautiful white horse."),
(2,7.7,12.3,"ಆ ಕುದುರೆ ರಾಜನ್ನ ಹೊತ್ಕೊಂಡು ದೂರದ ಕಾಡಿಗೆ ಹಾರಿ ಹೋಯ್ತು.","The horse carried the king off to a faraway forest."),
(2,12.5,14.9,"ಅಯ್ಯೋ, ಪಾಪ ರಾಜ!","Oh, poor king!"),
(3,2.6,7.4,"ಬೇರೆ ಊರಲ್ಲಿ, ಗೋಡೆ ಮೇಲಿದ್ದ ಹಂಸದ ಚಿತ್ರ ಮುತ್ತಿನ ಹಾರ ನುಂಗ್ತು!","In another town, a swan painted on the wall swallowed a pearl necklace!"),
(3,7.6,10.9,"ರಾಜನ್ನ ಕಳ್ಳ ಅಂದ್ರು! ಮುಂದೇನಾಯ್ತು? ಮುಂದಿನ ಶನಿವಾರ.","They called the king a thief! What happened next? Next Saturday."),
(3,11.0,14.75,"ಮುಂದಿನ ಕಥೆಗೆ ಲೈಕ್, ಶೇರ್, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!","Like, share and subscribe for the next story!")]
def ts(t):ms=round(t*1000);return f"00:{ms//60000:02}:{ms//1000%60:02},{ms%1000:03}"
for suf,f in [('kn',lambda k,e:k),('en',lambda k,e:e),('kn-en',lambda k,e:k+'\n'+e)]:
    open(f'gowris-kitchen-shani-part2.{suf}.srt','w').write('\n\n'.join(f"{i+1}\n{ts(O[p]+a)} --> {ts(O[p]+b)}\n{f(k,e)}" for i,(p,a,b,k,e) in enumerate(L))+'\n')
