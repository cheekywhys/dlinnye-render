# smaz.py — кадры, смазанные на склейке камеры, заменить соседним чётким: печатает {сцена:{кадр:замена}}
import cv2,json,os,importlib,sys
sys.path.insert(0,'/home/claude/gta');import plan2,plan3
def v(p): return cv2.Laplacian(cv2.resize(cv2.imread(p,0),(960,540)),cv2.CV_32F).var()
O={};sp=[(n,p,a,b,n) for n,p,a,b in plan2.PL if '/cn_' in p and n!='P']+[(n,p,a,b,n.replace('b','')) for n,p,a,b in plan3.PL if n!='MN']+[('P','/home/claude/cn_P',0,741,None)]
for n,p,a,b,m in sp:
    if not os.path.exists('%s/%05d.jpg'%(p,b-1)): continue
    if m is None: import pog_t as T_
    else: T_=importlib.import_module('s_%s_t'%m)
    for c in getattr(T_,'CUT',[])[1:-1]:
        for k in(int(c*30)-1,int(c*30),int(c*30)+1,int(c*30)+2):      # окно смаза кадра ±.25/30 с захватило склейку
            if a<k<b-1 and k/30-.0088<c<=k/30+.0084: O.setdefault(n,{})[k]=k+1 if c<=k/30+1e-6 else k-1
import numpy as np
TM={}
for n,p,a,b in plan2.PL+plan3.PL:                                      # провалы в темноту на один-два кадра
    if not os.path.exists('%s/%05d.jpg'%(p,b-1)): print('нет',n);continue
    m=[cv2.imread('%s/%05d.jpg'%(p,i),cv2.IMREAD_REDUCED_GRAYSCALE_8).mean() for i in range(a,b)]
    for i in range(1,len(m)-1):
        w=np.median(m[max(0,i-6):i+7])
        if m[i]<.35*w and w>20: j=next((j for j in(i-1,i+1,i-2,i+2,i-3,i+3) if 0<=j<len(m) and m[j]>.6*w),i);O.setdefault(n,{})[a+i]=a+j;TM.setdefault(n,[]).append(a+i)
print('тёмные',TM)
json.dump(O,open('/home/claude/gta/smaz.json','w'));print({k:len(v) for k,v in O.items()},O.get('Q8'),O.get('R2'))
