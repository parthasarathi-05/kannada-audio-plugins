import subprocess
parts = {
 "k1v5": [(0,6.3),(7.0,13.0)],
 "k2v5": [(0,3.1),(4.5,11.4),(12.0,13.4)],
 "k3v5": [(1.6,7.2),(7.5,12.6)],
 "k4v5": [(0,2.9),(4.0,6.9),(8.0,10.8),(11.5,13.0)],
 "k5v5": [(0,6.4),(7.5,9.9),(11.5,13.3)],
 "k6c":  [(0.5,4.7),(7.3,10.375)],
}
for name, segs in parts.items():
    f=[]; ins=""
    for i,(a,b) in enumerate(segs):
        d=b-a
        f.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}]")
        f.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.04,afade=t=out:st={d-0.06:.3f}:d=0.06[a{i}]")
        ins+=f"[v{i}][a{i}]"
    f.append(f"{ins}concat=n={len(segs)}:v=1:a=1[v][a]")
    cmd=["ffmpeg","-v","error","-y","-i",f"{name}.mp4","-filter_complex",";".join(f),"-map","[v]","-map","[a]","-c:v","libx264","-preset","slow","-crf","14","-r","24","-pix_fmt","yuv420p","-c:a","aac","-b:a","256k","-ar","48000",f"tight/{name}.mp4"]
    subprocess.run(cmd,check=True)
    out=subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"tight/{name}.mp4"],capture_output=True,text=True).stdout.strip()
    print(name, out)
