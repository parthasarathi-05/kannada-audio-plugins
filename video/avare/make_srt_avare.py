import json, subprocess
c = json.load(open("edit.json")); X = 0.25
def dur(f): return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout)
names = [p[0] for p in c["parts"]]
D = [dur(f"tight/{n}.mp4") for n in names]
off = [0.0]
for d in D[:-1]: off.append(off[-1] + d - X)
P = {p[0]: (i, p[1], p[2]) for i, p in enumerate(c["parts"])}
def m(part, t):
    i, segs, sp = P[part]; acc = 0; best = None
    for a, b in segs:
        d = 0 if a <= t <= b else min(abs(t-a), abs(t-b))
        pos = off[i] + acc + (min(max(t, a), b) - a) / sp
        if best is None or d < best[0]: best = (d, pos)
        acc += (b - a) / sp
    return best[1]
L = [
 ("a1",1.1,2.8,"ಪಾರ್ಥಾ: ಅಜ್ಜಿ, ಇದೇನು?","Partha: Ajji, what's this?"),
 ("a1",4.28,8.15,"ಅಜ್ಜಿ: ಅವರೆಕಾಳು ಪಾರ್ಥಾ! ಇವತ್ತು ಹಿತಕಿದ ಅವರೆ ಸಾರು ಮಾಡೋಣ.","Ajji: Avarekalu, Partha! Today let's make hitakida avare saaru."),
 ("a1",8.62,11.5,"ಪಾರ್ಥಾ: ಹೈ! ನಾನೂ ಸಹಾಯ ಮಾಡ್ತೀನಿ!","Partha: Yay! I'll help too!"),
 ("a2",0.1,4.0,"ಅಜ್ಜಿ: ನೆನೆಸಿದ ಕಾಳು, ಹೀಗೆ ಒತ್ತಿ ಹಿತಕಬೇಕು.","Ajji: Soaked beans – press them like this to peel."),
 ("a2",4.1,7.5,"ಪಾರ್ಥಾ: ಅಯ್ಯೋ! ಹಾರೋಯ್ತು!","Partha: Oh no! It flew away!"),
 ("a2",7.6,10.1,"ಅಜ್ಜಿ: ಮೆತ್ತಗೆ ಒತ್ತು ಪಾರ್ಥಾ!","Ajji: Press gently, Partha!"),
 ("a2",12.9,14.8,"ಪಾರ್ಥಾ: ಬಂತು ಅಜ್ಜಿ!","Partha: Got it, Ajji!"),
 ("a3",0.1,3.6,"ಅಜ್ಜಿ: ಈರುಳ್ಳಿ, ಟೊಮೇಟೊ ಜೊತೆ ಅವರೆ ಬೇಯಿಸ್ತೀನಿ.","Ajji: I'll cook the avare with onion and tomato."),
 ("a3",6.4,11.05,"ಅಜ್ಜಿ: ಧನಿಯಾ, ಜೀರಿಗೆ, ಮೆಣಸು, ಒಣಮೆಣಸಿನಕಾಯಿ ಹುರಿಯ್ತೀನಿ.","Ajji: I'll roast coriander seeds, cumin, pepper and dry red chillies."),
 ("a4",0.1,4.4,"ಅಜ್ಜಿ: ಕಾಯಿ, ಬೆಳ್ಳುಳ್ಳಿ ಸೇರಿಸಿ ರುಬ್ತೀನಿ.","Ajji: I'll grind it with coconut and garlic."),
 ("a4",4.5,8.6,"ಅಜ್ಜಿ: ಮಸಾಲೆ, ಹುಣಸೆ ಹಾಕಿ ಕುದಿಸಬೇಕು.","Ajji: Add the masala and tamarind, and boil."),
 ("a4",8.75,12.2,"ಪಾರ್ಥಾ: ಅಜ್ಜಿ, ಘಮ ಘಮ ಅಂತಿದೆ!","Partha: Ajji, it smells so good!"),
 ("a5",0.1,3.9,"ಅಜ್ಜಿ: ಸಾಸಿವೆ, ಕರಿಬೇವು ಒಗ್ಗರಣೆ ಕೊಟ್ರೆ ರೆಡಿ!","Ajji: A mustard and curry leaf tempering, and it's ready!"),
 ("a5",11.85,14.6,"ಪಾರ್ಥಾ: ಆಹಾ! ಸೂಪರ್ ಆಗಿದೆ ಅಜ್ಜಿ!","Partha: Aha! It's super, Ajji!"),
 ("a6",0.1,3.4,"ಅಜ್ಜಿ: ಚಳಿಗಾಲಕ್ಕೆ ಅವರೆ ಸಾರು ಬೆಸ್ಟ್!","Ajji: Avare saaru is the best for winter!"),
 ("a6",4.27,11.55,"ಪಾರ್ಥಾ: ನಿಮಗೂ ಅವರೆ ಸಾರು ಇಷ್ಟ ಆದ್ರೆ ಲೈಕ್ ಮಾಡಿ, ಶೇರ್ ಮಾಡಿ, ಸಬ್ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!","Partha: If you like avare saaru too, like, share and subscribe!"),
]
def ts(t):
    t=max(0,t); ms=int(round(t*1000)); h,ms=divmod(ms,3600000); mi,ms=divmod(ms,60000); s,ms=divmod(ms,1000)
    return f"{h:02d}:{mi:02d}:{s:02d},{ms:03d}"
cues = sorted([(m(p,a), m(p,b), kn, en) for p,a,b,kn,en in L])
for i in range(len(cues)-1):  # no overlaps
    if cues[i][1] > cues[i+1][0]-0.05: cues[i] = (cues[i][0], cues[i+1][0]-0.05, cues[i][2], cues[i][3])
base = "gowris-kitchen-avare-saaru-subtitles"
for suf, f in [("kn", lambda k,e: k), ("en", lambda k,e: e), ("kn-en", lambda k,e: k+"\n"+e)]:
    with open(f"{base}-{suf}.srt","w",encoding="utf-8") as fh:
        for i,(a,b,k,e) in enumerate(cues,1): fh.write(f"{i}\n{ts(a)} --> {ts(b)}\n{f(k,e)}\n\n")
print(len(cues), "cues; last ends", ts(cues[-1][1]))
