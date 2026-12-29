from dv2 import *
T=init('N')
def frame(n):
    k=Kadr(n);t=k.t;f=k.img;(P,rt)=T.bra(t);i=k.i
    for u,y in zip(T.UD,T.W_): f=dymm(k,f,(T.XB,y-.3,1.6),u,14,1.8,(.8,.72,.68),1.1);f=isk(k,f,(T.XB,y-.3,1.7),u,34,1.)
    d=t-T.TL
    if d<0: f=kopot(k,f,lambda q:T.bra(q)[0],max(0,t-.6),t,.6,.05,(.95,.9,.95));g=A(WOW,cl=.36+.06*abs(s_(t*20)))
    else: g=A(CALM,U=.29,D=.27,cl=.02,lid=.0,mw=.14) if d<1.4 else blink(A(CALM,U=.28,D=.25,cl=.02,lid=.2,mw=.13,yaw=.15*s_(t*2)),t)
    x,y,z,p=k.P(P)
    if d<0: X=(P[0]-.6,P[1]+.5,P[2]);a,b,q,pp=k.P(X);f=k.za(f,lambda w:spr(w,'bazuka',a,b,pp*1.0,90,an=t*7),q)
    f=sh2(k,f,'br',g,P,.42,.3,rot=rt if d<0 else .05*s_(d*9)*math.exp(-d),sq=.34*math.exp(-max(0,d)*5) if d>0 else 0,S=ST(t,2.2 if d<0 else 1.),capj=.4 if d<0 else .5*max(0,s_(d*6))*math.exp(-d*3),post=lambda c,X,Y,R:gari(c,X,Y,R,.6),**RIM)
    f=isk(k,f,(T.XB,T.LY+.3,2.3),T.TL,50,1.2)
    if d>.2: f=zvezdy(f,x,y-r_*p if 0 else y-.62*p,.42*p,t)
    if d<0: f=linii(f,t,x,y,30,.22)
    return fin(f,k.f,4,1049000+k.f*300,3780000+k.f*20000)
if __name__=='__main__': main(frame)
