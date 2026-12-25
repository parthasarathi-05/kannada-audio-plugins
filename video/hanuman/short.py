"""1-minute vertical Hanuman Chalisa Short from the clearest-known parts.
Uses the already-trimmed segments tight/sNN.mp4 and timeline.json from build.py.
Layout 1080x1920: blurred background, 16:9 picture in the middle with a gentle slow zoom,
title above, verse text below the picture (never over faces)."""
import json, subprocess
H = "/home/user/kannada-audio-plugins/video/hanuman"
tl = json.load(open(f"{H}/timeline.json"))
pick = [1, 3, 23, 24, 25]          # doha 1, verses 1-2, closing doha, jaikaras, Partha's ending
cut_end = {24: 13.0}
allowed = {1: {"v00"}, 3: {"v02", "v03"}, 23: {"v42"}, 24: {"j0", "j1", "j2"}, 25: {"end"}}               # shorten the silent lamp tail of the jaikara part
X = 0.3

def dur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)

segs = []
for j in pick:
    d = min(tl["durs"][j], cut_end.get(j, 99))
    o = tl["offsets"][j]
    subs = []
    for src, a, b in tl["overlays"]:
        name = src.rsplit("/", 1)[1][:-4]
        if name in allowed[j] and o - 0.5 <= a < o + tl["durs"][j]:
            subs.append((name, a - o, min(b - o, d - 0.05)))
    segs.append((f"{H}/tight/s{j:02d}.mp4", d, subs))

off = [0.0]
for _, d, _ in segs[:-1]:
    off.append(off[-1] + d - X)
total = off[-1] + segs[-1][1]

inputs, fc = [], []
for k, (p, d, _) in enumerate(segs):
    inputs += ["-t", f"{d:.3f}", "-i", p]
    fps = 24; n = int(d * fps) + 2
    # background: cover-scaled, blurred, darkened; foreground: slow zoom 1.00 -> 1.06
    fc.append(f"[{k}:v]split[a{k}][b{k}]")
    fc.append(f"[a{k}]scale=-2:1920,crop=1080:1920,boxblur=24:2,eq=brightness=-0.12:saturation=0.9[bg{k}]")
    fc.append(f"[b{k}]scale=2160:1216,zoompan=z='1+0.06*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x608:fps={fps}[fg{k}]")
    fc.append(f"[bg{k}][fg{k}]overlay=0:560,setsar=1,format=yuv420p,settb=AVTB[s{k}]")
prev = "s0"
for k in range(1, len(segs)):
    fc.append(f"[{prev}][s{k}]xfade=transition=fade:duration={X}:offset={off[k]:.4f}[x{k}]"); prev = f"x{k}"
ov = [("top", 0.0, total - 0.05)]
for k, (_, d, subs) in enumerate(segs):
    for name, a, b in subs:
        ov.append((name, off[k] + a, off[k] + b))
base = len(segs); cur = prev
for i, (name, a, b) in enumerate(ov):
    inputs += ["-loop", "1", "-t", f"{total:.2f}", "-i", f"{H}/vsubs/{name}.png"]
    fc.append(f"[{base + i}:v]format=rgba[o{i}]")
    fc.append(f"[{cur}][o{i}]overlay=enable='between(t,{a:.3f},{b:.3f})':shortest=1[w{i}]"); cur = f"w{i}"
fc.append(f"[{cur}]fade=t=in:st=0:d=0.5,fade=t=out:st={total-0.9:.3f}:d=0.9,format=yuv420p[v]")
prev = "0:a"
for k in range(1, len(segs)):
    fc.append(f"[{prev}][{k}:a]acrossfade=d={X}:c1=tri:c2=tri[ab{k}]"); prev = f"ab{k}"
fc.append(f"[{prev}]loudnorm=I=-14:TP=-1.5:LRA=11,afade=t=in:st=0:d=0.3,afade=t=out:st={total-1.0:.3f}:d=1.0[a]")
open(f"{H}/fc_short.txt", "w").write(";\n".join(fc))
out = f"{H}/gowris-kitchen-hanuman-chalisa-short-1080x1920.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y"] + inputs + ["-filter_complex_script", f"{H}/fc_short.txt", "-map", "[v]", "-map", "[a]",
                "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-maxrate", "6000k", "-bufsize", "12000k", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-movflags", "+faststart", "-t", f"{total:.3f}", out], check=True)
print("total", round(total, 2), "overlays", len(ov))
