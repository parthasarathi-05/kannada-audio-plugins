O=[0,14.79,29.58,44.37]
L=[(0,0.2,3.2,"ಅಜ್ಜಿ, ಏಕಾದಶಿ ಉಪವಾಸ ಯಾವಾಗ ಮುಗಿಯುತ್ತೆ?","Ajji, when does the Ekadashi fast end?"),
(0,3.6,8.9,"ಮಾರನೇ ದಿನ ದ್ವಾದಶಿ ಬೆಳಿಗ್ಗೆ ಬೇಗ ಊಟ ಮಾಡ್ತಾರೆ. ಅದೇ ಪಾರಣೆ.","Early next morning, on Dwadashi, we eat. That is the parane."),
(0,11.4,14.9,"ಈ ಸಲ ದ್ವಾದಶಿ ಡಿಸೆಂಬರ್ ಇಪ್ಪತ್ತೊಂದು, ಸೋಮವಾರ.","This year Dwadashi is on Monday, 21 December."),
(1,0.2,4.8,"ದ್ವಾದಶಿ ಪಾರಣೆಗೆ ಅಗಸೆ ಸೊಪ್ಪು, ನೆಲ್ಲಿಕಾಯಿ ಮಾಡೋ ಪದ್ಧತಿ ಇದೆ.","For Dwadashi parane, it is the custom to cook agathi leaves and amla."),
(1,7.5,10.0,"ನೆಲ್ಲಿಕಾಯಿ ಹುಳಿ ಅಜ್ಜಿ!","Amla is sour, Ajji!"),
(1,10.1,14.9,"ಹುಳಿ ಇದ್ರೂ, ಚಳಿಗಾಲಕ್ಕೆ ತುಂಬಾ ಒಳ್ಳೇದು ಮರಿ.","Sour, but very good in winter, dear."),
(2,0.2,5.0,"ನೆಲ್ಲಿಕಾಯಿ, ಕಾಯಿತುರಿ, ಹಸಿಮೆಣಸಿನಕಾಯಿ, ಉಪ್ಪು ಹಾಕಿ ರುಬ್ಬಬೇಕು.","Grind amla, grated coconut, green chilli and salt."),
(2,5.1,7.6,"ಕಾಯಿತುರಿ ನಾನು ಹಾಕ್ತೀನಿ!","I'll add the coconut!"),
(2,10.9,14.9,"ಸಾಸಿವೆ, ಕರಿಬೇವಿನ ಒಗ್ಗರಣೆ ಹಾಕಿದ್ರೆ ಚಟ್ನಿ ರೆಡಿ.","Add a mustard and curry-leaf tempering and the chutney is ready."),
(3,2.6,8.4,"ಅನ್ನ, ಅಗಸೆ ಸೊಪ್ಪಿನ ಪಲ್ಯ, ನೆಲ್ಲಿಕಾಯಿ ಚಟ್ನಿ. ದೇವರಿಗೆ ನೈವೇದ್ಯ ಮಾಡಿ ಊಟ.","Rice, agathi stir-fry, amla chutney. Offer it to God, then eat."),
(3,10.6,14.75,"ದ್ವಾದಶಿ ಶುಭಾಶಯಗಳು! ಲೈಕ್, ಶೇರ್, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!","Happy Dwadashi! Like, share and subscribe!")]
def ts(t):ms=round(t*1000);return f"00:{ms//60000:02}:{ms//1000%60:02},{ms%1000:03}"
for suf,f in [('kn',lambda k,e:k),('en',lambda k,e:e),('kn-en',lambda k,e:k+'\n'+e)]:
    open(f'gowris-kitchen-dwadashi.{suf}.srt','w').write('\n\n'.join(f"{i+1}\n{ts(O[p]+a)} --> {ts(O[p]+b)}\n{f(k,e)}" for i,(p,a,b,k,e) in enumerate(L))+'\n')
