# plan3.py — монтаж миссий 5–12: (сцена, папка кадров, с, по)
import importlib
R='/home/claude/cn_'
_F=[('Q1',0,498),('Q2',0,408),('Q3',0,1392),('Q4',0,552),('Q5',0,1608),('Q6',0,492),('S1',0,1200),('Q7',0,1875),('Q8',0,792),('Q9',0,1056),('R1',0,1512),('R2',0,558),('S2',0,1122),('R3',0,1386),('S3',0,1020),('R4',0,1242),('R5',0,864),('S4',0,996),('MN',0,270),('S4b',996,1800),('S5',0,1140),('S6',0,438)]
PL=[(n,R+n.replace('b',''),a,b) for n,a,b in _F]
OF={};o=0
for n,p,a,b in PL: OF[n]=(o-a)/30;o+=b-a
N=o;T=o/30
M=lambda q:importlib.import_module('s_%s_t'%q.replace('b',''))
def F(m,w):
    a,b=0.,m.KON
    for _ in range(40): c=(a+b)/2;(a,b)=(c,b) if m.mir(c)<w else (a,c)
    return a
AT={}
for n,p,a,b in PL:
    if n=='MN': continue
    m=M(n)
    for l,t in m.RC.items():
        if a/30<=t<b/30: assert l not in AT,l;AT[l]=t+OF[n]
if __name__=='__main__':
    import os
    print('кадров',N,'сек',T,'всего',T+5824/30)
    for n,p,a,b in PL: print(n,round(a/30+OF[n],2),sum(os.path.exists('%s/%05d.jpg'%(p,i)) for i in range(a,b)),'/',b-a)
