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
 (0,3.7,7.96,"ಪಾರ್ಥಾ: ಅಜ್ಜಿ, ಅವರೆಕಾಯಿ ಚಳಿಗಾಲದಲ್ಲಿ ಮಾತ್ರ ಯಾಕೆ ಸಿಗುತ್ತೆ?","Partha: Ajji, why do we get avarekai only in winter?"),
 (0,8.9,12.2,"ಅಜ್ಜಿ: ಅದಕ್ಕೊಂದು ಕಥೆ ಇದೆ ಪಾರ್ಥಾ, ಕೂತುಕೋ ಕೇಳು.","Ajji: There's a story behind it, Partha. Sit and listen."),
 (1,0.0,4.9,"ಅಜ್ಜಿ: ಮಳೆಗಾಲದಲ್ಲಿ ನಮ್ಮ ರಾಗಿ ಹೊಲದಲ್ಲೇ ಅವರೆ ಬೀಜ ಬಿತ್ತುತ್ತೀವಿ.","Ajji: In the monsoon, we sow avare seeds right in our ragi field."),
 (1,5.9,7.6,"ಪಾರ್ಥಾ: ರಾಗಿ ಜೊತೆನೇ ಅಜ್ಜಿ?","Partha: Along with the ragi, Ajji?"),
 (1,8.0,12.0,"ಅಜ್ಜಿ: ಹೌದು, ರಾಗಿ ಸಾಲಿನ ಮಧ್ಯೆ ಅವರೆ ಸಾಲು ಬೆಳೆಯುತ್ತೆ.","Ajji: Yes, rows of avare grow between the rows of ragi."),
 (3,0.0,3.8,"ಅಜ್ಜಿ: ಚಳಿ ಶುರುವಾದ್ರೆ ಅವರೆ ಗಿಡ ನೇರಳೆ ಹೂ ಬಿಡುತ್ತೆ.","Ajji: When the cold sets in, the avare plant blooms purple flowers."),
 (3,6.4,10.4,"ಅಜ್ಜಿ: ರಾತ್ರಿ ಇಬ್ಬನಿ ಬಿದ್ದು, ಕಾಯಿ ತುಂಬ್ಕೊಳ್ಳುತ್ತೆ.","Ajji: The night dew falls and the pods fill up."),
 (3,10.6,14.0,"ಪಾರ್ಥಾ: ಅದಕ್ಕೆ ಅವರೆ ಇಷ್ಟು ಘಮ!","Partha: That's why avare smells so good!"),
 (5,0.0,3.7,"ಅಜ್ಜಿ: ಡಿಸೆಂಬರ್, ಜನವರಿ ಬಂದ್ರೆ ಕಾಯಿ ಕೀಳೋ ಸಮಯ!","Ajji: December and January are picking time!"),
 (5,4.0,8.5,"ಪಾರ್ಥಾ: ಅಜ್ಜಿ, ಬುಟ್ಟಿ ತುಂಬಾ ಅವರೆಕಾಯಿ!","Partha: Ajji, a basket full of avarekai!"),
 (5,10.75,14.4,"ಅಜ್ಜಿ: ಅದಕ್ಕೇ ಇದು ಚಳಿಗಾಲದ ಕಾಯಿ ಪಾರ್ಥಾ!","Ajji: That's why it's a winter pod, Partha!"),
 (7,0.0,4.4,"ಅಜ್ಜಿ: ಅದಕ್ಕೆ ಈ ಸೀಸನ್‌ನಲ್ಲಿ ಅವರೆ ಸಾರು, ಉಪ್ಪಿಟ್ಟು, ರೊಟ್ಟಿ ಎಲ್ಲಾ ಮಾಡ್ತೀವಿ.","Ajji: So this season we make avare saaru, uppittu, rotti, everything."),
 (7,7.4,9.9,"ಪಾರ್ಥಾ: ನನಗೆ ಎಲ್ಲಾನೂ ಬೇಕು ಅಜ್ಜಿ!","Partha: I want all of them, Ajji!"),
 (7,10.58,14.9,"ಪಾರ್ಥಾ: ಈ ಕಥೆ ಇಷ್ಟ ಆದ್ರೆ ಲೈಕ್ ಮಾಡಿ, ಶೇರ್ ಮಾಡಿ, ಸಬ್ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!","Partha: If you liked this story, like, share and subscribe!"),
 (2,0.0,5.27,"ಅಜ್ಜಿ: ಅವರೆ ಬೇರಲ್ಲಿ ಸಣ್ಣ ಗಂಟುಗಳಿವೆ, ಅವು ಮಣ್ಣಿಗೆ ಗೊಬ್ಬರ ಕೊಡುತ್ವೆ.","Ajji: Avare roots have small nodules; they feed the soil."),
 (2,7.6,10.25,"ಪಾರ್ಥಾ: ಅಂದ್ರೆ ರಾಗಿಗೂ ಒಳ್ಳೇದಾ ಅಜ್ಜಿ?","Partha: So it's good for the ragi too, Ajji?"),
 (2,10.87,14.6,"ಅಜ್ಜಿ: ಹೌದು ಮರಿ, ಅದಕ್ಕೇ ಎರಡೂ ಜೊತೆ ಬೆಳೆಸ್ತೀವಿ.","Ajji: Yes dear, that's why we grow both together."),
 (4,0.0,2.71,"ಪಾರ್ಥಾ: ಬೇಸಿಗೇಲಿ ಯಾಕೆ ಹೂ ಬಿಡಲ್ಲ ಅಜ್ಜಿ?","Partha: Why doesn't it flower in summer, Ajji?"),
 (4,3.16,7.1,"ಅಜ್ಜಿ: ನಮ್ಮ ನಾಟಿ ಅವರೆಗೆ ತಂಪು ಬೇಕು, ಬಿಸಿಲಲ್ಲಿ ಹೂ ಬಿಡಲ್ಲ.","Ajji: Our desi avare needs the cold; it won't flower in the hot sun."),
 (4,9.6,12.05,"ಅಜ್ಜಿ: ಈಗ ವರ್ಷ ಪೂರ್ತಿ ಬೆಳೆಯೋ ತಳಿನೂ ಇದೆ,","Ajji: Now there are varieties that grow all year,"),
 (4,12.49,14.8,"ಅಜ್ಜಿ: ಆದ್ರೆ ಚಳಿಗಾಲದ ಅವರೆ ಘಮನೇ ಬೇರೆ!","Ajji: but winter avare's aroma is something else!"),
 (6,0.0,4.35,"ಅಜ್ಜಿ: ದೇಶದ ಅವರೆಯಲ್ಲಿ ತೊಂಬತ್ತು ಪಾಲು ನಮ್ಮ ಕರ್ನಾಟಕದ್ದೇ!","Ajji: About ninety percent of India's avare is from our Karnataka!"),
 (6,4.75,5.61,"ಪಾರ್ಥಾ: ಅಬ್ಬಾ!","Partha: Wow!"),
 (6,5.97,9.6,"ಅಜ್ಜಿ: ಬೆಂಗಳೂರಲ್ಲಿ ಅವರೆಬೇಳೆ ಮೇಳನೇ ನಡೆಯುತ್ತೆ!","Ajji: In Bengaluru there's even an Avarebele Mela!"),
 (6,12.2,14.8,"ಪಾರ್ಥಾ: ನನ್ನನ್ನೂ ಕರ್ಕೊಂಡು ಹೋಗಿ ಅಜ್ಜಿ!","Partha: Take me too, Ajji!"),
]
def ts(t):
    t=max(0,t); ms=int(round(t*1000)); h,ms=divmod(ms,3600000); mi,ms=divmod(ms,60000); s,ms=divmod(ms,1000)
    return f"{h:02d}:{mi:02d}:{s:02d},{ms:03d}"
cues = sorted([(m(p,a), m(p,b), kn, en) for p,a,b,kn,en in L])
for i in range(len(cues)-1):  # no overlaps
    if cues[i][1] > cues[i+1][0]-0.05: cues[i] = (cues[i][0], cues[i+1][0]-0.05, cues[i][2], cues[i][3])
base = "gowris-kitchen-avarekai-kathe-subtitles"
for suf, f in [("kn", lambda k,e: k), ("en", lambda k,e: e), ("kn-en", lambda k,e: k+"\n"+e)]:
    with open(f"{base}-{suf}.srt","w",encoding="utf-8") as fh:
        for i,(a,b,k,e) in enumerate(cues,1): fh.write(f"{i}\n{ts(a)} --> {ts(b)}\n{f(k,e)}\n\n")
print(len(cues), "cues; last ends", ts(cues[-1][1]))
