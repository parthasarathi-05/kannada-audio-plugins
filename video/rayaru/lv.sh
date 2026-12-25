# loudness per 0.1s
ffmpeg -v error -i "$1" -ac 1 -ar 1000 -f s16le - | python3 -c "
import sys,struct,math
d=sys.stdin.buffer.read();n=len(d)//2;a=struct.unpack('<%dh'%n,d)
print(' '.join('%d'%(20*math.log10((math.sqrt(sum(x*x for x in a[i:i+100])/100) or 1)/32768)) for i in range(0,n-99,100)))"
