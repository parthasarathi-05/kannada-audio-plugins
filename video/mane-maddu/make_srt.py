O=[0,14.79,29.58,44.37]
L=[(0,0.2,2.9,"ಅಜ್ಜಿ, ಗಂಟಲು ಕೆರೀತಿದೆ, ಕೆಮ್ಮು ಬರ್ತಿದೆ.","Ajji, my throat is itchy and I have a cough."),
(0,3.2,8.8,"ಚಳಿಗಾಲ ಮರಿ. ಮಲಗೋ ಮುಂಚೆ ಅಜ್ಜಿ ಮಾಡೋ ಅರಿಶಿನದ ಹಾಲು ಕುಡಿ.","It's winter, dear. Drink Ajji's turmeric milk before bed."),
(0,11.2,14.9,"ಮಾಡೋದು ತುಂಬಾ ಸುಲಭ. ನೋಡು.","It's very easy to make. Watch."),
(1,2.6,7.4,"ಒಂದು ಲೋಟ ಹಾಲಿಗೆ ಕಾಲು ಚಮಚ ಅರಿಶಿನ ಹಾಕ್ಬೇಕು.","Add a quarter spoon of turmeric to one glass of milk."),
(1,10.1,14.9,"ಎರಡು ಚಿಟಿಕೆ ಕರಿಮೆಣಸಿನ ಪುಡಿ. ಇದು ಕೆಮ್ಮಿಗೆ ಒಳ್ಳೇದು.","Two pinches of black pepper powder. It's good for a cough."),
(2,2.6,4.9,"ಸ್ವಲ್ಪ ಸಿಹಿ ಬೇಕಜ್ಜಿ!","I want it a little sweet, Ajji!"),
(2,7.6,10.8,"ಸ್ವಲ್ಪ ಬೆಲ್ಲ ಹಾಕ್ತೀನಿ, ಚೆನ್ನಾಗಿ ಕಲಸ್ತೀನಿ.","I'll add a little jaggery and stir it well."),
(2,11.2,14.9,"ಹಾಲು ಉಗುರುಬೆಚ್ಚಗಿರಲಿ, ತುಂಬಾ ಬಿಸಿ ಬೇಡ.","Keep the milk just warm, not too hot."),
(3,2.1,7.0,"ಕೆಮ್ಮು ಜಾಸ್ತಿ ದಿನ ಇದ್ರೆ, ಡಾಕ್ಟರ್ ಹತ್ರ ತೋರಿಸ್ಬೇಕು ಮರಿ.","If the cough lasts many days, show it to a doctor, dear."),
(3,9.2,14.6,"ಈ ಮದ್ದು ಸೇವ್ ಮಾಡ್ಕೊಳ್ಳಿ! ಲೈಕ್, ಶೇರ್, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!","Save this remedy! Like, share and subscribe!")]
def ts(t):ms=round(t*1000);return f"00:{ms//60000:02}:{ms//1000%60:02},{ms%1000:03}"
for suf,f in [('kn',lambda k,e:k),('en',lambda k,e:e),('kn-en',lambda k,e:k+'\n'+e)]:
    open(f'gowris-kitchen-mane-maddu.{suf}.srt','w').write('\n\n'.join(f"{i+1}\n{ts(O[p]+a)} --> {ts(O[p]+b)}\n{f(k,e)}" for i,(p,a,b,k,e) in enumerate(L))+'\n')
