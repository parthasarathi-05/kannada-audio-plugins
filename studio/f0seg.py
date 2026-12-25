import subprocess,numpy as np,sys
def f0s(f,a,b):
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",str(a),"-t",str(b-a),"-i",f,"-ac","1","-ar","16000","-af","highpass=f=80,lowpass=f=1200","-f","f32le","-"],capture_output=True).stdout,np.float32)
    out=[]
    for i in range(0,len(x)-1024,320):
        y=x[i:i+1024];y=y-y.mean()
        if np.sqrt((y**2).mean())<0.03: continue
        c=np.correlate(y,y,'full')[1023:];lo,hi=16000//600,16000//100
        k=lo+np.argmax(c[lo:hi])
        if c[k]>0.5*c[0]: out.append(16000/k)
    return (round(float(np.median(out))) if out else None, len(out))
f=sys.argv[1]
for s in sys.argv[2:]:
    a,b=map(float,s.split('-')); print(s,f0s(f,a,b))
