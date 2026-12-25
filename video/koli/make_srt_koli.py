import sys
L=[(1,0.05,3.4,"ಅಜ್ಜಿ, ಇವತ್ತು ಭಾನುವಾರ! ಬಾಡೂಟ ಏನು?","Ajji, it's Sunday today! What's the feast?"),
(1,3.6,7.4,"ನಾಟಿ ಕೋಳಿ ಸಾರು, ಬಿಸಿ ಬಿಸಿ ಮುದ್ದೆ!","Country chicken curry with hot ragi mudde!"),
(1,7.6,10.2,"ಹೈ! ನಾನೂ ಸಹಾಯ ಮಾಡ್ತೀನಿ!","Yay! I'll help too!"),
(1,10.6,14.9,"ಸರಿ ಮರಿ, ಬೆಳ್ಳುಳ್ಳಿ ಸಿಪ್ಪೆ ಬಿಡ್ಸು.","Okay dear, peel the garlic."),
(2,2.6,7.4,"ನಾಟಿ ಕೋಳಿನ ಅರಿಶಿನ, ಉಪ್ಪು ಹಾಕಿ ಚೆನ್ನಾಗಿ ತೊಳೀಬೇಕು.","Wash the country chicken well with turmeric and salt."),
(2,8.6,10.2,"ಯಾಕಜ್ಜಿ ಅರಿಶಿನ?","Why turmeric, Ajji?"),
(2,10.7,14.6,"ವಾಸನೆ ಹೋಗುತ್ತೆ, ಕೋಳಿ ಚೊಕ್ಕ ಆಗುತ್ತೆ ಮರಿ.","It removes the smell and cleans the chicken, dear."),
(3,0.1,5.9,"ಒಣಮೆಣಸಿನಕಾಯಿ, ಧನಿಯಾ, ಮೆಣಸು, ಜೀರಿಗೆ, ಚಕ್ಕೆ, ಲವಂಗ, ಗಸಗಸೆ ಹುರೀಬೇಕು.","Roast dry chillies, coriander seeds, pepper, cumin, cinnamon, cloves and poppy seeds."),
(3,8.1,12.2,"ಆಮೇಲೆ ಈರುಳ್ಳಿ, ಒಣಕೊಬ್ಬರಿ, ಬೆಳ್ಳುಳ್ಳಿ ಹುರೀಬೇಕು.","Then roast onion, dry coconut and garlic."),
(3,12.5,14.9,"ಘಮ ಘಮ ಅಂತಿದೆ ಅಜ್ಜಿ!","It smells so good, Ajji!"),
(4,0.1,2.4,"ಇಗೋ ಅಜ್ಜಿ, ಕೊತ್ತಂಬರಿ ಸೊಪ್ಪು!","Here Ajji, coriander leaves!"),
(4,2.9,7.5,"ಹುರಿದಿದ್ದನ್ನ ಕೊತ್ತಂಬರಿ ಜೊತೆ ನುಣ್ಣಗೆ ರುಬ್ಬಬೇಕು.","Grind the roasted masala smooth with the coriander."),
(4,7.6,12.6,"ಎಣ್ಣೆಗೆ ಈರುಳ್ಳಿ, ಕರಿಬೇವು, ಆಮೇಲೆ ಕೋಳಿ ಹಾಕಿ ಬಾಡಿಸ್ಬೇಕು.","Fry onion and curry leaves in oil, then add the chicken."),
(5,0.1,4.6,"ಮಸಾಲೆ, ನೀರು, ಉಪ್ಪು ಹಾಕಿ, ಕೋಳಿ ಬೇಯೋವರ್ಗೂ ಕುದಿಸ್ಬೇಕು.","Add masala, water and salt; boil till the chicken is cooked."),
(5,6.3,7.9,"ಮುದ್ದೆ ಎಲ್ಲಜ್ಜಿ?","Where's the mudde, Ajji?"),
(5,9.2,12.2,"ಮುದ್ದೆ ಆಗ್ಲೇ ರೆಡಿ ಮರಿ! ಬಿಸಿಬಿಸಿ ಬಡಿಸ್ತೀನಿ.","Mudde is already ready, dear! I'll serve it hot."),
(6,0.1,3.9,"ಬಾ ಪಾರ್ಥಾ, ಮುದ್ದೆ ಮುರ್ದು ಸಾರಲ್ಲಿ ಅದ್ದಿ ನುಂಗು.","Come Partha, break the mudde, dip it in saaru and swallow."),
(6,10.3,14.9,"ಸೂಪರ್ ಅಜ್ಜಿ! ಬಾಡೂಟ ಇಷ್ಟ ಆದ್ರೆ ಲೈಕ್, ಶೇರ್, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!","Super Ajji! If you liked the feast, like, share and subscribe!")]
off=[float(x) for x in sys.argv[1:]]
def ts(t):
    ms=int(round(t*1000));return f"{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}"
for suf,f in [("kn",lambda k,e:k),("en",lambda k,e:e),("kn-en",lambda k,e:k+"\n"+e)]:
    with open(f"gowris-kitchen-naati-koli-saaru.{suf}.srt","w") as o:
        for i,(p,a,b,k,e) in enumerate(L,1):
            o.write(f"{i}\n{ts(off[p]+a)} --> {ts(off[p]+b)}\n{f(k,e)}\n\n")
print("srt ok")
