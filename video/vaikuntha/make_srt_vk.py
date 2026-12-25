O=[0,14.79,29.58,44.37]
L=[(0,0.1,2.85,"ಅಜ್ಜಿ, ವೈಕುಂಠ ಏಕಾದಶಿ ಅಂದ್ರೆ ಏನು?","Ajji, what is Vaikuntha Ekadashi?"),
(0,3.2,8.1,"ಧನುರ್ಮಾಸದಲ್ಲಿ ಬರೋ ಏಕಾದಶಿ ಮರಿ. ಈ ಸಲ ಡಿಸೆಂಬರ್ ಇಪ್ಪತ್ತಕ್ಕೆ.","It's the Ekadashi in Dhanurmasa, dear. This year it's on December 20."),
(0,10.8,14.9,"ಆ ದಿನ ವಿಷ್ಣು ದೇವಸ್ಥಾನಗಳಲ್ಲಿ ವೈಕುಂಠ ದ್ವಾರ ತೆಗೀತಾರೆ.","That day, Vishnu temples open the Vaikuntha door."),
(1,0.1,2.55,"ವೈಕುಂಠ ದ್ವಾರ ಅಂದ್ರೆ?","What's the Vaikuntha door?"),
(1,2.6,7.7,"ದೇವಸ್ಥಾನದ ಉತ್ತರ ಬಾಗಿಲು. ಇದನ್ನ ವೈಕುಂಠ ಏಕಾದಶಿಗೆ ತೆಗೀತಾರೆ.","The temple's north door. It is opened on Vaikuntha Ekadashi."),
(1,10.9,14.9,"ಆ ಬಾಗಿಲಲ್ಲಿ ಹೋದ್ರೆ ವೈಕುಂಠ ಸಿಗುತ್ತೆ ಅಂತ ನಂಬಿಕೆ.","People believe passing through it leads to Vaikuntha."),
(2,0.1,2.55,"ನಾವು ಏನು ಮಾಡ್ಬೇಕು ಅಜ್ಜಿ?","What should we do, Ajji?"),
(2,2.6,7.5,"ಬೆಳಿಗ್ಗೆ ಬೇಗ ಎದ್ದು, ಸ್ನಾನ ಮಾಡಿ, ದೇವಸ್ಥಾನಕ್ಕೆ ಹೋಗ್ಬೇಕು.","Wake up early, take a bath and go to the temple."),
(2,9.95,14.9,"ದೊಡ್ಡೋರು ಉಪವಾಸ ಮಾಡಿ, ರಾತ್ರಿ ಭಜನೆ ಮಾಡ್ತಾ ಜಾಗರಣೆ ಮಾಡ್ತಾರೆ.","Elders fast and stay awake at night singing bhajans."),
(3,0.1,2.2,"ನಾನೂ ನಿನ್ ಜೊತೆ ಬರ್ತೀನಿ ಅಜ್ಜಿ!","I'll come with you too, Ajji!"),
(3,2.5,7.9,"ಬಾ ಮರಿ, ನಮ್ ಮಂಡ್ಯ ಜಿಲ್ಲೆ ಶ್ರೀರಂಗಪಟ್ಟಣದ ರಂಗನಾಥಸ್ವಾಮಿ ದೇವಸ್ಥಾನಕ್ಕೆ ಹೋಗೋಣ.","Come, dear, let's go to the Ranganathaswamy temple in Srirangapatna, in our Mandya district."),
(3,10.1,14.75,"ವೈಕುಂಠ ಏಕಾದಶಿ ಶುಭಾಶಯಗಳು! ಲೈಕ್, ಶೇರ್, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!","Happy Vaikuntha Ekadashi! Like, share and subscribe!")]
def ts(t):ms=round(t*1000);return f"00:{ms//60000:02}:{ms//1000%60:02},{ms%1000:03}"
for suf,f in [('kn',lambda k,e:k),('en',lambda k,e:e),('kn-en',lambda k,e:k+'\n'+e)]:
    open(f'gowris-kitchen-vaikuntha-ekadashi.{suf}.srt','w').write('\n\n'.join(f"{i+1}\n{ts(O[p]+a)} --> {ts(O[p]+b)}\n{f(k,e)}" for i,(p,a,b,k,e) in enumerate(L))+'\n')
