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
 (0,0.2,3.95,"ಪಾರ್ಥಾ: ಅಜ್ಜಿ, ಇವತ್ತು ಬಿಸಿ ಬಿಸಿ ಟೊಮೆಟೊ ಸಾರು ಮಾಡಿ ಕೊಡಿ!","Partha: Ajji, please make hot tomato saaru today!"),
 (0,4.4,8.2,"ಅಜ್ಜಿ: ಆಯ್ತು ಪಾರ್ಥಾ, ಕಲ್ಲಲ್ಲಿ ಜಜ್ಜಿದ ಸಾರು ಮಾಡ್ತೀನಿ, ನೋಡು.","Ajji: Okay Partha, I'll make stone-crushed saaru. Watch."),
 (1,0.1,3.75,"ಅಜ್ಜಿ: ಬೆಂದ ಟೊಮೆಟೋನ ಕೈಯಲ್ಲಿ ಚೆನ್ನಾಗಿ ಕಿವುಚಬೇಕು.","Ajji: Mash the boiled tomatoes well by hand."),
 (1,8.3,11.0,"ಪಾರ್ಥಾ: ಅಜ್ಜಿ, ಹುಣಸೆಹಣ್ಣಿನ ನೀರು ತಗೊಳ್ಳಿ!","Partha: Ajji, here's the tamarind water!"),
 (2,0.1,4.8,"ಅಜ್ಜಿ: ಈಗ ಒರಳಿಗೆ ಮೆಣಸು, ಜೀರಿಗೆ, ಬೆಳ್ಳುಳ್ಳಿ, ಒಣಮೆಣಸಿನಕಾಯಿ.","Ajji: Now into the mortar: pepper, cumin, garlic, dry chilli."),
 (2,7.9,11.2,"ಪಾರ್ಥಾ: ಅಬ್ಬಾ! ಎಷ್ಟು ಘಮ ಘಮ ಅಜ್ಜಿ!","Partha: Wow! It smells so good, Ajji!"),
 (2,11.4,14.9,"ಅಜ್ಜಿ: ನುಣ್ಣಗೆ ಬೇಡ, ತರಿತರಿಯಾಗಿ ಜಜ್ಜಬೇಕು.","Ajji: Not too fine; pound it coarse."),
 (3,0.1,4.36,"ಅಜ್ಜಿ: ಒಗ್ಗರಣೆಗೆ ಎಣ್ಣೆ, ಸಾಸಿವೆ, ಜಜ್ಜಿದ ಮಸಾಲೆ ಹಾಕಿ ಹುರಿಬೇಕು.","Ajji: For tempering, fry oil, mustard and the crushed masala."),
 (3,8.6,10.6,"ಪಾರ್ಥಾ: ಕರಿಬೇವು ತಗೊಳ್ಳಿ ಅಜ್ಜಿ!","Partha: Here are curry leaves, Ajji!"),
 (4,3.4,8.08,"ಅಜ್ಜಿ: ಕೊತ್ತಂಬರಿ ಸೊಪ್ಪು ಹಾಕಿ, ಒಂದು ಕುದಿ ಬಂದ್ರೆ ಸಾರು ರೆಡಿ!","Ajji: Add coriander; one boil and the saaru is ready!"),
 (4,11.96,14.9,"ಪಾರ್ಥಾ: ವಾವ್! ಬಿಸಿ ಅನ್ನಕ್ಕೆ ಸಾರು!","Partha: Wow! Saaru on hot rice!"),
 (5,2.6,5.2,"ಪಾರ್ಥಾ: ಆಹಾ! ಸೂಪರ್ ಆಗಿದೆ ಅಜ್ಜಿ!","Partha: Aha! It's super, Ajji!"),
 (5,5.3,9.1,"ಅಜ್ಜಿ: ಹೊಟ್ಟೆ ತುಂಬಾ ಊಟ ಮಾಡು ಕಂದಾ.","Ajji: Eat till your tummy is full, dear."),
 (5,9.35,14.4,"ಪಾರ್ಥಾ: ಟೊಮೆಟೊ ಸಾರು ಇಷ್ಟ ಆದ್ರೆ ಲೈಕ್ ಮಾಡಿ, ಶೇರ್ ಮಾಡಿ, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!","Partha: If you liked tomato saaru, like, share and subscribe!"),
]
def ts(t):
    t=max(0,t); ms=int(round(t*1000)); h,ms=divmod(ms,3600000); mi,ms=divmod(ms,60000); s,ms=divmod(ms,1000)
    return f"{h:02d}:{mi:02d}:{s:02d},{ms:03d}"
cues = sorted([(m(p,a), m(p,b), kn, en) for p,a,b,kn,en in L])
for i in range(len(cues)-1):  # no overlaps
    if cues[i][1] > cues[i+1][0]-0.05: cues[i] = (cues[i][0], cues[i+1][0]-0.05, cues[i][2], cues[i][3])
base = "gowris-kitchen-tomato-saaru-subtitles"
for suf, f in [("kn", lambda k,e: k), ("en", lambda k,e: e), ("kn-en", lambda k,e: k+"\n"+e)]:
    with open(f"{base}-{suf}.srt","w",encoding="utf-8") as fh:
        for i,(a,b,k,e) in enumerate(cues,1): fh.write(f"{i}\n{ts(a)} --> {ts(b)}\n{f(k,e)}\n\n")
print(len(cues), "cues; last ends", ts(cues[-1][1]))
