import subprocess
names=["k1v5","k2v5","k3v5","k4v5","k5v5","k6c"]
dur=[float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"{n}.mp4"],capture_output=True,text=True).stdout) for n in names]
X=0.25
off=[0.0]
for d in dur[:-1]: off.append(off[-1]+d-X)
total=off[-1]+dur[-1]
T="/home/user/kannada-audio-plugins/studio/titles_v3"
G="scale=1920:-2:flags=lanczos,crop=1920:1080,eq=contrast=1.04:saturation=1.07,colorbalance=rs=0.02:gs=0.005:bs=-0.025:rm=0.015:bm=-0.015,unsharp=5:5:0.45,format=yuv420p,settb=AVTB,fps=24"
f=[f"[{i}:v]{G}[g{i}]" for i in range(6)]
prev="g0"
for i in range(1,6):
    f.append(f"[{prev}][g{i}]xfade=transition=fade:duration={X}:offset={off[i]-0:.4f}[x{i}]"); prev=f"x{i}"
f.append(f"[{prev}]vignette=angle=PI/5.5[vg]")
# titles: (input index, start, fade-out start)
wave=off[5]+4.2
tit=[(6,0.3,2.3),(7,off[0]+6.5,3.2),(8,off[1]+0.25,2.8),(9,off[2]+0.25,2.8),(10,off[3]+0.25,2.8)]
for idx,st,fo in tit:
    f.append(f"[{idx}:v]format=rgba,fade=t=in:st=0:d=0.4:alpha=1,fade=t=out:st={fo}:d=0.4:alpha=1,setpts=PTS+{st:.3f}/TB[t{idx}]")
f.append(f"[11:v]format=rgba,fade=t=in:st=0:d=0.6:alpha=1,setpts=PTS+{wave:.3f}/TB[t11]")
cur="vg"
for idx in [6,7,8,9,10,11]:
    f.append(f"[{cur}][t{idx}]overlay=eof_action=pass[o{idx}]"); cur=f"o{idx}"
f.append(f"[{cur}]fade=t=in:st=0:d=0.5,fade=t=out:st={total-1.0:.3f}:d=1.0,format=yuv420p[v]")
for i in range(6): f.append(f"[{i}:a]aresample=48000[a{i}]")
prev="a0"
for i in range(1,6):
    f.append(f"[{prev}][a{i}]acrossfade=d={X}:c1=tri:c2=tri[b{i}]"); prev=f"b{i}"
f.append(f"[{prev}]highpass=f=60,acompressor=threshold=-20dB:ratio=2.5:attack=15:release=200:makeup=1.5,loudnorm=I=-14:TP=-1.5:LRA=11,afade=t=in:st=0:d=0.3,afade=t=out:st={total-1.3:.3f}:d=1.3,aresample=48000[a]")
cmd=["ffmpeg","-v","error","-y"]
for n in names: cmd+=["-i",f"{n}.mp4"]
for t in ["open","place","cane","t1","t2","end"]: cmd+=["-loop","1","-t","5","-i",f"{T}/{t}.png"]
cmd+=["-filter_complex",";".join(f),"-map","[v]","-map","[a]","-c:v","libx264","-preset","slow","-crf","19","-maxrate","8000k","-bufsize","14000k","-profile:v","high","-pix_fmt","yuv420p","-r","24","-c:a","aac","-b:a","192k","-ar","48000","-movflags","+faststart","-t",f"{total:.3f}","../gowris-kitchen-intro-1080p.mp4"]
subprocess.run(cmd,check=True)
print("offsets",[round(o,2) for o in off],"total",round(total,2),"wave",round(wave,2))
