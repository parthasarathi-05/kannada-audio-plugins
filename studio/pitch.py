import subprocess,numpy as np,sys
a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",sys.argv[1],"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32)
for s in np.arange(0,15,0.25):
    x=a[int(s*16000):int(s*16000)+4000]; r=np.sqrt((x**2).mean())
    fs=[]
    for k0 in range(0,4000-800,400):
        y=x[k0:k0+800]-x[k0:k0+800].mean()
        if np.sqrt((y**2).mean())<0.02: continue
        c=np.correlate(y,y,'full')[799:]; k=32+np.argmax(c[32:200])
        if c[k]>0.3*c[0]: fs.append(16000/k)
    print(f"{s:5.2f} rms={r:.3f} f0={int(np.median(fs)) if fs else '-'}")
