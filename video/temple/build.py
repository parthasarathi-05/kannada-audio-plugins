import subprocess
parts = {
 "t1": [(0.0,3.85),(4.0,8.2),(8.3,10.6),(11.8,13.4)],
 "t2": [(0.0,4.9),(5.0,8.2),(8.3,12.95),(13.05,14.6)],
 "t3": [(0.0,4.15),(4.6,7.15),(7.25,11.45),(11.55,13.6)],
 "t4": [(0.0,4.7),(5.0,7.5),(7.65,11.65),(11.75,13.4)],
 "t5": [(0.0,3.3),(3.45,7.3),(7.45,11.2),(11.3,15.0)],
}
import os, sys
if not os.path.exists("t5.mp4") or "--preview" in sys.argv: parts.pop("t5")
def dur(f): return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout)
segstart={}
for name, segs in parts.items():
    f=[]; ins=""; acc=0; starts=[]
    for i,(a,b) in enumerate(segs):
        d=b-a; starts.append(acc); acc+=d
        f.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}]")
        f.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.04,afade=t=out:st={d-0.06:.3f}:d=0.06[a{i}]")
        ins+=f"[v{i}][a{i}]"
    segstart[name]=starts
    f.append(f"{ins}concat=n={len(segs)}:v=1:a=1[v][a]")
    subprocess.run(["ffmpeg","-v","error","-y","-i",f"{name}.mp4","-filter_complex",";".join(f),"-map","[v]","-map","[a]","-c:v","libx264","-preset","slow","-crf","14","-r","24","-pix_fmt","yuv420p","-c:a","aac","-b:a","256k","-ar","48000",f"tight/{name}.mp4"],check=True)
names=list(parts)
D=[dur(f"tight/{n}.mp4") for n in names]
X=0.25
off=[0.0]
for d in D[:-1]: off.append(off[-1]+d-X)
total=off[-1]+D[-1]
T="/home/user/kannada-audio-plugins/studio/titles_temple"
G="scale=-2:1920:flags=lanczos,crop=1080:1920,eq=contrast=1.04:saturation=1.07,colorbalance=rs=0.02:gs=0.005:bs=-0.025:rm=0.015:bm=-0.015,unsharp=5:5:0.45,format=yuv420p,settb=AVTB,fps=24"
N=len(names)
f=[f"[{i}:v]{G}[g{i}]" for i in range(N)]
prev="g0"
for i in range(1,N):
    f.append(f"[{prev}][g{i}]xfade=transition=fade:duration={X}:offset={off[i]:.4f}[x{i}]"); prev=f"x{i}"
f.append(f"[{prev}]vignette=angle=PI/5.5[vg]")
s1=off[1]+segstart["t2"][2]+0.1
s2=off[2]+0.2
s3=off[3]+0.2
endt=(off[4]+segstart["t5"][3]+0.2) if len(parts)==5 else total+5
tit=[(N,0.25,2.6),(N+1,s1,2.6),(N+2,s2,2.4),(N+3,s3,2.4)]
for idx,st,fo in tit:
    f.append(f"[{idx}:v]format=rgba,fade=t=in:st=0:d=0.35:alpha=1,fade=t=out:st={fo}:d=0.35:alpha=1,setpts=PTS+{st:.3f}/TB[t{idx}]")
f.append(f"[{N+4}:v]format=rgba,fade=t=in:st=0:d=0.5:alpha=1,setpts=PTS+{endt:.3f}/TB[t{N+4}]")
cur="vg"
for idx in range(N,N+5):
    f.append(f"[{cur}][t{idx}]overlay=eof_action=pass[o{idx}]"); cur=f"o{idx}"
f.append(f"[{cur}]fade=t=in:st=0:d=0.4,fade=t=out:st={total-0.8:.3f}:d=0.8,format=yuv420p[v]")
for i in range(N): f.append(f"[{i}:a]aresample=48000[a{i}]")
prev="a0"
for i in range(1,N):
    f.append(f"[{prev}][a{i}]acrossfade=d={X}:c1=tri:c2=tri[b{i}]"); prev=f"b{i}"
f.append(f"[{prev}]highpass=f=60,acompressor=threshold=-20dB:ratio=2.5:attack=15:release=200:makeup=1.5,loudnorm=I=-14:TP=-1.5:LRA=11,afade=t=in:st=0:d=0.2,afade=t=out:st={total-1.1:.3f}:d=1.1,aresample=48000[a]")
cmd=["ffmpeg","-v","error","-y"]
for n in names: cmd+=["-i",f"tight/{n}.mp4"]
for t in ["open","s1","s2","s3","end"]: cmd+=["-loop","1","-t","9","-i",f"{T}/{t}.png"]
cmd+=["-filter_complex",";".join(f),"-map","[v]","-map","[a]","-c:v","libx264","-preset","slow","-crf","19","-maxrate","8000k","-bufsize","14000k","-profile:v","high","-pix_fmt","yuv420p","-r","24","-c:a","aac","-b:a","192k","-ar","48000","-movflags","+faststart","-t",f"{total:.3f}","gowris-kitchen-hanuman-temple-1080x1920.mp4" if len(parts)==5 else "gowris-kitchen-hanuman-temple-preview.mp4"]
subprocess.run(cmd,check=True)
print("parts",[round(d,2) for d in D],"offsets",[round(o,2) for o in off],"total",round(total,2),"titles",round(s1,2),round(s2,2),round(s3,2),round(endt,2))
