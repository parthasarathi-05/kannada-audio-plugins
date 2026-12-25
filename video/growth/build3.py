"""Gowri's Kitchen build v3 = build2 + "2-second pacing rule":
 - zoom micro-motion (100% <-> 112%) that changes at least every 2.2 s
 - bold punch words (pop animation) from edit.json "words": [[text, part, t], ...]
 - whoosh on every cut, pop on every punch word
usage: W=/home/user/kannada-audio-plugins/video/<proj> OUT=<prefix> EJ=edit.json TD=<titles dir> python3 build3.py
"""
import subprocess, json, os, re
W = os.environ["W"]; OUT = os.environ["OUT"]
SP = "/home/user/kannada-audio-plugins/studio"
TD = os.environ.get("TD", "titles"); T = TD if TD.startswith("/") else f"{SP}/{TD}"
G_ = "/home/user/kannada-audio-plugins/video/growth"
cfg = json.load(open(f"{W}/" + os.environ.get("EJ", "edit.json")))
parts, titles, words = cfg["parts"], cfg["titles"], cfg.get("words", [])
MAXGAP = float(os.environ.get("MAXGAP", "2.2"))

def dur(f): return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout)
def scenes(f):
    r = subprocess.run(["ffmpeg","-i",f,"-vf","select='gt(scene,0.3)',showinfo","-f","null","-"],capture_output=True,text=True).stderr
    return [float(x) for x in re.findall(r"pts_time:([0-9.]+)", r)]

os.makedirs(f"{W}/tight", exist_ok=True)
segstart = []
for pk, (name, segs, sp) in enumerate(parts):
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
                    f"{W}/tight/{pk}_{name}.mp4"], check=True)
names = [f"{i}_{p[0]}" for i, p in enumerate(parts)]
D = [dur(f"{W}/tight/{n}.mp4") for n in names]
X = 0.25
off = [0.0]
for d in D[:-1]: off.append(off[-1] + d - X)
total = off[-1] + D[-1]
gt = lambda pi, si, t: off[pi] + segstart[pi][si] + t

# ---- beats: cuts + punch words, gaps filled to <= MAXGAP
cuts = [off[i] + X / 2 for i in range(1, len(names))]
for i, n in enumerate(names):
    cuts += [off[i] + s for s in scenes(f"{W}/tight/{n}.mp4") if 0.3 < s < D[i] - 0.3]
cuts = sorted(cuts)
wt = [(txt, gt(pi, 0, t)) for txt, pi, t in words if gt(pi, 0, t) < total - 4.8]   # keep clear of the save overlay
beats = sorted(set([0.0] + [round(c, 2) for c in cuts] + [round(t, 2) for _, t in wt] + [round(total, 2)]))
bb = [beats[0]]
for x in beats[1:]:
    if x - bb[-1] < 0.6: continue
    bb.append(x)
fill = [bb[0]]
for x in bb[1:]:
    gap = x - fill[-1]; n = int(gap // MAXGAP + (1 if gap % MAXGAP > 1e-6 else 0))
    for k in range(1, n): fill.append(fill[-1] + gap / n if k == 1 else fill[-1] + gap / n)
    fill.append(x)
beats = fill
# zoom: even segments push 1.00->1.07, odd segments punch to 1.12 and drift to 1.05
expr = "1"
for i in range(len(beats) - 2, -1, -1):
    a, b = beats[i], beats[i + 1]
    p = f"(t-{a:.3f})/{b - a:.3f}"
    z = f"(1+0.07*{p})" if i % 2 == 0 else f"(1.12-0.07*{p})"
    expr = f"if(lt(t,{b:.3f}),{z},{expr})"
ZOOM = f"scale=w='2*trunc(540*({expr}))':h='2*trunc(960*({expr}))':eval=frame:flags=bicubic,crop=1080:1920"

# ---- punch-word images
WD = f"{W}/words"; os.makedirs(WD, exist_ok=True)
if wt: subprocess.run(["node", f"{G_}/words.js", WD, json.dumps([w for w, _ in wt], ensure_ascii=False)], check=True)

G = "scale=-2:1920:flags=lanczos,crop=1080:1920,eq=contrast=1.04:saturation=1.07,colorbalance=rs=0.02:gs=0.005:bs=-0.025:rm=0.015:bm=-0.015,unsharp=5:5:0.45,format=yuv420p,settb=AVTB,fps=24"
N = len(names)
f = [f"[{i}:v]{G}[g{i}]" for i in range(N)]
prev = "g0"
for i in range(1, N):
    f.append(f"[{prev}][g{i}]xfade=transition=fade:duration={X}:offset={off[i]:.4f}[x{i}]"); prev = f"x{i}"
f.append(f"[{prev}]vignette=angle=PI/5.5,{ZOOM},setsar=1[vg]")
cur = "vg"; idx = N; tl = []
for k, (png, pi, si, t, show) in enumerate(titles):
    st = gt(pi, si, t)
    if show is None:
        f.append(f"[{idx}:v]format=rgba,fade=t=in:st=0:d=0.5:alpha=1,setpts=PTS+{st:.3f}/TB[t{k}]")
    else:
        f.append(f"[{idx}:v]format=rgba,fade=t=in:st=0:d=0.3:alpha=1,fade=t=out:st={show}:d=0.3:alpha=1,setpts=PTS+{st:.3f}/TB[t{k}]")
    f.append(f"[{cur}][t{k}]overlay=eof_action=pass[o{k}]"); cur = f"o{k}"; idx += 1
    tl.append((png, round(st, 2)))
WSHOW = 1.15
for k, (txt, st) in enumerate(wt):
    nxt = wt[k + 1][1] if k + 1 < len(wt) else total
    show = max(0.5, min(WSHOW, nxt - st - 0.1))
    f.append(f"[{idx}:v]format=rgba,setpts=PTS+{st:.3f}/TB[wb{k}]"); idx += 1      # big pop frame
    f.append(f"[{cur}][wb{k}]overlay=eof_action=pass:enable='between(t,{st:.3f},{st + 0.09:.3f})'[pb{k}]")
    f.append(f"[{idx}:v]format=rgba,fade=t=out:st={show - 0.12:.3f}:d=0.12:alpha=1,setpts=PTS+{st:.3f}/TB[wn{k}]"); idx += 1
    f.append(f"[pb{k}][wn{k}]overlay=eof_action=pass:enable='between(t,{st + 0.09:.3f},{st + show:.3f})'[pw{k}]"); cur = f"pw{k}"
f.append(f"[{cur}]fade=t=in:st=0:d=0.4,fade=t=out:st={total-0.8:.3f}:d=0.8,format=yuv420p[v]")
# ---- audio + sfx
for i in range(N): f.append(f"[{i}:a]aresample=48000[a{i}]")
prev = "a0"
for i in range(1, N):
    f.append(f"[{prev}][a{i}]acrossfade=d={X}:c1=tri:c2=tri[b{i}]"); prev = f"b{i}"
f.append(f"[{prev}]highpass=f=60,acompressor=threshold=-20dB:ratio=2.5:attack=15:release=200:makeup=1.5[dlg]")
sfx = [("whoosh", max(0, c - 0.2), 0.22) for c in cuts] + [("pop", t, 0.30) for _, t in wt]
mix = ["[dlg]"]
for k, (nm, t, vol) in enumerate(sfx):
    f.append(f"[{idx}:a]volume={vol},adelay={int(t * 1000)}|{int(t * 1000)},apad=whole_dur={total:.3f}[s{k}]"); idx += 1
    mix.append(f"[s{k}]")
f.append(f"{''.join(mix)}amix=inputs={len(mix)}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11,afade=t=in:st=0:d=0.2,afade=t=out:st={total-1.1:.3f}:d=1.1,aresample=48000[a]")

cmd = ["ffmpeg","-v","error","-y"]
for n in names: cmd += ["-i", f"{W}/tight/{n}.mp4"]
for png, *_ in titles: cmd += ["-loop","1","-t","12","-i",f"{T}/{png}.png"]
for k in range(len(wt)): cmd += ["-loop","1","-t","0.2","-i",f"{WD}/w{k}b.png","-loop","1","-t","2","-i",f"{WD}/w{k}.png"]
for nm, *_ in sfx: cmd += ["-i", f"{G_}/sfx/{nm}.wav"]
out = f"{W}/{OUT}-1080x1920.mp4"
cmd += ["-filter_complex",";".join(f),"-map","[v]","-map","[a]","-c:v","libx264","-preset","slow","-crf","19","-maxrate","8000k","-bufsize","14000k",
        "-profile:v","high","-pix_fmt","yuv420p","-r","24","-c:a","aac","-b:a","192k","-ar","48000","-movflags","+faststart","-t",f"{total:.3f}",out]
subprocess.run(cmd, check=True)
gaps = [round(b - a, 2) for a, b in zip(beats, beats[1:])]
print("total", round(total, 2), "beats", len(beats), "max gap", max(gaps), "cuts", len(cuts), "words", len(wt), "titles", tl)
