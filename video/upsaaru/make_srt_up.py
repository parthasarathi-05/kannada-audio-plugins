L=[(0.25,2.4,"ಅಜ್ಜಿ, ಇವತ್ತು ಏನಡುಗೆ?","Ajji, what are you cooking today?"),
(2.75,6.7,"ಮಂಡ್ಯ ಸ್ಪೆಷಲ್, ಬೇಳೆ ನುಗ್ಗೆಸೊಪ್ಪಿನ ಉಪ್ಸಾರು!","Mandya special – toor dal and drumstick leaf upsaaru!"),
(7.25,9.6,"ನಾನು ಸೊಪ್ಪು ಬಿಡಿಸ್ತೀನಿ ಅಜ್ಜಿ!","I'll pluck the leaves, Ajji!"),
(9.7,13.85,"ನುಗ್ಗೆಸೊಪ್ಪು, ಬೇಳೆ ನೀರಲ್ಲಿ ಹಾಕಿ ಬೇಯಿಸ್ಬೇಕು.","Boil the drumstick leaves and dal in water."),
(14.9,18.7,"ಜೊತೆಗೆ ನಾಲ್ಕು ಹಸಿಮೆಣಸಿನಕಾಯಿ ಹಾಕ್ಬೇಕು.","Add four green chillies along with it."),
(21.4,25.2,"ಬೆಂದ್ಮೇಲೆ ಮೆಣಸಿನಕಾಯಿ ತೆಗ್ದು ಆರೋಕೆ ಇಡ್ಬೇಕು.","Once cooked, take out the chillies and let them cool."),
(25.25,28.6,"ಬೆಂದ ಮೇಲೆ ನೀರು ಬೇರೆ ಬಸೀಬೇಕು. ಅದೇ ಉಪ್ಸಾರಿನ ಕಟ್ಟು.","Drain the water separately. That's the upsaaru base."),
(30.7,36.2,"ಆರಿದ ಮೆಣಸಿನಕಾಯಿಗೆ ಬೆಳ್ಳುಳ್ಳಿ, ಸ್ವಲ್ಪ ಮೆಣಸು, ಜೀರಿಗೆ ಹಾಕಿ ಒಳಕಲ್ಲಲ್ಲಿ ಅರೀಬೇಕು.","Grind the cooled chillies with garlic, a little pepper and cumin on the stone."),
(38.4,40.7,"ಈ ಖಾರನ ಬೌಲಲ್ಲಿ ಹಾಕ್ಕೋಬೇಕು.","Put this khara in a bowl."),
(42.15,45.4,"ಕಲ್ಲು ತೊಳೆದ ನೀರು ಕಟ್ಟಿಗೆ ಹಾಕಿದ್ರೆ ರುಚಿ ಜಾಸ್ತಿ!","Add the stone-rinsing water to the kattu – more taste!"),
(45.5,49.3,"ಈಗ ಸೊಪ್ಪು ಬೇಳೆಗೆ ಒಗ್ಗರಣೆ. ಮೊದ್ಲು ಈರುಳ್ಳಿ ಹೆಚ್ಕೋಬೇಕು.","Now temper the leaves and dal. First chop the onion."),
(49.45,55.2,"ಎಣ್ಣೆ ಕಾಯ್ಸಿ, ಸಾಸಿವೆ, ಕರಿಬೇವು, ಒಂದು ಮೆಣಸಿನಕಾಯಿ, ಈರುಳ್ಳಿ ಹಾಕಿ ಬಾಡಿಸ್ಬೇಕು.","Heat oil, add mustard, curry leaves, one chilli and onion, and sauté."),
(56.95,60.0,"ಆಮೇಲೆ ಸೊಪ್ಪು ಬೇಳೆ ಹಾಕಿದ್ರೆ ಉಪ್ಸಾರು ರೆಡಿ!","Then add the leaves and dal – upsaaru is ready!"),
(60.3,64.0,"ಬಿಸಿ ಮುದ್ದೆ ರೆಡಿ. ಬಾ ಪಾರ್ಥಾ, ಊಟ ಮಾಡು.","Hot mudde is ready. Come Partha, eat."),
(72.5,77.6,"ಸೂಪರ್ ಅಜ್ಜಿ! ಮುದ್ದೆ ಉಪ್ಸಾರು ಇಷ್ಟ ಆದ್ರೆ ಲೈಕ್, ಶೇರ್, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!","Super, Ajji! If you liked mudde upsaaru, like, share and subscribe!")]
def ts(t):
    ms=int(round(t*1000));return f"{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}"
P="gowris-kitchen-mudde-upsaaru"
for sfx,f in [("kn",lambda k,e:k),("en",lambda k,e:e),("kn-en",lambda k,e:k+"\n"+e)]:
    open(f"{P}.{sfx}.srt","w").write("\n".join(f"{i}\n{ts(a)} --> {ts(b)}\n{f(k,e)}\n" for i,(a,b,k,e) in enumerate(L,1)))
