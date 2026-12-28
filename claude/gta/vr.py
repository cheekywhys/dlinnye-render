import json,re
b=open('/home/claude/gta/b1.py').read();AT={int(k):float(v) for k,v in re.findall(r'(\d+):([\d.]+)',b.split('AT.update({')[1].split('})')[0])};C=eval(re.search(r'^C=(\[.*?\])',b,re.M)[1])
L=json.load(open('/home/claude/gta/v/lines.json',encoding='utf8'))['lines'];import wave
DL={l['n']:(lambda w:w.getnframes()/w.getframerate())(wave.open('/home/claude/gta/v/'+l['file'])) for l in L if l['n'] in AT}
json.dump(dict(AT=AT,DL=DL,R=[['s%d'%(i+1),C[i],C[i+1]] for i in range(len(C)-1)]),open('/home/claude/gta/vr_b1.json','w'))
print(sorted((a,n,round(a+DL[n],2)) for n,a in AT.items()))
