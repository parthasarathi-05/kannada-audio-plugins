"""Ragi Mudde + Basaru, detailed remake.
Order: m1v2 -> ma (Partha washing first) -> mb -> mc -> md1 -> md2 -> eat1 -> eat2
Each part is cut into tight segments (silences/dead shots removed), optional speed-up for talky parts,
then crossfaded, graded, titled (bottom only) and loudness-normalised."""
import subprocess, json, sys
W = "/home/user/kannada-audio-plugins/video/mudde"
T = "/home/user/kannada-audio-plugins/studio/titles_mudde2"
cfg = json.load(open(f"{W}/edit.json"))
parts = cfg["parts"]            # [[name, [[a,b],...], speed], ...]
titles = cfg["titles"]          # [[png, part_index, seg_index, t_in_seg, show_seconds or null(=to end)], ...]

def dur(f): return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout)

segstart = []
for name, segs, sp in parts:
    f = []; ins = ""; acc = 0; starts = []
    for i, (a, b) in enumerate(segs):
        d = (b - a) / sp; starts.append(acc); acc += d
        f.append(f"[0:v]trim={a}:{b},setpts=(PTS-STARTPTS)/{sp}[v{i}]")
        f.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={sp},afade=t=in:st=0:d=0.04,afade=t=out:st={d-0.06:.3f}:d=0.06[a{i}]")
        ins += f"[v{i}][a{i}]"
    segstart.append(starts)
    f.append(f"{ins}concat=n={len(segs)}:v=1:a=1[v][a]")
    subprocess.run(["ffmpeg","-v","error","-y","-i",f"{W}/{name}.mp4","-filter_complex",";".join(f),"-map","[v]","-map","[a]",
                    "-c:v","libx264","-preset","slow","-crf","14","-r","24","-pix_fmt","yuv420p","-c:a","aac","-b:a","256k","-ar","48000",
                    f"{W}/tight/{name}.mp4"], check=True)
names = [p[0] for p in parts]
D = [dur(f"{W}/tight/{n}.mp4") for n in names]
X = 0.25
off = [0.0]
for d in D[:-1]: off.append(off[-1] + d - X)
total = off[-1] + D[-1]
G = "scale=-2:1920:flags=lanczos,crop=1080:1920,eq=contrast=1.04:saturation=1.07,colorbalance=rs=0.02:gs=0.005:bs=-0.025:rm=0.015:bm=-0.015,unsharp=5:5:0.45,format=yuv420p,settb=AVTB,fps=24"
N = len(names)
f = [f"[{i}:v]{G}[g{i}]" for i in range(N)]
prev = "g0"
for i in range(1, N):
    f.append(f"[{prev}][g{i}]xfade=transition=fade:duration={X}:offset={off[i]:.4f}[x{i}]"); prev = f"x{i}"
f.append(f"[{prev}]vignette=angle=PI/5.5[vg]")
cur = "vg"; tl = []
for k, (png, pi, si, t, show) in enumerate(titles):
    st = off[pi] + segstart[pi][si] + t
    idx = N + k
    if show is None:
        f.append(f"[{idx}:v]format=rgba,fade=t=in:st=0:d=0.5:alpha=1,setpts=PTS+{st:.3f}/TB[t{k}]")
    else:
        f.append(f"[{idx}:v]format=rgba,fade=t=in:st=0:d=0.3:alpha=1,fade=t=out:st={show}:d=0.3:alpha=1,setpts=PTS+{st:.3f}/TB[t{k}]")
    f.append(f"[{cur}][t{k}]overlay=eof_action=pass[o{k}]"); cur = f"o{k}"
    tl.append((png, round(st, 2)))
f.append(f"[{cur}]fade=t=in:st=0:d=0.4,fade=t=out:st={total-0.8:.3f}:d=0.8,format=yuv420p[v]")
for i in range(N): f.append(f"[{i}:a]aresample=48000[a{i}]")
prev = "a0"
for i in range(1, N):
    f.append(f"[{prev}][a{i}]acrossfade=d={X}:c1=tri:c2=tri[b{i}]"); prev = f"b{i}"
f.append(f"[{prev}]highpass=f=60,acompressor=threshold=-20dB:ratio=2.5:attack=15:release=200:makeup=1.5,loudnorm=I=-14:TP=-1.5:LRA=11,afade=t=in:st=0:d=0.2,afade=t=out:st={total-1.1:.3f}:d=1.1,aresample=48000[a]")
cmd = ["ffmpeg","-v","error","-y"]
for n in names: cmd += ["-i", f"{W}/tight/{n}.mp4"]
for png, *_ in titles:
    cmd += ["-loop","1","-t","12","-i",f"{T}/{png}.png"]
out = f"{W}/gowris-kitchen-ragi-mudde-1080x1920.mp4"
cmd += ["-filter_complex",";".join(f),"-map","[v]","-map","[a]","-c:v","libx264","-preset","slow","-crf","19","-maxrate","8000k","-bufsize","14000k",
        "-profile:v","high","-pix_fmt","yuv420p","-r","24","-c:a","aac","-b:a","192k","-ar","48000","-movflags","+faststart","-t",f"{total:.3f}",out]
subprocess.run(cmd, check=True)
print("parts", dict(zip(names, [round(d, 2) for d in D])), "total", round(total, 2), "titles", tl)
