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
 (0,0.0,3.49,"ಪಾರ್ಥಾ: ಅಜ್ಜಿ, ಹೊಟ್ಟೆ ಹಸಿತಾ ಇದೆ. ತಿಂಡಿಗೆ ಏನು ಮಾಡ್ತಿದ್ದೀರಾ?","Partha: Ajji, I'm hungry. What are you making for breakfast?"),
 (0,3.94,9.2,"ಪಾರ್ಥಾ: ಏನಾದ್ರೂ ಸ್ಪೆಷಲ್ ಮಾಡ್ಕೊಡ್ತೀರಾ? ಇದು ಅವರೆಕಾಳು ಸೀಸನ್ ಅಲ್ವಾ, ಅವರೆಕಾಳಲ್ಲಿ ಏನಾದ್ರೂ ಮಾಡ್ಕೊಡಿ!","Partha: Will you make something special? It's avarekalu season, make something with avarekalu!"),
 (0,10.12,13.3,"ಅಜ್ಜಿ: ಸರಿ ಆಯ್ತು ಬಾ ಪಾರ್ಥಾ, ಅವರೆಕಾಳು ಉಪ್ಪಿಟ್ಟು ಮಾಡೋಣ!","Ajji: Alright, come Partha, let's make avarekalu uppittu!"),
 (1,0.34,2.73,"ಪಾರ್ಥಾ: ಸರಿ ಅಜ್ಜಿ, ನಾನೇನು ಮಾಡ್ಕೊಡ್ಲಿ?","Partha: Okay Ajji, what shall I do?"),
 (1,3.16,9.17,"ಅಜ್ಜಿ: ಅವರೆಕಾಳು ಹಿತಕಿಕೊಡು, ಈರುಳ್ಳಿನೂ ಕಟ್ ಮಾಡ್ಕೊಡು ಪಾರ್ಥಾ. ಅಷ್ಟರಲ್ಲಿ ನಾನು ರವೆ ಹುರ್ಕೋತೀನಿ.","Ajji: Peel the avarekalu and cut the onions, Partha. Meanwhile I'll roast the rava."),
 (1,9.56,10.6,"ಪಾರ್ಥಾ: ಸರಿ ಅಜ್ಜಿ!","Partha: Okay, Ajji!"),
 (2,0.96,4.12,"ಅಜ್ಜಿ: ಮೊದಲು ರವೆ ಘಮ ಬರೋವರೆಗೂ ಹುರಿಯಬೇಕು.","Ajji: First, roast the rava till it smells nice."),
 (2,6.67,9.31,"ಅಜ್ಜಿ: ಹಿತಕಿದ ಅವರೆ ಸ್ವಲ್ಪ ಬೇಯಿಸ್ತೀನಿ.","Ajji: I'll cook the peeled avare a little."),
 (3,0.3,3.74,"ಅಜ್ಜಿ: ಸಾಸಿವೆ, ಉದ್ದಿನಬೇಳೆ, ಕಡಲೆಬೇಳೆ ಹಾಕ್ತೀನಿ.","Ajji: I'll add mustard seeds, urad dal and chana dal."),
 (3,6.5,8.9,"ಪಾರ್ಥಾ: ಚಟ ಚಟ ಅಂತಿದೆ ಅಜ್ಜಿ!","Partha: It's crackling, Ajji!"),
 (4,0.1,4.35,"ಅಜ್ಜಿ: ಮೆಣಸಿನಕಾಯಿ, ಕರಿಬೇವು, ಈರುಳ್ಳಿ ಬಾಡಿಸ್ತೀನಿ.","Ajji: I'll saute green chilli, curry leaves and onion."),
 (5,0.1,4.0,"ಅಜ್ಜಿ: ಬೆಂದ ಅವರೆ, ನೀರು, ಉಪ್ಪು ಹಾಕಿ ಕುದಿಸ್ತೀನಿ.","Ajji: I'll add the cooked avare, water and salt, and boil."),
 (5,4.5,7.54,"ಅಜ್ಜಿ: ರವೆ ಹಾಕಿ, ಗಂಟಾಗದಂಗೆ ತಿರುವಬೇಕು.","Ajji: Add the rava and stir so there are no lumps."),
 (5,8.77,10.5,"ಪಾರ್ಥಾ: ನಾನು ತಿರುವಲಾ ಅಜ್ಜಿ?","Partha: Can I stir, Ajji?"),
 (5,10.87,13.0,"ಅಜ್ಜಿ: ಬಿಸಿ ಇದೆ, ದೂರ ನಿಲ್ಲು ಮರಿ!","Ajji: It's hot, stand back, dear!"),
 (6,6.5,10.36,"ಅಜ್ಜಿ: ಕಾಯಿತುರಿ, ಕೊತ್ತಂಬರಿ ಹಾಕಿದ್ರೆ ರೆಡಿ!","Ajji: Add grated coconut and coriander, and it's ready!"),
 (7,4.2,7.2,"ಪಾರ್ಥಾ: ಅಜ್ಜಿ, ಇನ್ನೂ ಸ್ವಲ್ಪ ಕೊಡಿ!","Partha: Ajji, give me a little more!"),
 (8,0.1,3.6,"ಅಜ್ಜಿ: ಅವರೆ ಸೀಸನ್‌ನಲ್ಲಿ ಇದೇ ಬೆಸ್ಟ್ ತಿಂಡಿ!","Ajji: In avare season, this is the best breakfast!"),
 (8,4.36,11.1,"ಪಾರ್ಥಾ: ನಿಮಗೂ ಅವರೆ ಉಪ್ಪಿಟ್ಟು ಇಷ್ಟ ಆದ್ರೆ ಲೈಕ್ ಮಾಡಿ, ಶೇರ್ ಮಾಡಿ, ಸಬ್ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!","Partha: If you like avare uppittu too, like, share and subscribe!"),
]
def ts(t):
    t=max(0,t); ms=int(round(t*1000)); h,ms=divmod(ms,3600000); mi,ms=divmod(ms,60000); s,ms=divmod(ms,1000)
    return f"{h:02d}:{mi:02d}:{s:02d},{ms:03d}"
cues = sorted([(m(p,a), m(p,b), kn, en) for p,a,b,kn,en in L])
for i in range(len(cues)-1):  # no overlaps
    if cues[i][1] > cues[i+1][0]-0.05: cues[i] = (cues[i][0], cues[i+1][0]-0.05, cues[i][2], cues[i][3])
base = "gowris-kitchen-avare-uppittu-subtitles"
for suf, f in [("kn", lambda k,e: k), ("en", lambda k,e: e), ("kn-en", lambda k,e: k+"\n"+e)]:
    with open(f"{base}-{suf}.srt","w",encoding="utf-8") as fh:
        for i,(a,b,k,e) in enumerate(cues,1): fh.write(f"{i}\n{ts(a)} --> {ts(b)}\n{f(k,e)}\n\n")
print(len(cues), "cues; last ends", ts(cues[-1][1]))
