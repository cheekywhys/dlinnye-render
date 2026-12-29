from dv2 import *
T=init('A')
def frame(n):
    k=Kadr(n);t=k.t;f=k.img;h=T.hero(t);b=T.bra(t);s=T.sejf(t)
    f=babah(k,f,(0,11.2,3.4),T.BO,5.2,1,0);f=babah(k,f,(-3.4,8.5,1.8),T.BO+.17,2.6,3,0);f=babah(k,f,(3.4,8.5,1.8),T.BO+.25,2.6,2,0)
    f=babah(k,f,(4.6,9.5,2.2),1.42,2.2,4)
    def bra_(f):
        if b is None: return f
        if s is not None: f=trosik(k,f,(b[0],b[1],b[2]+.25),tm(s,(0,-.95,1.05)),.1)
        f=trosik(k,f,lok_((0,2.45,.75),h),(b[0],b[1],b[2]+.25),.2);f=sh2(k,f,'br',A(WOW,cl=.22+.16*abs(s_(t*9)),yaw=.25*s_(t*3),px=.4*s_(t*3)),b,.42,rot=(t-.62)*8.4 if t<1.37 else .25*s_(t*7),S=ST(t,2.),capj=.2,**RIM);return ruk(k,f,[((b[0]-.30,b[1]-.30,b[2]+.30),-.4,-1,.0013),((b[0]+.30,b[1]+.10,b[2]+.32),.4,1,.0013)],.55)
    far=b is not None and h is not None and k.P(b)[2]>k.P(h[:3])[2]
    if far: f=bra_(f)
    if h is not None:
        G=dict(us=A(HA,yaw=.1*s_(t*2),cl=.2 if t<1.3 else .08),au=A(GRIN,mw=.36,yaw=-.2));G['in']=A(HA,yaw=.2) if t<1.6 else A(WOW,yaw=.4,px=.6);f=ekip(k,f,G,h,T.mesto);f=rul_(k,f,h)
    if not far: f=bra_(f)
    f=isk(k,f,(-.6,1.0,.1),1.22,60,1.3);f=isk(k,f,(.6,1.0,.1),1.22,60,1.3);f=isk(k,f,(0,.5,.1),1.66,70,1.4)
    f=dymm(k,f,(0,2.,.3),1.22,10,1.4,(.8,.72,.7),.9);f=baks(k,f,(0,9.5,2.5),T.BO,150,9.,4.6,2,-6.);f=baks(k,f,(0,3,1.),1.22,40,5.,3.4,4,-3.)
    f=kopot(k,f,lambda q:(*T.put_(q)[:2],.25),1.6,3.2,.6,.07,(.86,.82,.90)) if t>1.6 else f
    f=FL(f,max(0,1-(t-T.BO)/.14)*.75) if t>=T.BO else f
    return fin(f,k.f,0 if t<1.4 else 1,240000*ss(t,T.BO,1.2),1+int(t*3),new=-9 if t<1.4 else 1.4)
main(frame)
