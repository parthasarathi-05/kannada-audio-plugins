O=[0,14.79,29.58,44.37]
L=[(0,0.2,2.9,"ಅಜ್ಜಿ, ಏಕಾದಶಿ ದಿನ ಯಾಕೆ ಊಟ ಮಾಡಲ್ಲ?","Ajji, why don't we eat on Ekadashi?"),
(0,3.2,8.4,"ಅದು ವಿಷ್ಣುವಿಗೆ ಇಷ್ಟವಾದ ದಿನ ಮರಿ. ಹದಿನೈದು ದಿನಕ್ಕೊಮ್ಮೆ ಬರುತ್ತೆ.","It's a day dear to Vishnu, dear. It comes once every fifteen days."),
(0,11.2,14.8,"ಹೊಟ್ಟೆಗೂ ಒಂದು ದಿನ ರಜೆ ಕೊಡೋಕೆ ಹಿರಿಯರು ಮಾಡಿದ ಪದ್ಧತಿ.","Our elders made this custom to give the stomach a day off too."),
(1,2.7,7.4,"ದಶಮಿ ರಾತ್ರಿ ಹಗುರ ಊಟ. ಏಕಾದಶಿ ದಿನ ಹಣ್ಣು, ಹಾಲು, ಮಜ್ಜಿಗೆ.","A light meal on Dashami night. On Ekadashi: fruit, milk, buttermilk."),
(1,7.7,9.9,"ನೀರು ಕುಡೀಬಹುದಾ ಅಜ್ಜಿ?","Can we drink water, Ajji?"),
(1,10.2,14.8,"ಕುಡೀಬೇಕು ಮರಿ! ದ್ವಾದಶಿ ಬೆಳಿಗ್ಗೆ ಬೇಗ ಪಾರಣೆ ಮಾಡಿ ಉಪವಾಸ ಮುಗಿಸ್ತೀವಿ.","You must, dear! On Dwadashi morning we break the fast early with parane."),
(2,0.2,2.9,"ಇದಕ್ಕೆ ವಿಜ್ಞಾನದ ಕಾರಣ ಇದೆಯಾ?","Is there a scientific reason for this?"),
(2,3.2,7.9,"ಆಗಾಗ ಉಪವಾಸ ಮಾಡಿದ್ರೆ ಹೊಟ್ಟೆಗೆ ವಿಶ್ರಾಂತಿ, ಸಕ್ಕರೆ ಹಿಡಿತಕ್ಕೆ ಒಳ್ಳೇದು ಅಂತಾರೆ.","They say fasting now and then rests the stomach and is good for blood sugar control."),
(2,10.6,14.8,"ದೇಹ ಒಳಗೆ ಸ್ವಚ್ಛ ಆಗುತ್ತೆ ಅಂತ ವಿಜ್ಞಾನಿಗಳು ಅಧ್ಯಯನ ಮಾಡ್ತಿದ್ದಾರೆ.","Scientists are studying how the body cleans itself inside."),
(3,0.2,4.9,"ಮಕ್ಕಳು, ಸಕ್ಕರೆ ಕಾಯಿಲೆ ಇರೋರು, ಗರ್ಭಿಣಿಯರು ಉಪವಾಸ ಮಾಡ್ಬೇಡಿ. ಡಾಕ್ಟರ್ ಕೇಳಿ.","Children, diabetics and pregnant women shouldn't fast. Ask your doctor."),
(3,9.2,14.6,"ವೈಕುಂಠ ಏಕಾದಶಿ ಶುಭಾಶಯಗಳು! ಲೈಕ್, ಶೇರ್, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!","Happy Vaikuntha Ekadashi! Like, share and subscribe!")]
def ts(t):ms=round(t*1000);return f"00:{ms//60000:02}:{ms//1000%60:02},{ms%1000:03}"
for suf,f in [('kn',lambda k,e:k),('en',lambda k,e:e),('kn-en',lambda k,e:k+'\n'+e)]:
    open(f'gowris-kitchen-ekadashi-upavasa.{suf}.srt','w').write('\n\n'.join(f"{i+1}\n{ts(O[p]+a)} --> {ts(O[p]+b)}\n{f(k,e)}" for i,(p,a,b,k,e) in enumerate(L))+'\n')
