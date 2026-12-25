O=[0,14.79,29.58,44.37]
L=[(0,0.2,2.5,"ಅಜ್ಜಿ, ದತ್ತ ಜಯಂತಿ ಅಂದ್ರೆ ಏನು?","Ajji, what is Datta Jayanti?"),
(0,2.7,8.6,"ಮಾರ್ಗಶಿರ ಹುಣ್ಣಿಮೆ, ದತ್ತಾತ್ರೇಯರು ಹುಟ್ಟಿದ ದಿನ. ಈ ಸಲ ಡಿಸೆಂಬರ್ ಇಪ್ಪತ್ಮೂರು.","Margashira full moon, the day Dattatreya was born. This year, 23 December."),
(0,11.4,14.9,"ಅವರು ಅತ್ರಿ ಮಹರ್ಷಿ, ಅನಸೂಯಾದೇವಿಯ ಮಗ.","He is the son of Sage Atri and Anasuya Devi."),
(1,0.2,5.1,"ಅನಸೂಯಾ ತುಂಬಾ ಒಳ್ಳೆಯವಳು. ಅವಳನ್ನ ಪರೀಕ್ಷೆ ಮಾಡೋಕೆ ತ್ರಿಮೂರ್ತಿಗಳು ಬಂದ್ರು.","Anasuya was very good. The Trimurti came to test her."),
(1,7.3,9.2,"ಆಮೇಲೆ ಏನಾಯ್ತು?","Then what happened?"),
(1,9.4,14.9,"ಅವಳು ತನ್ನ ಶಕ್ತಿಯಿಂದ ಅವರನ್ನ ಪುಟ್ಟ ಮಕ್ಕಳನ್ನಾಗಿ ಮಾಡಿ ತೊಟ್ಟಿಲಲ್ಲಿ ತೂಗಿದಳು!","With her power she turned them into little babies and rocked them in cradles!"),
(2,2.5,4.4,"ಮೂರು ತೊಟ್ಟಿಲು!","Three cradles!"),
(2,4.5,9.6,"ಆಮೇಲೆ ಮೂವರೂ ಖುಷಿಯಾಗಿ, ಅವಳಿಗೆ ಮಗನಾಗಿ ಹುಟ್ಟಿದ್ರು. ಅವರೇ ದತ್ತಾತ್ರೇಯ.","Then, happily, all three were born as her son. He is Dattatreya."),
(2,11.9,14.9,"ಅವರ ಜೊತೆ ಒಂದು ಹಸು, ನಾಲ್ಕು ನಾಯಿ ಇರ್ತಾವೆ.","A cow and four dogs are always with him."),
(3,0.2,6.3,"ನಮ್ ಕರ್ನಾಟಕದ ಗಾಣಗಾಪುರ ದೊಡ್ಡ ದತ್ತ ಕ್ಷೇತ್ರ. ಆ ದಿನ ಗುರುಚರಿತ್ರೆ ಓದ್ತಾರೆ.","Ganagapura in our Karnataka is a great Datta shrine. On that day people read the Guru Charitra."),
(3,8.0,12.0,"ದತ್ತ ಜಯಂತಿ ಶುಭಾಶಯಗಳು! ಲೈಕ್, ಶೇರ್, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!","Happy Datta Jayanti! Like, share and subscribe!")]
def ts(t):ms=round(t*1000);return f"00:{ms//60000:02}:{ms//1000%60:02},{ms%1000:03}"
for suf,f in [('kn',lambda k,e:k),('en',lambda k,e:e),('kn-en',lambda k,e:k+'\n'+e)]:
    open(f'gowris-kitchen-datta-jayanti.{suf}.srt','w').write('\n\n'.join(f"{i+1}\n{ts(O[p]+a)} --> {ts(O[p]+b)}\n{f(k,e)}" for i,(p,a,b,k,e) in enumerate(L))+'\n')
