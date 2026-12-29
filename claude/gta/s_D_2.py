from dv2 import *
T=init('D')
def frame(n):
    k=Kadr(n);t=k.t;f=k.img;h=T.hero(t)
    f=dymm(k,f,(0,11.,1.5),T.BO+.15,10,1.8,(.95,.85,.88),.8)
    if t>.12:
        G=dict(us=A(HA,cl=.2 if t<1 else .08),br=A(WOW,cl=.3+.1*abs(s_(t*9))),au=A(GRIN,mw=.36));G['in']=A(WOW,cl=.2);f=ekip(k,f,G,h,T.mesto);f=rul_(k,f,h)
    f=isk(k,f,(-.6,2.6,.1),1.04,60,1.2);f=isk(k,f,(.6,2.6,.1),1.04,60,1.2)
    T1=T.PAD+1.11;P=T.tm(T.ponch(T1),(0,0,.1));f=dymm(k,f,P,T1,14,2.4,(.95,.75,.85),1.1);f=kopot(k,f,lambda q:(*T.pt(q)[:2],.25),1.3,2.4,.5,.07,(.86,.82,.90)) if t>1.3 else f
    return fin(f,k.f,4,593000+k.f*3000,760000+k.f*22000)
main(frame)
