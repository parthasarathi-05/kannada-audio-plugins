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
 (0,0.2,3.85,"ಪಾರ್ಥಾ: ಅಜ್ಜಿ, ಗುರುವಾರ ಯಾಕೆ ರಾಯರಿಗೆ ಪೂಜೆ ಮಾಡ್ತೀರಾ?","Partha: Ajji, why do you do puja for Rayaru on Thursdays?"),
 (0,4.5,12.3,"ಅಜ್ಜಿ: ಗುರುವಾರ ರಾಯರ ದಿನ ಪಾರ್ಥಾ. ರಾಘವೇಂದ್ರ ಸ್ವಾಮಿಗಳೇ ನಮ್ಮ ರಾಯರು.","Ajji: Thursday is Rayaru's day, Partha. Sri Raghavendra Swamy is our Rayaru."),
 (0,12.9,14.95,"ಪಾರ್ಥಾ: ರಾಯರ ಕಥೆ ಹೇಳಿ ಅಜ್ಜಿ!","Partha: Tell me Rayaru's story, Ajji!"),
 (1,0.2,4.5,"ಅಜ್ಜಿ: ತುಂಬಾ ಹಿಂದೆ ಭುವನಗಿರಿ ಅನ್ನೋ ಊರಲ್ಲಿ ಒಂದು ಮಗು ಹುಟ್ಟಿತು.","Ajji: Long ago, a baby was born in a town called Bhuvanagiri."),
 (1,6.6,11.6,"ಅಜ್ಜಿ: ಅವನೇ ವೆಂಕಟನಾಥ. ತಂದೆ ತಿಮ್ಮಣ್ಣ ಭಟ್ಟರು, ತಾಯಿ ಗೋಪಿಕಾಂಬ.","Ajji: He was Venkatanatha. Father Thimmanna Bhatta, mother Gopikamba."),
 (1,11.7,14.95,"ಪಾರ್ಥಾ: ವೆಂಕಟನಾಥ! ಆಮೇಲೆ ಅಜ್ಜಿ?","Partha: Venkatanatha! Then what, Ajji?"),
 (2,0.1,5.1,"ಅಜ್ಜಿ: ವೆಂಕಟನಾಥ ಚೆನ್ನಾಗಿ ಓದಿದ, ವೀಣೆನೂ ಸುಂದರವಾಗಿ ನುಡಿಸ್ತಿದ್ದ.","Ajji: Venkatanatha studied well and played the veena beautifully."),
 (2,8.8,12.7,"ಅಜ್ಜಿ: ಆಮೇಲೆ ಸನ್ಯಾಸ ತಗೊಂಡು ರಾಘವೇಂದ್ರ ತೀರ್ಥರು ಆದರು.","Ajji: Then he took sanyasa and became Raghavendra Tirtha."),
 (2,13.0,14.95,"ಪಾರ್ಥಾ: ಅವರೇ ನಮ್ಮ ರಾಯರಾ ಅಜ್ಜಿ?","Partha: Is he our Rayaru, Ajji?"),
 (3,0.25,4.5,"ಅಜ್ಜಿ: ಹೌದು! ಒಂದು ಊರಲ್ಲಿ ವೆಂಕಣ್ಣ ಅನ್ನೋ ದನ ಕಾಯೋ ಹುಡುಗ ಇದ್ದ.","Ajji: Yes! In a village lived a cowherd boy named Venkanna."),
 (3,7.25,10.85,"ಅಜ್ಜಿ: ರಾಯರು, ಕಷ್ಟ ಬಂದಾಗ ನನ್ನನ್ನ ನೆನಸಿಕೋ ಅಂದ್ರು.","Ajji: Rayaru told him, 'Remember me when trouble comes.'"),
 (3,12.95,14.95,"ಪಾರ್ಥಾ: ಆಮೇಲೆ ಏನಾಯ್ತು ಅಜ್ಜಿ?","Partha: What happened then, Ajji?"),
 (4,0.0,5.4,"ಅಜ್ಜಿ: ಒಂದು ದಿನ ನವಾಬ ಪತ್ರ ಕೊಟ್ಟು ಓದು ಅಂದ. ವೆಂಕಣ್ಣಂಗೆ ಓದೋಕೆ ಬರ್ತಿರಲಿಲ್ಲ.","Ajji: One day the Nawab gave him a letter to read. Venkanna couldn't read."),
 (4,8.7,12.5,"ಅಜ್ಜಿ: ರಾಯರನ್ನ ನೆನೆದ ತಕ್ಷಣ, ಪತ್ರ ಸರಾಗವಾಗಿ ಓದಿದ!","Ajji: The moment he remembered Rayaru, he read the letter smoothly!"),
 (4,12.75,14.95,"ಪಾರ್ಥಾ: ಅಬ್ಬಾ! ರಾಯರ ಮಹಿಮೆ!","Partha: Wow! Rayaru's grace!"),
 (5,0.0,3.0,"ಅಜ್ಜಿ: ನವಾಬ ವೆಂಕಣ್ಣನನ್ನೇ ದಿವಾನ ಮಾಡಿದ.","Ajji: The Nawab made Venkanna his Diwan."),
 (5,7.75,12.2,"ಅಜ್ಜಿ: ತುಂಗಭದ್ರಾ ದಡದ ಮಂಚಾಲೆ ಊರು ರಾಯರ ಮಠಕ್ಕೆ ಸಿಕ್ತು. ಅದೇ ಮಂತ್ರಾಲಯ!","Ajji: Manchale village on the Tungabhadra was given to Rayaru's matha. That's Mantralaya!"),
 (5,12.5,14.95,"ಪಾರ್ಥಾ: ಮಂತ್ರಾಲಯ! ನಾನು ಕೇಳಿದ್ದೀನಿ!","Partha: Mantralaya! I've heard of it!"),
 (6,0.25,5.35,"ಅಜ್ಜಿ: ಸುಮಾರು ಮುನ್ನೂರ ಐವತ್ತು ವರ್ಷದ ಹಿಂದೆ, ರಾಯರು ಬೃಂದಾವನ ಪ್ರವೇಶ ಮಾಡಿದರು.","Ajji: About 350 years ago, Rayaru entered the Brindavana."),
 (6,5.48,9.25,"ಅಜ್ಜಿ: ಇವತ್ತಿಗೂ ಅಲ್ಲಿದ್ದು ಭಕ್ತರನ್ನ ಕಾಪಾಡ್ತಾರೆ ಅಂತ ನಂಬಿಕೆ.","Ajji: Devotees believe he is still there, protecting them."),
 (6,9.7,11.95,"ಪಾರ್ಥಾ: ನಾವೂ ಮಂತ್ರಾಲಯಕ್ಕೆ ಹೋಗೋಣ ಅಜ್ಜಿ!","Partha: Let's go to Mantralaya too, Ajji!"),
 (7,0.25,3.95,"ಅಜ್ಜಿ: ಖಂಡಿತ ಹೋಗೋಣ. ಬಾ, ರಾಯರಿಗೆ ನಮಸ್ಕಾರ ಮಾಡು.","Ajji: Surely we'll go. Come, bow to Rayaru."),
 (7,9.2,14.75,"ಪಾರ್ಥಾ: ರಾಯರ ಕಥೆ ಇಷ್ಟ ಆದ್ರೆ ಲೈಕ್ ಮಾಡಿ, ಶೇರ್ ಮಾಡಿ, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!","Partha: If you liked Rayaru's story, like, share and subscribe!"),
]
def ts(t):
    t=max(0,t); ms=int(round(t*1000)); h,ms=divmod(ms,3600000); mi,ms=divmod(ms,60000); s,ms=divmod(ms,1000)
    return f"{h:02d}:{mi:02d}:{s:02d},{ms:03d}"
cues = sorted([(m(p,a), m(p,b), kn, en) for p,a,b,kn,en in L])
for i in range(len(cues)-1):  # no overlaps
    if cues[i][1] > cues[i+1][0]-0.05: cues[i] = (cues[i][0], cues[i+1][0]-0.05, cues[i][2], cues[i][3])
base = "gowris-kitchen-rayara-kathe-subtitles"
for suf, f in [("kn", lambda k,e: k), ("en", lambda k,e: e), ("kn-en", lambda k,e: k+"\n"+e)]:
    with open(f"{base}-{suf}.srt","w",encoding="utf-8") as fh:
        for i,(a,b,k,e) in enumerate(cues,1): fh.write(f"{i}\n{ts(a)} --> {ts(b)}\n{f(k,e)}\n\n")
print(len(cues), "cues; last ends", ts(cues[-1][1]))
