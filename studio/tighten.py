# Cut long pauses out of clips (speech keeps its normal 1.0x speed) and remap lines.json.
# usage: python3 tighten.py <dir> <clip> [<clip>...]   (originals kept in <dir>/full/)
import json,os,re,subprocess,sys
d=sys.argv[1];clips=sys.argv[2:]
os.makedirs(f'{d}/full',exist_ok=True)
L=json.load(open(f'{d}/lines.json'))
def dur(f):return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
for c in clips:
    src=f'{d}/full/{c}.mp4'
    if not os.path.exists(src):os.rename(f'{d}/{c}.mp4',src)
    D=dur(src)
    out=subprocess.run(['ffmpeg','-hide_banner','-i',src,'-af','highpass=f=200,lowpass=f=3500,silencedetect=n=-30dB:d=0.45','-f','null','-'],capture_output=True,text=True).stderr
    st=[float(x) for x in re.findall(r'silence_start: ([0-9.]+)',out)];en=[float(x) for x in re.findall(r'silence_end: ([0-9.]+)',out)]
    lines=[l for l in L['L'] if l[0]==c]
    tail=1.2 if c=='end1' else 0.3
    cuts=[]
    for s,e in zip(st,en+[D]*(len(st)-len(en))):
        # never cut inside a subtitle line
        if any(l[1]<e and l[2]>s and not (l[1]>=s or l[2]<=e) for l in lines): continue
        if e>=D-0.05: a,b=s+tail,D
        elif s<=0.05: a,b=0,max(0,e-0.12)
        else: a,b=s+0.12,e-0.12
        if b-a>0.15: cuts.append((a,b))
    keep=[];t=0
    for a,b in cuts:
        if a>t: keep.append((t,a))
        t=b
    if t<D: keep.append((t,D))
    def m(x):
        o=0
        for a,b in keep:
            if x<=b: return o+max(0,x-a)
            o+=b-a
        return o
    for l in lines: l[1],l[2]=round(m(l[1]),2),round(m(l[2]),2)
    fc=''.join(f'[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={max(0,b-a-0.04):.3f}:d=0.04[a{i}];' for i,(a,b) in enumerate(keep))
    fc+=''.join(f'[v{i}][a{i}]' for i in range(len(keep)))+f'concat=n={len(keep)}:v=1:a=1[v][a]'
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-filter_complex',fc,'-map','[v]','-map','[a]','-c:v','libx264','-crf','16','-r','24','-c:a','aac','-b:a','192k',f'{d}/{c}.mp4'],check=True)
    print(c,f'{D:.2f} -> {dur(f"{d}/{c}.mp4"):.2f}',[(round(a,2),round(b,2)) for a,b in cuts])
json.dump(L,open(f'{d}/lines.json','w'),ensure_ascii=False)
