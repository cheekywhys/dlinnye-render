# plan1.py — монтаж миссий 1–4: (модуль, с какой секунды, по какую)
import re,json,wave
PL=[('gm1',0,40.0),('b1',0,18.4),('gm2',0,20.3),('b1',18.4,26.0),('gm2',20.3,35.4),('b1',26.0,36.0),('gm2',35.4,46.7),('gm3',0,61.0),('gm4',0,52.0)]
FRM=[(m,round(b*30)-round(a*30),round(a*30)) for m,a,b in PL]
def at(m): s=open('/home/claude/gta/%s.py'%m).read();return {int(k):float(v) for k,v in re.findall(r'(\d+):([\d.]+)',s.split('AT.update({')[1].split('})')[0])}
AT={};o=0;OFF=[]
for m,n,s in FRM:
    OFF.append((m,s/30,n/30,o/30))
    for k,v in at(m).items():
        if s/30-.01<=v<(s+n)/30: AT[k]=round(v-s/30+o/30,3)
    o+=n
T=o/30
if __name__=='__main__':
    L=json.load(open('/home/claude/gta/v/lines.json',encoding='utf8'))['lines'];net=json.load(open('/home/claude/gta/v/net.json'));DL={}
    for l in L:
        if l['n'] in AT: w=wave.open('/home/claude/gta/v/'+l['file']);DL[l['n']]=w.getnframes()/w.getframerate()
    nv=[k for k in AT if k not in DL]
    for k in nv: DL[k]=net[str(k)]
    json.dump(dict(AT={k:v for k,v in AT.items() if k not in nv},DL=DL,R=[['x',0,T]]),open('/home/claude/gta/vr_f1.json','w'))
    print('план',','.join('%s:%d:%d'%q for q in FRM),'сек',T,'нет голоса',nv)
    S=sorted((a,k,a+DL[k]) for k,a in AT.items())
    for (a,k,e),(b,q,_) in zip(S,S[1:]):
        if b<e+.02: print('НАХЛЁСТ',k,q,round(e-b,2))
