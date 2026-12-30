# smaz.py — кадры, смазанные на склейке камеры, заменить соседним чётким: печатает {сцена:{кадр:замена}}
import cv2,json,os,importlib,sys
sys.path.insert(0,'/home/claude/gta');import plan2,plan3
def v(p): return cv2.Laplacian(cv2.resize(cv2.imread(p,0),(960,540)),cv2.CV_32F).var()
O={};sp=[(n,p,a,b,n) for n,p,a,b in plan2.PL if '/cn_' in p and n!='P']+[(n,p,a,b,n.replace('b','')) for n,p,a,b in plan3.PL if n!='MN']+[('P','/home/claude/cn_P',0,741,None)]
for n,p,a,b,m in sp:
    if m is None: import pog_t as T_
    else: T_=importlib.import_module('s_%s_t'%m)
    for c in getattr(T_,'CUT',[])[1:-1]:
        k=round(c*30)
        if not a+3<k<b-4: continue
        F=[k+i for i in range(-3,5)];q=[v('%s/%05d.jpg'%(p,i)) for i in F]
        for i in range(1,7):
            if q[i]<.55*min(q[i-1] if q[i-1]>q[i]*1.05 else 1e9,q[i+1] if q[i+1]>q[i]*1.05 else 1e9) and q[i]<.6*max(q[i-1],q[i+1]) and abs(F[i]-c*30)<=1.6: O.setdefault(n,{})[F[i]]=F[i]+1 if F[i]>=c*30-.6 else F[i]-1
json.dump(O,open('/home/claude/gta/smaz.json','w'));print({k:len(v) for k,v in O.items()},O.get('Q8'),O.get('R2'))
