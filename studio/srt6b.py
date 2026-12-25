P1=10.375; P2=25.165; P3s=39.955-10.625; P4=44.12-14.79
L=[(0.2,3.1,"ಅಜ್ಜಿ, ಇವತ್ತು ಗುರುವಾರ! ರಾಯರ ಕಥೆ ಹೇಳಿ!","Ajji, today is Thursday! Tell me Rayaru's story!"),
(3.5,8.4,"ರಾಯರ ಮೊದಲ ಹೆಸರು ವೆಂಕಟನಾಥ. ಅವರ ಗುರುಗಳು ಸುಧೀಂದ್ರ ತೀರ್ಥರು.","Rayaru's first name was Venkatanatha. His guru was Sudhindra Tirtha."),
(P1+0.1,P1+2.85,"ವೆಂಕಟನಾಥ ಚಿಕ್ಕವರಿದ್ದಾಗ ಹೇಗಿದ್ರು ಅಜ್ಜಿ?","Ajji, what was Venkatanatha like as a child?"),
(P1+3.2,P1+8.4,"ಅವರು ಹುಟ್ಟಿದ್ದು ಭುವನಗಿರಿ ಅನ್ನೋ ಊರಲ್ಲಿ. ಅಪ್ಪ ತಿಮ್ಮಣ್ಣ ಭಟ್ಟರು, ಅಮ್ಮ ಗೋಪಿಕಾಂಬ.","He was born in a town called Bhuvanagiri. His father was Thimmanna Bhatta, his mother Gopikamba."),
(P1+10.8,P1+14.9,"ಚಿಕ್ಕಂದಿನಿಂದಲೇ ಚೆನ್ನಾಗಿ ವೀಣೆ ನುಡಿಸ್ತಿದ್ರು, ಓದೋದ್ರಲ್ಲೂ ಜಾಣ.","From childhood he played the veena beautifully, and was clever at studies too."),
(P2+0.1,P2+2.25,"ವೀಣೆನೂ ನುಡಿಸ್ತಿದ್ರಾ!","He played the veena too!"),
(P2+2.75,P2+8.2,"ಹೌದು ಮರಿ. ಮನೇಲಿ ಬಡತನ ಇದ್ರೂ, ಯಾವಾಗ್ಲೂ ನಗ್ತಾ, ದೇವರ ಧ್ಯಾನ ಮಾಡ್ತಿದ್ರು.","Yes, dear. Though the family was poor, he was always smiling and meditating on God."),
(P2+11.25,P2+14.85,"ಅವರ ಪಾಂಡಿತ್ಯ ನೋಡಿ, ಗುರುಗಳು ತುಂಬಾ ಖುಷಿಪಟ್ರು.","Seeing his learning, the guru was very happy."),
(P3s+10.7,P3s+14.7,"ವೆಂಕಟನಾಥನೇ ಮುಂದಿನ ಸ್ವಾಮಿಗಳು ಆಗ್ಬೇಕು ಅಂತ ಗುರುಗಳ ಆಸೆ.","The guru wished that Venkatanatha would become the next swamiji."),
]
import re
old=open('gowris-kitchen-rayara-kathe-6-subtitles-kn.srt').read().strip().split('\n\n')
olde=open('gowris-kitchen-rayara-kathe-6-subtitles-en.srt').read().strip().split('\n\n')
def pt(s):h,m,r=s.split(':');sec,ms=r.split(',');return int(m)*60+int(sec)+int(ms)/1000
for bk,be in zip(old[3:],olde[3:]):
    a=bk.split('\n'); b=be.split('\n'); t0,t1=[pt(x) for x in a[1].split(' --> ')]
    L.append((t0+P4,t1+P4,' '.join(a[2:]),' '.join(b[2:])))
def ts(t):ms=round(t*1000);return f"00:{ms//60000:02}:{ms//1000%60:02},{ms%1000:03}"
for suf,f in [('kn',lambda k,e:k),('en',lambda k,e:e),('kn-en',lambda k,e:k+'\n'+e)]:
    open(f'gowris-kitchen-rayara-kathe-6-subtitles-{suf}.srt','w').write('\n\n'.join(f"{i+1}\n{ts(a)} --> {ts(b)}\n{f(k,e)}" for i,(a,b,k,e) in enumerate(L))+'\n')
