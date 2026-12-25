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
 ("m1v2",0.4,2.5,"ಪಾರ್ಥಾ: ಅಜ್ಜಿ, ಹೊಟ್ಟೆ ಹಸಿತಾ ಇದೆ.","Partha: Ajji, I'm hungry."),
 ("m1v2",2.8,5.75,"ಅಜ್ಜಿ: ಹೌದಾ ಪಾರ್ಥಾ, ರಾಗಿ ಮುದ್ದೆ ಮಾಡ್ಕೊಡ್ತೀನಿ ಬಾ.","Ajji: Is it, Partha? Come, I'll make you ragi mudde."),
 ("m1v2",6.2,9.3,"ಪಾರ್ಥಾ: ಹೌದಾ ಅಜ್ಜಿ, ಹಾಗಿದ್ರೆ ನಾನು ಸಹಾಯ ಮಾಡ್ತೀನಿ ನಿಮಗೆ.","Partha: Really, Ajji? Then I'll help you."),
 ("ma",4.9,7.3,"ಪಾರ್ಥಾ: ಸೊಪ್ಪು ನಾನು ತೊಳೆದೆ ಅಜ್ಜಿ!","Partha: I washed the greens, Ajji!"),
 ("ma",0.2,4.2,"ಅಜ್ಜಿ: ಸೊಪ್ಪು, ಬೇಳೆ, ಟೊಮೇಟೊ ಒಟ್ಟಿಗೆ ಬೇಯಿಸ್ತೀನಿ.","Ajji: I'll cook the greens, dal and tomato together."),
 ("ma",8.2,11.4,"ಅಜ್ಜಿ: ಚೆನ್ನಾಗಿ ಬೇಯಬೇಕು ಮರಿ.","Ajji: It must cook well, dear."),
 ("mb",0.0,3.9,"ಅಜ್ಜಿ: ಬೆಂದ ಸೊಪ್ಪು, ಬೇಳೆ ನೀರಿನಿಂದ ಬೇರೆ ಮಾಡ್ತೀನಿ.","Ajji: I'll separate the cooked greens and dal from the water."),
 ("mb",5.4,6.71,"ಪಾರ್ಥಾ: ಯಾಕೆ ಅಜ್ಜಿ?","Partha: Why, Ajji?"),
 ("mb",7.4,11.5,"ಅಜ್ಜಿ: ಈ ನೀರಿನಿಂದ ಮುದ್ದೆಗೆ ಬಸ್ಸಾರು ಮಾಡ್ತೀನಿ.","Ajji: With this water I'll make basaru for the mudde."),
 ("mc",0.1,4.45,"ಅಜ್ಜಿ: ತೆಂಗಿನಕಾಯಿ, ಹುರಿಗಡಲೆ, ಬೆಳ್ಳುಳ್ಳಿ, ಕೊತ್ತಂಬರಿ ರುಬ್ಬುತ್ತೀನಿ.","Ajji: I'll grind coconut, roasted gram, garlic and coriander."),
 ("mc",4.6,8.9,"ಅಜ್ಜಿ: ಸಾಂಬಾರ್ ಪುಡಿ, ಮಸಾಲೆ ಹಾಕಿ ಕುದಿಸಿದರೆ ಬಸ್ಸಾರು ರೆಡಿ!","Ajji: Add sambar powder and masala, boil it, and basaru is ready!"),
 ("mc",10.8,12.85,"ಪಾರ್ಥಾ: ಘಮ ಘಮ ಅಂತಿದೆ ಅಜ್ಜಿ!","Partha: It smells so good, Ajji!"),
 ("md1",0.1,3.3,"ಅಜ್ಜಿ: ನೀರು ಕಾದ ಮೇಲೆ ಸ್ವಲ್ಪ ಹಿಟ್ಟು ಹಾಕ್ತೀನಿ.","Ajji: Once the water is hot, I add a little flour."),
 ("md1",4.4,7.9,"ಅಜ್ಜಿ: ಉಬ್ಬು ಬಂದ ಮೇಲೆ ಜಾಸ್ತಿ ಹಿಟ್ಟು ಹಾಕಿ ತಿರುವಬೇಕು.","Ajji: When it bubbles up, add more flour and stir."),
 ("md1",9.6,12.6,"ಅಜ್ಜಿ: ಚೆನ್ನಾಗಿ ಬೇಯಿಸಬೇಕು, ಆಗ ಘಮ ಬರುತ್ತೆ.","Ajji: Cook it well, then the aroma comes."),
 ("md2b",0.15,2.9,"ಪಾರ್ಥಾ: ಅಜ್ಜಿ, ಮುದ್ದೆ ಘಮ್ ಅಂತಿದೆ!","Partha: Ajji, the mudde smells lovely!"),
 ("md2b",3.0,6.9,"ಅಜ್ಜಿ: ಹೌದು, ಈಗ ಚೆನ್ನಾಗಿ ಹೊಂದಿಸ್ತೀನಿ.","Ajji: Yes, now I'll mix it well."),
 ("md2b",7.6,11.0,"ಅಜ್ಜಿ: ಈಗ ಮುದ್ದೆ ಕಟ್ಟಿದ್ರೆ ರೆಡಿ!","Ajji: Now shape the mudde and it's ready!"),
 ("eat1b",2.6,5.2,"ಪಾರ್ಥಾ: ಅಜ್ಜಿ, ಮುದ್ದೆ ಹೇಗೆ ತಿನ್ನೋದು?","Partha: Ajji, how do I eat mudde?"),
 ("eat1b",5.6,9.2,"ಅಜ್ಜಿ: ಚಿಕ್ಕ ಉಂಡೆ ಮಾಡಿ, ಸಾರಲ್ಲಿ ಅದ್ದಿ, ನುಂಗು.","Ajji: Make a small ball, dip it in the saaru and swallow."),
 ("eat2c",0.35,2.4,"ಅಜ್ಜಿ: ಅಯ್ಯೋ ಪಾರ್ಥಾ!","Ajji: Oh, Partha!"),
 ("eat2c",4.4,5.5,"(ಗುಳುಂ!)","(Gulp!)"),
 ("eat2c",5.9,8.05,"ಪಾರ್ಥಾ: ಓ, ಈಗ ಅಜ್ಜಿ!","Partha: Oh, now it went down, Ajji!"),
 ("eat2c",8.1,13.6,"ಪಾರ್ಥಾ: ನಿಮಗೂ ಬಸ್ಸಾರು ಮುದ್ದೆ ಇಷ್ಟ ಆಗಿದ್ದರೆ ಪ್ಲೀಸ್ ಲೈಕ್ ಮಾಡಿ, ಶೇರ್ ಮಾಡಿ, ಸಬ್ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!","Partha: If you like basaru mudde too, please like, share and subscribe!"),
]
def ts(t):
    t=max(0,t); ms=int(round(t*1000)); h,ms=divmod(ms,3600000); mi,ms=divmod(ms,60000); s,ms=divmod(ms,1000)
    return f"{h:02d}:{mi:02d}:{s:02d},{ms:03d}"
cues = sorted([(m(p,a), m(p,b), kn, en) for p,a,b,kn,en in L])
for i in range(len(cues)-1):  # no overlaps
    if cues[i][1] > cues[i+1][0]-0.05: cues[i] = (cues[i][0], cues[i+1][0]-0.05, cues[i][2], cues[i][3])
base = "gowris-kitchen-ragi-mudde-basaru-subtitles"
for suf, f in [("kn", lambda k,e: k), ("en", lambda k,e: e), ("kn-en", lambda k,e: k+"\n"+e)]:
    with open(f"{base}-{suf}.srt","w",encoding="utf-8") as fh:
        for i,(a,b,k,e) in enumerate(cues,1): fh.write(f"{i}\n{ts(a)} --> {ts(b)}\n{f(k,e)}\n\n")
print(len(cues), "cues; last ends", ts(cues[-1][1]))
