"""Assemble the full Hanuman Chalisa video (16:9, 1920x1080) from c01..c25.
- verse parts: keep shot 1 + shot 2 + 1.6 s of the silent shot
- intro: the silent lamp shot of c01 with the opening title
- Kannada verse subtitles at the bottom; end card on c25
"""
import subprocess, re, json

H = "/home/user/kannada-audio-plugins/video/hanuman"
S = "/home/user/kannada-audio-plugins/studio"
X = 0.3  # crossfade

def dur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)

def cuts(f):
    r = subprocess.run(["ffmpeg", "-i", f, "-vf", "select='gt(scene,0.2)',showinfo", "-f", "null", "-"], capture_output=True, text=True).stderr
    return [float(x) for x in re.findall(r"pts_time:([0-9.]+)", r)]

import os
names = [f"c{i:02d}" for i in range(1, 26) if os.path.exists(f"{H}/c{i:02d}.mp4")]
plan = []  # (name, start, end, [(sub_png, t0, t1) relative to segment start])
# intro: silent lamp shot of c01
c1 = cuts(f"{H}/c01.mp4")
plan.append(("c01", c1[1] + 0.1, dur(f"{H}/c01.mp4"), [("TITLE_OPEN", 0.2, 99)]))
for i, n in enumerate(names, 1):
    f = f"{H}/{n}.mp4"; c = cuts(f); d = dur(f)
    t1 = c[0] if c else 6.0
    t2 = c[1] if len(c) > 1 else 12.0
    if i in (1, 2):
        subs = [(f"v{i-1:02d}", 0.1, t2 - 0.1)]; end = t2 + 1.6
    elif 3 <= i <= 22:
        k = i - 3
        subs = [(f"v{2 + 2*k:02d}", 0.1, t1 - 0.1), (f"v{3 + 2*k:02d}", t1 + 0.1, t2 - 0.1)]; end = t2 + 1.6
    elif i == 23:
        subs = [("v42", 0.1, t2 - 0.1)]; end = t2 + 2.2
    elif i == 24:
        t3 = c[2] if len(c) > 2 else d
        subs = [("j0", 0.1, t1 - 0.1), ("j1", t1 + 0.1, t2 - 0.1), ("j2", t2 + 0.1, t3 - 0.1)]; end = d
    else:
        subs = [("TITLE_END", 0.3, 99)]; end = d
    plan.append((n, 0.0, min(end, d), subs))

# 1) cut + normalise every segment
segs = []
for j, (n, a, b, subs) in enumerate(plan):
    out = f"{H}/tight/s{j:02d}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", f"{H}/{n}.mp4",
                    "-vf", "scale=1920:1080:flags=lanczos,fps=24,format=yuv420p", "-af", "aresample=48000",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", out], check=True)
    segs.append((out, dur(out), subs))

# 2) crossfade chain + subtitle overlays
off = [0.0]
for _, d, _ in segs[:-1]:
    off.append(off[-1] + d - X)
total = off[-1] + segs[-1][1]
inputs = []; fc = []
for j, (p, d, _) in enumerate(segs):
    inputs += ["-i", p]
G = "eq=contrast=1.03:saturation=1.06,unsharp=5:5:0.35,settb=AVTB"
for j in range(len(segs)):
    fc.append(f"[{j}:v]{G}[g{j}]")
prev = "g0"
for j in range(1, len(segs)):
    fc.append(f"[{prev}][g{j}]xfade=transition=fade:duration={X}:offset={off[j]:.4f}[x{j}]"); prev = f"x{j}"
fc.append(f"[{prev}]vignette=angle=PI/6[vb]")
# overlay inputs
ov = []
for j, (_, d, subs) in enumerate(segs):
    for (png, t0, t1) in subs:
        a = off[j] + t0; b = min(off[j] + t1, off[j] + d - 0.05)
        if png == "TITLE_OPEN": src = f"{S}/titles_hanuman16/open.png"
        elif png == "TITLE_END": src = f"{S}/titles_hanuman16/end.png"
        else: src = f"{H}/subs/{png}.png"
        ov.append((src, a, b))
base = len(segs)
cur = "vb"
for k, (src, a, b) in enumerate(ov):
    inputs += ["-loop", "1", "-t", f"{total:.2f}", "-i", src]
    idx = base + k
    fc.append(f"[{idx}:v]scale=1920:1080,format=rgba[o{k}]")
    fc.append(f"[{cur}][o{k}]overlay=enable='between(t,{a:.3f},{b:.3f})':shortest=1[w{k}]"); cur = f"w{k}"
fc.append(f"[{cur}]fade=t=in:st=0:d=0.6,fade=t=out:st={total-1.2:.3f}:d=1.2,format=yuv420p[v]")
prev = "0:a"
for j in range(1, len(segs)):
    fc.append(f"[{prev}][{j}:a]acrossfade=d={X}:c1=tri:c2=tri[b{j}]"); prev = f"b{j}"
fc.append(f"[{prev}]highpass=f=60,acompressor=threshold=-20dB:ratio=2.2:attack=15:release=250:makeup=1.4,loudnorm=I=-14:TP=-1.5:LRA=11,afade=t=in:st=0:d=0.4,afade=t=out:st={total-1.4:.3f}:d=1.4[a]")
open(f"{H}/fc.txt", "w").write(";\n".join(fc))
cmd = ["ffmpeg", "-v", "error", "-y"] + inputs + ["-filter_complex_script", f"{H}/fc.txt", "-map", "[v]", "-map", "[a]",
       "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-maxrate", "8000k", "-bufsize", "14000k", "-pix_fmt", "yuv420p",
       "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", "-t", f"{total:.3f}",
       f"{H}/gowris-kitchen-hanuman-chalisa-1080p.mp4"]
subprocess.run(cmd, check=True)
json.dump({"offsets": off, "durs": [d for _, d, _ in segs], "overlays": ov, "total": total}, open(f"{H}/timeline.json", "w"), ensure_ascii=False, indent=1)
print("segments", len(segs), "overlays", len(ov), "total", round(total, 2))
