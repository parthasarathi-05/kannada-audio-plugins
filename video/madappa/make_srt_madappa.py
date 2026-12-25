import json, subprocess
c = json.load(open("edit.json")); X = 0.25
def dur(f): return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout)
names = [f"{i}_{p[0]}" for i, p in enumerate(c["parts"])]
D = [dur(f"tight/{n}.mp4") for n in names]
off = [0.0]
for d in D[:-1]: off.append(off[-1] + d - X)
P = {i: (i, p[1], p[2]) for i, p in enumerate(c["parts"])}
def m(part, t):
    i, segs, sp = P[part]; acc = 0; best = None
    for a, b in segs:
        d = 0 if a <= t <= b else min(abs(t-a), abs(t-b))
        pos = off[i] + acc + (min(max(t, a), b) - a) / sp
        if best is None or d < best[0]: best = (d, pos)
        acc += (b - a) / sp
    return best[1]
L = [
 (0,2.19,6.8,"ಪಾರ್ಥಾ: ಅಜ್ಜಿ, ಯಾಕೆ ಇವತ್ತು ಇಷ್ಟೊಂದು ದೀಪ ಹಚ್ತಾ ಇದ್ದೀರಾ?","Partha: Ajji, why are you lighting so many lamps today?"),
 (0,7.01,11.36,"ಅಜ್ಜಿ: ಇವತ್ತು ಕಡೇ ಕಾರ್ತಿಕ ಸೋಮವಾರ, ನಾಳೆ ಕಾರ್ತಿಕ ಅಮಾವಾಸ್ಯೆ.","Ajji: Today is the last Karthika Monday; tomorrow is Karthika Amavasya."),
 (0,11.58,16.6,"ಅಜ್ಜಿ: ಇಡೀ ಕಾರ್ತಿಕ ಮಾಸ ದೀಪ ಹಚ್ಚಿ, ಅಮಾವಾಸ್ಯೆಗೆ ಹಿರಿಯರನ್ನು ನೆನೆಯುತ್ತೀನಿ.","Ajji: I light lamps all Karthika month, and on Amavasya I remember our elders."),
 (1,0.33,5.4,"ಅಜ್ಜಿ: ಕಡೇ ಕಾರ್ತಿಕ ಲಕ್ಷಾಂತರ ಜನ ಮಲೆ ಮಹದೇಶ್ವರ ಬೆಟ್ಟಕ್ಕೆ ಹೋಗುತ್ತಾರೆ.","Ajji: For Kade Karthika, lakhs of people go to Male Mahadeshwara Hills."),
 (1,7.97,12.17,"ಪಾರ್ಥಾ: ಮಾದಪ್ಪ ಯಾರು ಅಜ್ಜಿ? ಬೆಟ್ಟದಲ್ಲಿ ಯಾಕಿದ್ದಾರೆ?","Partha: Who is Madappa, Ajji? Why is he on the hill?"),
 (1,12.57,15.87,"ಅಜ್ಜಿ: ಕೂತ್ಕೋ ಪಾರ್ಥಾ, ಮೊದಲಿಂದ ಹೇಳ್ತೀನಿ.","Ajji: Sit down, Partha, I'll tell you from the beginning."),
 (2,0.1,4.5,"ಅಜ್ಜಿ: ಬಹಳ ಹಿಂದೆ ಉತ್ತರಾಜಮ್ಮ ಅನ್ನೋ ತಾಯಿಗೆ ಒಂದು ದಿವ್ಯ ಮಗು ಹುಟ್ಟಿತು.","Ajji: Long ago, a divine baby was born to a mother named Uttarajamma."),
 (2,8.4,12.15,"ಅಜ್ಜಿ: ಆ ಮಗುನೇ ನಮ್ಮ ಮಾದಪ್ಪ, ಶಿವನ ಅವತಾರ.","Ajji: That baby is our Madappa, an incarnation of Shiva."),
 (2,13.11,15.32,"ಪಾರ್ಥಾ: ಮಾದಪ್ಪನೂ ಮಗು ಆಗಿದ್ರಾ ಅಜ್ಜಿ?","Partha: Madappa was a baby too, Ajji?"),
 (3,0.1,4.0,"ಅಜ್ಜಿ: ಹೌದು, ಚಿಕ್ಕ ವಯಸ್ಸಲ್ಲೇ ಮಾದಪ್ಪ ಸುತ್ತೂರು ಮತ್ತು ಕುಂದೂರು ಮಠಕ್ಕೆ ಹೋದರು.","Ajji: Yes! As a child, Madappa went to the Suttur and Kunduru mathas."),
 (3,7.15,10.35,"ಅಜ್ಜಿ: ಅಲ್ಲಿ ರಾಗಿ ಬೀಸ್ತಾ, ದನ ಕಾಯ್ತಾ, ಪವಾಡ ಮಾಡ್ತಾ ಇದ್ರು.","Ajji: There he ground ragi, herded cattle and worked miracles."),
 (3,12.4,14.95,"ಪಾರ್ಥಾ: ರಾಗಿ ಬೀಸ್ತಿದ್ರಾ? ನಮ್ಮ ಥರಾನೇ!","Partha: He ground ragi? Just like us!"),
 (4,0.1,4.4,"ಅಜ್ಜಿ: ಆಗ ಕಾಡಲ್ಲಿ ಶ್ರವಣ ಅನ್ನೋ ದುಷ್ಟರಾಜ ಋಷಿಗಳನ್ನೆಲ್ಲ ಸೆರೆ ಮಾಡಿದ್ದನಂತೆ.","Ajji: Then, in the forest, a wicked king named Shravana had captured the sages."),
 (4,7.16,8.9,"ಪಾರ್ಥಾ: ಅಯ್ಯೋ! ಆಮೇಲೆ?","Partha: Oh no! Then what?"),
 (4,11.4,14.95,"ಅಜ್ಜಿ: ಮಾದಪ್ಪ ಹೋಗಿ ಅವನ ಮಾಯೆ ಮುರಿದು, ಋಷಿಗಳನ್ನು ಬಿಡಿಸಿದ್ರಂತೆ.","Ajji: Madappa went, broke his magic and set the sages free, they say."),
 (5,0.1,4.35,"ಅಜ್ಜಿ: ಆಮೇಲೆ ಏಳು ಮಲೆಗಳ ಮಧ್ಯ ದಟ್ಟ ಕಾಡಲ್ಲಿ ನೆಲೆಸಿದ್ರು.","Ajji: After that, he settled in the dense forest among the seven hills."),
 (5,7.2,10.05,"ಪಾರ್ಥಾ: ಹುಲಿ ಮೇಲೆ?! ಅದಕ್ಕೆ ಅದು ಮಾದಪ್ಪನ ಬೆಟ್ಟನಾ?","Partha: On a tiger?! Is that why it's Madappa's hill?"),
 (5,10.58,15.8,"ಅಜ್ಜಿ: ಹೌದು, ಹುಲಿಯೇ ಅವರ ವಾಹನ. ಅದಕ್ಕೆ ಅದು ಮಲೆ ಮಹದೇಶ್ವರ ಬೆಟ್ಟ.","Ajji: Yes! The tiger itself is his vahana. That's why it's Male Mahadeshwara Betta!"),
 (6,0.2,4.25,"ಅಜ್ಜಿ: ಕಾಡಿನ ಜನರ ದನ ಕರುಗಳನ್ನು ಕಾಯಿಲೆಯಿಂದ ಕಾಪಾಡಿದರು.","Ajji: He protected the forest people's cattle and calves from illness."),
 (6,7.35,12.6,"ಅಜ್ಜಿ: ಕಡೇ ಕಾರ್ತಿಕ ಸೋಮವಾರ ಸಂಜೆ ಬೆಟ್ಟದಲ್ಲಿ ಮಹಾಜ್ಯೋತಿ ದರ್ಶನ ಆಗುತ್ತೆ.","Ajji: On the evening of the last Karthika Monday, there's Maha Jyothi darshana on the hill."),
 (6,14.96,16.88,"ಪಾರ್ಥಾ: ಉಘೇ ಉಘೇ ಮಾದಪ್ಪ!","Partha: Ughe Ughe Madappa!"),
 (7,0.0,3.3,"ಪಾರ್ಥಾ: ಅಜ್ಜಿ, ನಾವೂ ಒಂದು ದಿನ ಬೆಟ್ಟಕ್ಕೆ ಹೋಗೋಣ!","Partha: Ajji, let's also go to the hill one day!"),
 (7,3.69,7.8,"ಅಜ್ಜಿ: ಖಂಡಿತ ಹೋಗೋಣ ಬಾ. ಈಗ ತುಳಸಿ ಹತ್ರ ದೀಪ ಹಚ್ಚೋಣ.","Ajji: Surely we'll go. Come, let's light a lamp by the tulasi now."),
 (7,9.75,14.9,"ಪಾರ್ಥಾ: ಮಾದಪ್ಪನ ಕಥೆ ಇಷ್ಟ ಆದ್ರೆ ಲೈಕ್ ಮಾಡಿ, ಶೇರ್ ಮಾಡಿ, ಸಬ್ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!","Partha: If you liked Madappa's story, like, share and subscribe!"),
]
def ts(t):
    t=max(0,t); ms=int(round(t*1000)); h,ms=divmod(ms,3600000); mi,ms=divmod(ms,60000); s,ms=divmod(ms,1000)
    return f"{h:02d}:{mi:02d}:{s:02d},{ms:03d}"
import json as _j
_C=list(_j.load(open("cues_v3.json")).values())
assert len(_C)==len(L)
L=[(c[0],c[1],c[2],x[3],x[4]) for c,x in zip(_C,L)]
cues = sorted([(m(p,a), m(p,b), kn, en) for p,a,b,kn,en in L])
for i in range(len(cues)-1):  # no overlaps
    if cues[i][1] > cues[i+1][0]-0.05: cues[i] = (cues[i][0], cues[i+1][0]-0.05, cues[i][2], cues[i][3])
base = "gowris-kitchen-madappa-kathe-subtitles"
for suf, f in [("kn", lambda k,e: k), ("en", lambda k,e: e), ("kn-en", lambda k,e: k+"\n"+e)]:
    with open(f"{base}-{suf}.srt","w",encoding="utf-8") as fh:
        for i,(a,b,k,e) in enumerate(cues,1): fh.write(f"{i}\n{ts(a)} --> {ts(b)}\n{f(k,e)}\n\n")
print(len(cues), "cues; last ends", ts(cues[-1][1]))
