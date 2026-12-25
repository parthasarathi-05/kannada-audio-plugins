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
 (0,0.25,3.4,"ಪಾರ್ಥಾ: ಅಜ್ಜಿ, ಇವತ್ತೂ ರಾಯರ ಕಥೆ ಹೇಳಿ!","Partha: Ajji, tell me Rayaru's story today too!"),
 (0,8.0,12.1,"ಅಜ್ಜಿ: ಆಯ್ತು ಪಾರ್ಥಾ, ಇವತ್ತು ರಾಯರ ಇನ್ನೂ ಮೂರು ಕಥೆ ಹೇಳ್ತೀನಿ.","Ajji: Okay Partha, today I'll tell three more Rayaru stories."),
 (0,12.5,14.8,"ಪಾರ್ಥಾ: ಮೂರು ಕಥೆನಾ? ಸೂಪರ್!","Partha: Three stories? Super!"),
 (1,0.0,4.8,"ಅಜ್ಜಿ: ವೆಂಕಟನಾಥ ಬಡವನಾಗಿದ್ದಾಗ, ಒಂದು ಮದುವೆ ಮನೆಯಲ್ಲಿ ಗಂಧ ತೇಯೋಕೆ ಹೇಳಿದ್ರು.","Ajji: When Venkatanatha was poor, at a wedding house they asked him to grind sandal paste."),
 (1,8.75,12.6,"ಅಜ್ಜಿ: ಅಗ್ನಿ ಸೂಕ್ತ ಹೇಳ್ತಾ ತೇದ. ಗಂಧ ಹಚ್ಚಿದವರಿಗೆಲ್ಲ ಮೈ ಉರಿ!","Ajji: He chanted the Agni Sukta while grinding. Everyone who applied it felt burning!"),
 (1,13.0,14.95,"ಪಾರ್ಥಾ: ಅಯ್ಯೋ! ಉರಿ ಆಯ್ತಾ?","Partha: Oh no! It burned?"),
 (2,0.25,4.4,"ಅಜ್ಜಿ: ಆಮೇಲೆ ವರುಣ ಮಂತ್ರ ಹೇಳಿ ಮತ್ತೆ ಗಂಧ ತೇದು ಕೊಟ್ಟ.","Ajji: Then he chanted the Varuna mantra and ground the paste again."),
 (2,8.75,12.1,"ಅಜ್ಜಿ: ಎಲ್ಲರಿಗೂ ಮಳೆಯಲ್ಲಿ ನೆಂದ ಹಾಗೆ ತಂಪಾಯ್ತು!","Ajji: Everyone felt cool, as if soaked in rain!"),
 (2,12.75,14.95,"ಪಾರ್ಥಾ: ಮಂತ್ರಕ್ಕೆ ಅಷ್ಟು ಶಕ್ತಿನಾ!","Partha: A mantra has that much power!"),
 (3,0.1,6.0,"ಅಜ್ಜಿ: ಬಹಳ ಹಿಂದೆ ಥಾಮಸ್ ಮನ್ರೋ ಅನ್ನೋ ಬ್ರಿಟಿಷ್ ಅಧಿಕಾರಿ, ಮಠದ ಜಮೀನು ತಗೊಳ್ಳೋಕೆ ಬಂದ.","Ajji: Long ago, a British officer named Thomas Munro came to take the matha's land."),
 (3,7.5,11.1,"ಅಜ್ಜಿ: ಅವನು ಟೋಪಿ, ಬೂಟು ಬಿಚ್ಚಿ ಮಠದ ಒಳಗೆ ಹೋದ.","Ajji: He took off his hat and boots and went into the matha."),
 (3,13.25,14.95,"ಪಾರ್ಥಾ: ಆಮೇಲೆ ಏನಾಯ್ತು ಅಜ್ಜಿ?","Partha: Then what happened, Ajji?"),
 (4,0.0,4.4,"ಅಜ್ಜಿ: ರಾಯರು ಅವನೊಬ್ಬನಿಗೇ ಕಾಣಿಸಿಕೊಂಡು, ಮಂತ್ರಾಕ್ಷತೆ ಕೊಟ್ರಂತೆ.","Ajji: Rayaru appeared to him alone and gave him mantrakshate, they say."),
 (4,6.0,11.2,"ಅಜ್ಜಿ: ಮನ್ರೋ ಜಮೀನನ್ನ ಮಠಕ್ಕೇ ಬಿಟ್ಟುಕೊಟ್ಟ. ಹಳೇ ಗೆಜೆಟ್‌ನಲ್ಲೂ ಇದು ಬರೆದಿದೆ.","Ajji: Munro left the land to the matha. It's written in the old gazetteer too."),
 (4,12.25,14.95,"ಪಾರ್ಥಾ: ಬ್ರಿಟಿಷರಿಗೂ ರಾಯರ ದರ್ಶನ!","Partha: Even a British officer got Rayaru's darshan!"),
 (5,0.1,5.7,"ಅಜ್ಜಿ: ರಾಯರು ಬೃಂದಾವನ ಪ್ರವೇಶ ಮಾಡುವಾಗ, ಶಿಷ್ಯ ಅಪ್ಪಣಾಚಾರ್ಯರು ದೂರದ ಊರಲ್ಲಿದ್ರು.","Ajji: When Rayaru entered the Brindavana, his disciple Appanacharya was far away."),
 (5,8.5,12.9,"ಅಜ್ಜಿ: ತುಂಬಿದ ತುಂಗಭದ್ರಾ ದಾಟಿ, ರಾಯರ ಸ್ತೋತ್ರ ಹೇಳ್ತಾ ಓಡಿ ಬಂದರು.","Ajji: He crossed the full Tungabhadra and came running, singing a hymn to Rayaru."),
 (5,13.5,14.95,"ಪಾರ್ಥಾ: ಸಮಯಕ್ಕೆ ಸಿಕ್ಕಿದ್ರಾ?","Partha: Did he make it in time?"),
 (6,0.0,5.0,"ಅಜ್ಜಿ: ಅವರು ಬರೋಷ್ಟರಲ್ಲಿ ಬೃಂದಾವನ ಮುಚ್ಚಿತ್ತು. ಸ್ತೋತ್ರದ ಕೊನೆ ಸಾಲು ಬರಲಿಲ್ಲ.","Ajji: By the time he came, the Brindavana was closed. He couldn't finish the last line."),
 (6,8.5,12.2,"ಅಜ್ಜಿ: ಆಗ ರಾಯರೇ ಒಳಗಿಂದ ಆ ಸಾಲು ಪೂರ್ತಿ ಮಾಡಿದರಂತೆ!","Ajji: Then Rayaru himself completed that line from inside, they say!"),
 (6,12.75,14.95,"ಪಾರ್ಥಾ: ಅಬ್ಬಾ! ರಾಯರ ಧ್ವನಿನಾ!","Partha: Wow! Rayaru's own voice!"),
 (7,0.0,3.9,"ಅಜ್ಜಿ: ಅದಕ್ಕೇ ಭಕ್ತಿಯಿಂದ ಕರೆದರೆ ರಾಯರು ಕಾಪಾಡ್ತಾರೆ.","Ajji: That's why, if we call him with devotion, Rayaru protects us."),
 (7,8.0,14.8,"ಪಾರ್ಥಾ: ರಾಯರ ಕಥೆ ಭಾಗ ಎರಡು ಇಷ್ಟ ಆದ್ರೆ ಲೈಕ್ ಮಾಡಿ, ಶೇರ್ ಮಾಡಿ, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!","Partha: If you liked Rayaru's story part two, like, share and subscribe!"),
]
def ts(t):
    t=max(0,t); ms=int(round(t*1000)); h,ms=divmod(ms,3600000); mi,ms=divmod(ms,60000); s,ms=divmod(ms,1000)
    return f"{h:02d}:{mi:02d}:{s:02d},{ms:03d}"
cues = sorted([(m(p,a), m(p,b), kn, en) for p,a,b,kn,en in L])
for i in range(len(cues)-1):  # no overlaps
    if cues[i][1] > cues[i+1][0]-0.05: cues[i] = (cues[i][0], cues[i+1][0]-0.05, cues[i][2], cues[i][3])
base = "gowris-kitchen-rayara-kathe-2-subtitles"
for suf, f in [("kn", lambda k,e: k), ("en", lambda k,e: e), ("kn-en", lambda k,e: k+"\n"+e)]:
    with open(f"{base}-{suf}.srt","w",encoding="utf-8") as fh:
        for i,(a,b,k,e) in enumerate(cues,1): fh.write(f"{i}\n{ts(a)} --> {ts(b)}\n{f(k,e)}\n\n")
print(len(cues), "cues; last ends", ts(cues[-1][1]))
