L=[(0.3,3.9,"ಅಜ್ಜಿ, ಒಂದೂವರೆ ಲಕ್ಷಕ್ಕೂ ಜಾಸ್ತಿ ಜನ ನಮ್ಮ ವಿಡಿಯೋ ನೋಡಿದ್ರು!","Ajji, more than 1.5 lakh people watched our videos!"),
(4.2,8.9,"ಎಲ್ಲಾ ನಿಮ್ಮ ಪ್ರೀತಿ. ಸಾವಿರಕ್ಕೂ ಜಾಸ್ತಿ ಜನ ಜೊತೆಗಿದ್ದೀರಿ. ತುಂಬಾ ಧನ್ಯವಾದ!","It's all your love. More than 1000 of you are with us. Thank you so much!"),
(9.2,14.6,"ಹೊಸ ವರ್ಷದಲ್ಲೂ ಜೊತೆಗಿರಿ! ಲೈಕ್, ಶೇರ್, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!","Stay with us in the new year too! Like, share and subscribe!")]
def ts(t):ms=round(t*1000);return f"00:{ms//60000:02}:{ms//1000%60:02},{ms%1000:03}"
for suf,f in [('kn',lambda k,e:k),('en',lambda k,e:e),('kn-en',lambda k,e:k+'\n'+e)]:
    open(f'gowris-kitchen-2026-wrapped.{suf}.srt','w').write('\n\n'.join(f"{i+1}\n{ts(a)} --> {ts(b)}\n{f(k,e)}" for i,(a,b,k,e) in enumerate(L))+'\n')
