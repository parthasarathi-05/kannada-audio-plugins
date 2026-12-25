import subprocess, sys

def dur(f):
    return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout)

def ts(t):
    t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h:02d}:{m:02d}:{int(s):02d},{int(round((s - int(s)) * 1000)) % 1000:03d}"

# Each episode: folder, parts {name: segs}, lines [(part, src_start, src_end, kannada, english)]
EP = {
 "payasa": dict(out="gowris-kitchen-payasa", parts={
   "p1": [(0.6,4.0),(4.25,7.45),(7.6,10.0),(11.5,12.8)],
   "p2": [(0.0,3.1),(4.0,6.7),(8.6,11.3),(11.5,12.9)],
   "p3": [(0.0,2.6),(4.0,7.1),(7.4,9.9),(11.5,12.9)],
   "p4": [(0.0,2.7),(4.0,8.0),(8.2,11.0),(12.0,13.5)],
   "p5cta": [(0.4,10.8)]},
  lines=[
   ("p1",0.6,4.0,"ಪಾರ್ಥಾ: ಅಜ್ಜಿ, ಇವತ್ತು ಪಾಯಸ ಮಾಡೋಣವಾ?","Partha: Ajji, shall we make payasa today?"),
   ("p1",4.25,7.45,"ಅಜ್ಜಿ: ಹೂಂ ಪಾರ್ಥಾ, ಇಬ್ರೂ ಸೇರಿ ಮಾಡೋಣ ಬಾ!","Ajji: Yes Partha, come, let's make it together!"),
   ("p1",7.6,10.0,"ಅಜ್ಜಿ: ಮೊದಲು ತುಪ್ಪ ಹಾಕ್ತೀನಿ.","Ajji: First, I'll add ghee."),
   ("p2",0.0,3.1,"ಪಾರ್ಥಾ: ನಾನು ಗೋಡಂಬಿ, ದ್ರಾಕ್ಷಿ ಹಾಕ್ತೀನಿ!","Partha: I'll add the cashews and raisins!"),
   ("p2",4.0,6.7,"ಅಜ್ಜಿ: ಈಗ ಶಾವಿಗೆ ಕೆಂಪಗೆ ಹುರೀಬೇಕು.","Ajji: Now we roast the vermicelli golden."),
   ("p2",8.6,11.3,"ಪಾರ್ಥಾ: ಆಹಾ, ಘಮ ಘಮ ಅಂತಿದೆ!","Partha: Aha, it smells so good!"),
   ("p3",0.0,2.6,"ಅಜ್ಜಿ: ಈಗ ಹಾಲು ಹಾಕಿ ಕುದಿಸಬೇಕು.","Ajji: Now add milk and let it boil."),
   ("p3",4.0,7.1,"ಪಾರ್ಥಾ: ಸಕ್ಕರೆ ನಾನು ಹಾಕ್ತೀನಿ!","Partha: I'll add the sugar!"),
   ("p3",7.4,9.9,"ಅಜ್ಜಿ: ಸ್ವಲ್ಪ ಏಲಕ್ಕಿ ಪುಡಿ ಹಾಕು, ಪಾರ್ಥಾ.","Ajji: Add a little cardamom powder, Partha."),
   ("p4",0.0,2.7,"ಅಜ್ಜಿ: ನಮ್ಮ ಪಾಯಸ ರೆಡಿ!","Ajji: Our payasa is ready!"),
   ("p4",4.0,8.0,"ಪಾರ್ಥಾ: ಅಜ್ಜಿ, ತುಂಬಾ ರುಚಿಯಾಗಿದೆ!","Partha: Ajji, it's so tasty!"),
   ("p4",8.2,11.0,"ಇಬ್ಬರೂ: ನೀವೂ ಮನೆಯಲ್ಲಿ ಮಾಡಿ ನೋಡಿ!","Both: Try making it at home too!"),
   ("p5cta",0.7,2.6,"ಪಾರ್ಥಾ: ನಮ್ಮ ವಿಡಿಯೋ ಇಷ್ಟ ಆಯ್ತಾ?","Partha: Did you like our video?"),
   ("p5cta",3.3,7.7,"ಪಾರ್ಥಾ: ಲೈಕ್ ಮಾಡಿ, ಕಮೆಂಟ್ ಮಾಡಿ, ಫಾಲೋ ಮಾಡಿ!","Partha: Like, comment and follow!"),
  ]),
 "murukku": dict(out="gowris-kitchen-benne-murukku", parts={
   "m1": [(0.0,3.85),(4.15,7.35),(7.55,10.4),(11.5,12.9)],
   "m2": [(0.0,3.2),(4.0,7.0),(7.9,11.4),(11.5,12.9)],
   "m3": [(0.0,3.1),(3.5,6.9),(7.5,10.4),(11.5,12.9)],
   "m4": [(0.5,3.3),(3.5,7.1),(7.2,15.0)]},
  lines=[
   ("m1",0.0,3.85,"ಪಾರ್ಥಾ: ಅಜ್ಜಿ, ನನಗೆ ಬೆಣ್ಣೆ ಮುರುಕು ಮಾಡಿಕೊಡು!","Partha: Ajji, please make me benne murukku!"),
   ("m1",4.15,7.35,"ಅಜ್ಜಿ: ಆಯ್ತು ಪಾರ್ಥಾ, ಇಬ್ರೂ ಸೇರಿ ಮಾಡೋಣ ಬಾ!","Ajji: Okay Partha, come, let's make it together!"),
   ("m1",7.55,10.4,"ಅಜ್ಜಿ: ಅಕ್ಕಿ ಹಿಟ್ಟಿಗೆ ಬೆಣ್ಣೆ ಹಾಕ್ತೀನಿ.","Ajji: I'll add butter to the rice flour."),
   ("m2",0.0,3.2,"ಪಾರ್ಥಾ: ಜೀರಿಗೆ, ಎಳ್ಳು ನಾನು ಹಾಕ್ತೀನಿ!","Partha: I'll add the cumin and sesame!"),
   ("m2",4.0,7.0,"ಅಜ್ಜಿ: ಸ್ವಲ್ಪ ಉಪ್ಪು, ಇಂಗು ಹಾಕಿ ಕಲಿಸ್ತೀನಿ.","Ajji: I'll add a little salt and hing and mix."),
   ("m2",7.9,11.4,"ಪಾರ್ಥಾ: ಹಿಟ್ಟು ಮೆತ್ತಗಾಗಿದೆ!","Partha: The dough is so soft!"),
   ("m3",0.0,3.1,"ಅಜ್ಜಿ: ಈಗ ಒರಳಿನಲ್ಲಿ ಹಿಟ್ಟು ತುಂಬಿಸ್ತೀನಿ.","Ajji: Now I'll fill the dough in the press."),
   ("m3",3.5,6.9,"ಪಾರ್ಥಾ: ಅಜ್ಜಿ, ಸುತ್ತು ಸುತ್ತು ಬರ್ತಿದೆ!","Partha: Ajji, it's coming out in circles!"),
   ("m3",7.5,10.4,"ಅಜ್ಜಿ: ಎಣ್ಣೆ ಬಿಸಿ, ದೂರ ನಿಲ್ಲು ಪಾರ್ಥಾ.","Ajji: The oil is hot, stand back, Partha."),
   ("m4",0.5,3.3,"ಅಜ್ಜಿ: ನಮ್ಮ ಬೆಣ್ಣೆ ಮುರುಕು ರೆಡಿ!","Ajji: Our benne murukku is ready!"),
   ("m4",3.5,7.1,"ಪಾರ್ಥಾ: ಆಹಾ, ಕುರುಕುರು ಅಂತಿದೆ!","Partha: Aha, so crunchy!"),
   ("m4",7.4,11.9,"ಪಾರ್ಥಾ: ಲೈಕ್ ಮಾಡಿ, ಕಮೆಂಟ್ ಮಾಡಿ, ಮತ್ತೆ ಶೇರ್ ಮಾಡಿ!","Partha: Like, comment and share!"),
  ]),
 "kashaya": dict(out="gowris-kitchen-sunti-kashaya", parts={
   "k1": [(0.0,4.0),(4.3,7.1),(7.6,10.15),(11.25,12.9)],
   "k2": [(0.0,3.05),(5.95,7.85),(7.9,11.75),(11.8,13.1)],
   "k3": [(0.0,5.35),(6.45,9.0),(10.55,12.7)],
   "k4": [(0.3,3.75),(4.3,7.3),(7.45,15.0)]},
  lines=[
   ("k1",0.2,3.97,"ಪಾರ್ಥಾ: ಹಾಚ್ಛೀ! ಅಜ್ಜಿ, ನನಗೆ ಶೀತ ಆಗಿದೆ...","Partha: Achoo! Ajji, I've caught a cold..."),
   ("k1",4.4,6.95,"ಅಜ್ಜಿ: ಅಯ್ಯೋ ಪಾರ್ಥಾ, ಚಳಿಗಾಲ ಅಲ್ವಾ.","Ajji: Oh Partha, it's winter, isn't it."),
   ("k1",7.7,10.1,"ಅಜ್ಜಿ: ಬಿಸಿ ಸುಂಠಿ ಕಷಾಯ ಮಾಡಿ ಕೊಡ್ತೀನಿ.","Ajji: I'll make you hot sunti kashaya."),
   ("k2",0.0,3.05,"ಅಜ್ಜಿ: ಸುಂಠಿ, ಮೆಣಸು, ಜೀರಿಗೆ ಜಜ್ಜುತ್ತೀನಿ.","Ajji: I'll crush dry ginger, pepper and cumin."),
   ("k2",5.95,7.85,"ಪಾರ್ಥಾ: ಘಮ ಘಮ ಅಂತಿದೆ ಅಜ್ಜಿ!","Partha: It smells so good, Ajji!"),
   ("k2",8.1,9.95,"ಅಜ್ಜಿ: ತುಳಸಿ ಎಲೆ ಕೂಡ ಹಾಕ್ತೀನಿ.","Ajji: I'll add tulsi leaves too."),
   ("k3",0.0,2.4,"ಅಜ್ಜಿ: ನೀರಲ್ಲಿ ಚೆನ್ನಾಗಿ ಕುದಿಸಬೇಕು.","Ajji: It must boil well in water."),
   ("k3",2.8,5.3,"ಪಾರ್ಥಾ: ಬೆಲ್ಲ ನಾನು ಕೊಡ್ತೀನಿ!","Partha: I'll give you the jaggery!"),
   ("k3",7.5,8.95,"ಅಜ್ಜಿ: ಜಾಣ ಪಾರ್ಥಾ!","Ajji: Clever Partha!"),
   ("k4",0.35,3.7,"ಅಜ್ಜಿ: ಬಿಸಿ ಇದೆ, ನಿಧಾನವಾಗಿ ಕುಡಿಯು ಪಾರ್ಥಾ.","Ajji: It's hot, drink it slowly, Partha."),
   ("k4",5.5,7.3,"ಪಾರ್ಥಾ: ಆಹಾ, ಗಂಟಲಿಗೆ ಹಿತವಾಗಿದೆ!","Partha: Aha, it feels so soothing on my throat!"),
   ("k4",7.55,10.6,"ಪಾರ್ಥಾ: ಲೈಕ್ ಮಾಡಿ, ಕಮೆಂಟ್ ಮಾಡಿ, ಮತ್ತೆ ಶೇರ್ ಮಾಡಿ!","Partha: Like, comment and share!"),
  ]),
 "saaru": dict(out="gowris-kitchen-menasina-saaru", parts={
   "s1": [(0.0,3.95),(4.2,6.95),(7.35,10.9),(11.25,12.9)],
   "s2": [(0.0,2.6),(5.05,7.65),(7.75,11.5),(11.9,13.3)],
   "s3": [(0.0,3.0),(3.45,5.95),(7.6,9.85),(11.25,13.4)],
   "s4": [(0.0,3.6),(4.1,7.35),(7.5,15.0)]},
  lines=[
   ("s1",0.0,3.9,"ಪಾರ್ಥಾ: ಅಜ್ಜಿ, ಮೆಣಸಿನ ಸಾರು ಮಾಡಿ ಕೊಡಿ!","Partha: Ajji, please make menasina saaru!"),
   ("s1",4.25,6.9,"ಅಜ್ಜಿ: ಆಯ್ತು ಪಾರ್ಥಾ, ಈಗಲೇ ಮಾಡ್ತೀನಿ.","Ajji: Okay Partha, I'll make it right now."),
   ("s1",7.4,10.85,"ಅಜ್ಜಿ: ಮೊದಲು ಮೆಣಸು, ಜೀರಿಗೆ ಹುರಿಯಬೇಕು.","Ajji: First, we roast pepper and cumin."),
   ("s2",0.0,2.5,"ಅಜ್ಜಿ: ಬೆಳ್ಳುಳ್ಳಿ ಜೊತೆ ಪುಡಿ ಮಾಡ್ತೀನಿ.","Ajji: I'll grind it with garlic."),
   ("s2",5.15,7.6,"ಪಾರ್ಥಾ: ಅಬ್ಬಾ, ಖಾರದ ಘಮಾಗಿದೆ!","Partha: Wow, what a spicy smell!"),
   ("s2",7.85,11.4,"ಅಜ್ಜಿ: ಹುಣಸೆ ನೀರು, ಟೊಮೇಟೊ ಹಾಕ್ತೀನಿ.","Ajji: I'll add tamarind water and tomato."),
   ("s3",0.0,2.9,"ಅಜ್ಜಿ: ಈಗ ಪುಡಿ, ಉಪ್ಪು ಹಾಕ್ತೀನಿ.","Ajji: Now I'll add the powder and salt."),
   ("s3",3.5,5.9,"ಪಾರ್ಥಾ: ಕರಿಬೇವು ನಾನು ಕೊಡ್ತೀನಿ!","Partha: I'll give you the curry leaves!"),
   ("s3",7.65,9.8,"ಅಜ್ಜಿ: ತುಪ್ಪದ ಒಗ್ಗರಣೆ ಕೊಡ್ತೀನಿ.","Ajji: I'll add a ghee tempering."),
   ("s4",0.0,3.5,"ಅಜ್ಜಿ: ಬಿಸಿ ಅನ್ನ, ಸಾರು, ತಿನ್ನು ಪಾರ್ಥಾ.","Ajji: Hot rice and saaru, eat up, Partha."),
   ("s4",4.15,7.3,"ಪಾರ್ಥಾ: ಆಹಾ! ಸೂಪರ್ ಆಗಿದೆ ಅಜ್ಜಿ!","Partha: Aha! It's super, Ajji!"),
   ("s4",7.6,11.3,"ಪಾರ್ಥಾ: ಲೈಕ್ ಮಾಡಿ, ಕಮೆಂಟ್ ಮಾಡಿ, ಮತ್ತೆ ಶೇರ್ ಮಾಡಿ!","Partha: Like, comment and share!"),
  ]),
}

X = 0.25
def build(folder, ep):
    parts = ep["parts"]; names = list(parts)
    segstart = {}
    for n, segs in parts.items():
        acc = 0; st = []
        for a, b in segs: st.append(acc); acc += b - a
        segstart[n] = st
    D = [dur(f"{folder}/tight/{n}.mp4") for n in names]
    off = {names[0]: 0.0}
    for i in range(1, len(names)): off[names[i]] = off[names[i-1]] + D[i-1] - X
    def m(p, t):
        for i, (a, b) in enumerate(parts[p]):
            if a - 0.01 <= t <= b + 0.01: return off[p] + segstart[p][i] + min(max(t, a), b) - a
        raise ValueError((p, t))
    cues = []
    for p, s, e, kn, en in ep["lines"]:
        cues.append((m(p, s) + 0.05, m(p, e) - 0.05, kn, en))
    for i in range(len(cues) - 1):  # no overlaps
        if cues[i][1] > cues[i+1][0] - 0.05:
            cues[i] = (cues[i][0], cues[i+1][0] - 0.05, cues[i][2], cues[i][3])
    for kind in ("kn", "en", "kn-en"):
        with open(f"{folder}/{ep['out']}-subtitles-{kind}.srt", "w", encoding="utf-8") as fh:
            for i, (s, e, kn, en) in enumerate(cues, 1):
                txt = kn if kind == "kn" else en if kind == "en" else f"{kn}\n{en}"
                fh.write(f"{i}\n{ts(s)} --> {ts(e)}\n{txt}\n\n")
    return cues

for folder in sys.argv[1:]:
    cues = build(folder, EP[folder])
    print(folder, len(cues), "cues; last ends", round(cues[-1][1], 2))
