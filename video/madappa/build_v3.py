import subprocess, json, re
L={}
for ln in open('lines.txt'):
    if ln.startswith('#') or not ln.strip(): continue
    k,c,a,b=ln.split(); L[k]=(c,float(a),float(b))
parts=[
 ['m1:0:2.04','P1','A1','A2'],
 ['A3','m2:4.58:6.9','P2','A4'],
 ['A5','m3:4.58:8.2','A6','P3'],
 ['A7','m4:4.04:7.04','A8','m4:10.37:12.37','P4'],
 ['A9','m5:4.42:6.9','P5','m5:8.9:11.4','A10'],
 ['A11','m6:4.37:7.2','P6','A12'],
 ['A13','m7:4.0:6.5','A14','m7:10.7:13.04','P7'],
 ['P8','A15','m8:7.875:9.71','P9'],
]
order=['P1','A1','A2','A3','P2','A4','A5','A6','P3','A7','A8','P4','A9','P5','A10','A11','P6','A12','A13','A14','P7','P8','A15','P9']
cue={}; E={"parts":[],"titles":[]}; starts={}
for i,p in enumerate(parts):
    segs=[];t=0
    for s in p:
        if s in L: c,a,b=L[s]; cue[s]=(i,t+0.1,t+(b-a)-0.1); starts[s]=t
        else: c,a,b=s.split(':'); a,b=float(a),float(b)
        segs.append(f'{c}:{a}:{b}'); t+=b-a
    out=f'v3_{i+1}.mp4'
    subprocess.run(['python3','splice.py',out,*segs],check=True)
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',out],capture_output=True,text=True).stdout)
    E["parts"].append([f'v3_{i+1}',[[0.0,round(d-0.05,3)]],1.0])
E["titles"]=[["open",0,0,0.2,1.8],["c1",0,0,round(starts['A1']+0.1,2),3.8]]+[[f"c{k}",k-1,0,0.3,3.8] for k in range(2,8)]+[["end",7,0,round(starts['P9']+0.3,2),None]]
json.dump(E,open('edit.json','w'))
json.dump({k:cue[k] for k in order},open('cues_v3.json','w'))
print(E)
