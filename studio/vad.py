import sys,subprocess,numpy as np
f=sys.argv[1]
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16)/32768
w=800;r=[np.sqrt(np.mean(a[i:i+w]**2)) for i in range(0,len(a)-w,w)]
on=None;out=[]
for i,v in enumerate(r+[0]):
  t=i*0.05
  if v>0.07 and on is None: on=t;last=t
  elif v>0.07: last=t
  elif on is not None and t-last>0.35: out.append((round(on,2),round(last+0.05,2)));on=None
print(f,out)
