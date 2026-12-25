import sys,subprocess
# usage: splice.py out.mp4 file:start:end ...
out=sys.argv[1];segs=[a.split(':') for a in sys.argv[2:]]
inp=[];fc=[];n=len(segs)
for i,(f,s,e) in enumerate(segs):
    s,e=float(s),float(e);d=e-s
    inp+=['-ss',str(s),'-t',str(d),'-i',f+'.mp4']
    fc.append(f'[{i}:v]setpts=PTS-STARTPTS,fps=24,format=yuv420p[v{i}]')
    fc.append(f'[{i}:a]asetpts=PTS-STARTPTS,aresample=32000,afade=t=in:d=0.03,afade=t=out:st={d-0.04:.3f}:d=0.04[a{i}]')
fc.append(''.join(f'[v{i}][a{i}]' for i in range(n))+f'concat=n={n}:v=1:a=1[v][a]')
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',';'.join(fc),'-map','[v]','-map','[a]','-c:v','libx264','-crf','14','-c:a','aac','-b:a','192k',out],check=True)
print(out,subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',out],capture_output=True,text=True).stdout.strip())
