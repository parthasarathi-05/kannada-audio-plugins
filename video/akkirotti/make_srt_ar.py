O=[0,14.79,29.58,44.37]
L=[(0,0.1,2.9,"ಅಜ್ಜಿ, ಹಸಿವಾಗ್ತಿದೆ! ತಿಂಡಿ ಏನು?","Ajji, I'm hungry! What's for breakfast?"),
(0,4.0,7.4,"ಇವತ್ತು ಸಬ್ಬಸಿಗೆ ಸೊಪ್ಪಿನ ಅಕ್ಕಿ ರೊಟ್ಟಿ!","Today it's dill-leaf akki rotti!"),
(0,7.7,9.8,"ಹೈ! ನಾನೂ ಮಾಡ್ತೀನಿ!","Yay! I'll help make it!"),
(0,10.6,14.9,"ಬಾ ಮರಿ, ಸೊಪ್ಪು ತೊಳೆದು ಕೊಡು.","Come, dear, wash the leaves for me."),
(1,0.1,4.5,"ಅಕ್ಕಿ ಹಿಟ್ಟಿಗೆ ಈರುಳ್ಳಿ, ಸಬ್ಬಸಿಗೆ, ಕೊತ್ತಂಬರಿ ಹಾಕ್ತೀನಿ.","I add onion, dill and coriander to the rice flour."),
(1,6.9,9.0,"ಕಾಯಿತುರಿ ನಾನು ಹಾಕ್ತೀನಿ!","I'll add the grated coconut!"),
(1,9.4,14.9,"ಮೆಣಸಿನಕಾಯಿ, ಜೀರಿಗೆ, ಉಪ್ಪು ಹಾಕಿ, ಉಗುರುಬೆಚ್ಚಗಿನ ನೀರಲ್ಲಿ ಕಲಿಸ್ತೀನಿ.","Green chilli, cumin and salt, then I mix it with lukewarm water."),
(2,0.1,2.8,"ಬಾಳೆಎಲೆ ಮೇಲೆ ತೆಳ್ಳಗೆ ತಟ್ಟಬೇಕು.","Pat it thin on a banana leaf."),
(2,4.7,6.0,"ತೂತು ಯಾಕಜ್ಜಿ?","Why the holes, Ajji?"),
(2,6.7,9.6,"ಎಣ್ಣೆ ಹಾಕೋಕೆ ಮರಿ, ಚೆನ್ನಾಗಿ ಬೇಯುತ್ತೆ.","For the oil, dear, so it cooks well."),
(2,10.4,14.2,"ಕಾವಲಿ ಮೇಲೆ ಎಣ್ಣೆ ಹಾಕಿ, ಎರಡೂ ಕಡೆ ಬೇಯಿಸ್ಬೇಕು.","On the tava with oil, cook both sides."),
(3,0.1,1.8,"ಬಿಸಿಬಿಸಿ ಅಕ್ಕಿ ರೊಟ್ಟಿ, ಕಾಯಿ ಚಟ್ನಿ ರೆಡಿ!","Hot akki rotti and coconut chutney are ready!"),
(3,10.4,14.75,"ಗರಿಗರಿ ಆಗಿದೆ ಅಜ್ಜಿ! ಇಷ್ಟ ಆದ್ರೆ ಲೈಕ್, ಶೇರ್, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!","It's so crispy, Ajji! If you liked it, like, share and subscribe!")]
def ts(t):ms=round(t*1000);return f"00:{ms//60000:02}:{ms//1000%60:02},{ms%1000:03}"
for suf,f in [('kn',lambda k,e:k),('en',lambda k,e:e),('kn-en',lambda k,e:k+'\n'+e)]:
    open(f'gowris-kitchen-akki-rotti.{suf}.srt','w').write('\n\n'.join(f"{i+1}\n{ts(O[p]+a)} --> {ts(O[p]+b)}\n{f(k,e)}" for i,(p,a,b,k,e) in enumerate(L))+'\n')
