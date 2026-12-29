from dvig2 import *
S=scena('Q2')
from dvig2 import T
def frame(n):
    k=Kadr(n);t=k.t;f=k.img;h=T.hero(t);P=(h[0],h[1],h[2]);r=.42
    # воздухоплаватель в корзине: Франция пьёт чай
    A_=T.st(1,t);
    if A_ is not None:
        with policaj('gb'): f=sh2(k,f,'gb',A(CALM,U=.27 if 4.8<t<6.4 else .2,D=.25 if 4.8<t<6.4 else .18,cl=.02,py=.5 if t>5.4 else 0),(A_[0],A_[1]+.1,A_[2]-1.05),.46,1.2,rot=.05*s_(t*2),S=ST(t,1.),**RIC)
    d=t-11.2
    g=A(WOW,cl=.34+.08*abs(s_(t*19)),yaw=.2*s_(t*5)) if t<3.4 else A(HA,yaw=.15*s_(t*2),px=.3) if t<5.2 else A(WOW,cl=.3) if t<6.2 else A(LAUGH) if t<8.6 else A(CALM,U=.29,D=.27,cl=.02,mw=.13) if t<9.9 else A(WOW,cl=.4)
    ro=t*7. if t<2.2 or 5.45<t<6.6 else .25*s_(t*3) if t<9.9 else -.2
    if 3.6<t<5.2:                                                    # машет рукой
        f=sh2(k,f,'us',g,P,r,.6,rot=ro,S=ST(t,3.),capj=.1,**RIM);w=.5*s_(t*14);f=ruk(k,f,[((P[0]+.45,P[1]-.1,P[2]+.85+.05*s_(t*14)),.3+w,1,.0016),((P[0]-.45,P[1]-.1,P[2]+.35),-.5,-1,.0014)],.5)
    elif d<0: f=sh2(k,f,'us',g,P,r,.6,rot=ro,S=ST(t,3.),capj=.12,**RIM)
    else: sq=.45*math.exp(-d*3)+.18;f=sh2(k,f,'us',A(CALM,U=.12,D=.25,lid=.4,cl=.02,mw=.2,ps=.05),(P[0],P[1],P[2]-.12*max(0,d-1.)),r*1.05,.8,rot=.02,sq=sq,S=ST(t,.3),**RIM);f=ov(f,lambda c:zvezdy_(c,k,P,r,t)) if 0 else f
    f=isk(k,f,(P[0],T.Yh(2.6)-2,23.2),2.6,60,1.5);f=dymm(k,f,(P[0],T.Yh(2.6)-2.5,23.2),2.6,14,2.,(.9,.8,.85),1.)
    if t<2.2 or 6.3<t<11.2: f=linii(f,t,960,540,22,.16)
    if d>=0: f=dymm(k,f,(P[0],P[1]+.6,P[2]+.4),11.2,14,1.6,(.95,.92,.9),1.1);f=isk(k,f,P,11.2,50,1.2);f=zvezdy(f,*k.P((P[0],P[1],P[2]+.9))[:2],k.P(P)[3]*.42,t) if d>.25 else f
    f=fin(f,k.f,4,1066000,4900000+t*51000)
    if d>.45:
        q=ss(d,.45,.8);g_=f.astype(np.float32);m=g_.mean(2,keepdims=True)*np.array([.86,.86,.92],np.float32)*.62;g_=g_*(1-q)+m*q;f=g_
    if d>.7:
        q=ss(d,.7,.95);s=mx(420,250,q)*(1+.012*max(0,d-.95));f=ov(f,lambda c:(c.rectangle(0,430,W,250),c.set_source_rgba(0,0,0,.42*q),c.fill(),nadpis(c,'WASTED',960,645,s,(.86,.10,.12),(.03,.01,.02),.10)))
    return np.clip(f,0,255).astype(np.uint8)
main(frame)
