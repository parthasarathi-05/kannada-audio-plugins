import json,sys
d=json.load(open('lines.json'));O=d['O'];K=float(sys.argv[1]) if len(sys.argv)>1 else 1
def ts(t):t/=K;ms=round(t*1000);return f"00:{ms//60000:02}:{ms//1000%60:02},{ms%1000:03}"
for suf,f in [('kn',lambda k,e:k),('en',lambda k,e:e),('kn-en',lambda k,e:k+'\n'+e)]:
    open(f'gowris-kitchen-sankranti.{suf}.srt','w').write('\n\n'.join(f"{i+1}\n{ts(O[p]+a)} --> {ts(O[p]+b)}\n{f(k,e)}" for i,(p,a,b,k,_,e) in enumerate(d['L']))+'\n')
