from dv2 import *
T=init('J');AT.update({14:1.25,15:4.02})
def frame(n):
    k=Kadr(n);t=k.t;f=k.img;h=T.hero(t);i=k.i
    G=dict(us=tk(blink(A(CALM if t<2.6 else WOW,yaw=-.1,px=-.2,U=.22),t),14,k.f,.02,.36) if t<5.2 else A(HA,yaw=.1,cl=.15),br=A(WOW,cl=.10+.05*abs(s_(t*7)),yaw=.3*s_(t*2.3),px=.6*s_(t*2.3)))
    G['in']=A(SCARE,yaw=.3*s_(t*1.9+1),px=.6*s_(t*1.9+1))
    P,r,ro=T.au(t);g=A(SMI,yaw=-.1,px=-.2) if t<2.62 else A(GRIN,cl=.25) if t<T.PR1 else tk(A(SMI,yaw=.12,px=.25),15,k.f,.03,.38)
    def au_(f): return sh2(k,f,'au',g,P,r,.10,rot=ro+.04*s_(t*4),S=ST(t,1.3),post=(lambda c,X,Y,R:gari(c,X,Y,R,.25)) if t>T.PR1 else None,**RIC) if not T.PR1+.05<t<3.7 or 1 else f
    if t>2.62: f=au_(f)
    else: G['au']=g
    f=ekip(k,f,G,h,lambda n_,q:T.mesto(n_,q))
    f=isk(k,f,(T.AX,14.7,T.AZ),T.PR1,50,1.2);f=dymm(k,f,(T.AX,14.4,T.AZ),T.PR1,12,1.6,(.75,.6,.58),1.1)
    f=isk(k,f,(0,14.6,1.4),T.PR2,70,1.8);[f:=dymm(k,f,(x,14.2,.9),T.PR2+.02*j,12,2.2,(.75,.6,.58),1.2) for j,x in enumerate((-1.6,0,1.6))]
    f=kopot(k,f,lambda q:(.0,T.hero(q)[1]-2.,.25),.35,1.2,.9,.06,(.86,.82,.90)) if t<2.4 else f;f=kopot(k,f,lambda q:(.0,T.hero(q)[1]-2.4,.25),5.2,6.0,1.2,.06,(.86,.82,.90)) if t>5.2 else f
    for j in(0,1):
        P2_=T.kop_(j,t)
        if P2_ is not None: f=kopbal(k,f,P2_,t,j,g=A(WOW,cl=.2) if t>6 else ZLO)
    f=babah(k,f,(0,-3.2,1.2),6.55,2.2,2) if 0 else f
    return fin(f,k.f,4,770000+k.f*1000,1830000+k.f*30000)
main(frame)
