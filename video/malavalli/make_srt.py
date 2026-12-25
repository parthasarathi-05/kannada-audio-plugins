O=[0,14.79,25.04,39.83]
L=[(0,0.2,4.4,"ಅಜ್ಜಿ, ಮಂಡ್ಯ ಜಿಲ್ಲೇಲಿ ಎಷ್ಟು ತಾಲೂಕು ಇದೆ?","Ajji, how many taluks are in Mandya district?"),
(0,4.6,10.4,"ಏಳು ತಾಲೂಕು ಕಣಪ್ಪ! ಆದ್ರೆ ನಮ್ಮ ಮಳವಳ್ಳಿ ಸ್ಪೆಷಲ್ ಕೇಳು!","Seven taluks, dear! But hear what's special about our Malavalli!"),
(0,10.6,14.7,"ಹೇಳಿ ಅಜ್ಜಿ, ಏನು ಸ್ಪೆಷಲ್?","Tell me Ajji, what's special?"),
(1,0.2,4.9,"ನಮ್ಮ ಮಳವಳ್ಳಿ ತಾಲೂಕಲ್ಲೇ ಗಗನಚುಕ್ಕಿ ಜಲಪಾತ ಇದೆ!","Gaganachukki falls is right here in our Malavalli taluk!"),
(1,5.1,10.2,"ಶಿವನಸಮುದ್ರದಲ್ಲಿ ನೂರಿಪ್ಪತ್ತು ವರ್ಷದ ಹಿಂದೆನೇ ಕರೆಂಟ್ ತಯಾರಾಯ್ತು!","At Shivanasamudra, electricity was made over 120 years ago!"),
(2,0.2,4.9,"ಮುತ್ತತ್ತಿ ಕಾವೇರಿ, ಶಿಂಷಾ ಜಲಪಾತ ಎಲ್ಲಾ ನಮ್ಮ ತಾಲೂಕಲ್ಲೇ!","Muthathi on the Kaveri and Shimsha falls are all in our taluk!"),
(2,5.1,9.9,"ಟಿಪ್ಪು ಸುಲ್ತಾನ್ ಬ್ರಿಟಿಷರ ಜೊತೆ ಯುದ್ಧ ಮಾಡಿದ್ದೂ ಮಳವಳ್ಳಿಲೇ!","Tipu Sultan fought the British right here at Malavalli too!"),
(2,10.1,14.7,"ಅಜ್ಜಿ, ಮದ್ದೂರಿಗೆ ಆ ಹೆಸರು ಹೇಗೆ ಬಂತು?","Ajji, how did Maddur get its name?"),
(3,0.2,5.9,"ಹಿಂದೆ ಅಲ್ಲಿ ಮದ್ದುಗುಂಡು ಮಾಡ್ತಿದ್ರು, ಇಡ್ತಿದ್ರು ಅಂತಾರೆ. ಅದಕ್ಕೇ ಮದ್ದೂರು!","They say ammunition was once made and stored there. That's why it's Maddur!"),
(3,6.1,9.4,"ಈಗ ಮದ್ದೂರು ವಡೆಗೆ ಫೇಮಸ್!","Now it's famous for Maddur vade!"),
(3,9.6,14.8,"ನಿಮ್ಮ ಊರಿನ ಸ್ಪೆಷಲ್ ಕಾಮೆಂಟ್ ಮಾಡಿ! ಲೈಕ್, ಶೇರ್, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!","Comment your town's special! Like, share and subscribe!")]
import sys
K=float(sys.argv[1]) if len(sys.argv)>1 else 1.0
def ts(t):t/=K;ms=round(t*1000);return f"00:{ms//60000:02}:{ms//1000%60:02},{ms%1000:03}"
for suf,f in [('kn',lambda k,e:k),('en',lambda k,e:e),('kn-en',lambda k,e:k+'\n'+e)]:
    open(f'gowris-kitchen-namma-malavalli.{suf}.srt','w').write('\n\n'.join(f"{i+1}\n{ts(O[p]+a)} --> {ts(O[p]+b)}\n{f(k,e)}" for i,(p,a,b,k,e) in enumerate(L))+'\n')
