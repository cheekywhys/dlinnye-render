from dv2 import *
from s_K_2 import ogonek
T=init('O')
def frame(n):
    k=Kadr(n);t=k.t;f=k.img;h=T.hero(t);i=k.i
    for j,x in enumerate((-7.2,-4.2,-1.4,1.6,4.6,7.4)): f=ogonek(k,f,(x,12.6+.5*(j%2),.6),T.BO+.6,99,.85+.2*(j%3),j)
    f=babah(k,f,(0,11,3.2),T.BO,6.2,1,0);f=babah(k,f,(-4.6,10,2.),T.BO+.2,3.6,3);f=babah(k,f,(4.6,10,2.2),T.BO+.32,3.8,2);f=babah(k,f,(.5,11.5,3.5),T.BO+.75,3.4,4,0)
    if T.BO<=t<T.BO+.25: f=FL(f,max(0,1-(t-T.BO)/.2)*.7)
    if t>T.BO+.9: f=kopot(k,f,lambda q:(-3+6*((q*1.7)%1),12.5,2.+0*q),T.BO+.9,99.,1.7,.16,(.15,.12,.16))
    if h[0]<30:
        w=t<.55;G=dict(us=A(HA,yaw=.35,px=.5),br=A(WOW,cl=.3,yaw=.3),au=A(GRIN,mw=.36,yaw=.3));G['in']=A(WOW,cl=.2,yaw=.3)
        f=ekip(k,f,G,(0,0,0,0,0,0),T.mesto);f=kopot(k,f,lambda q:(T.hero(q)[0]-1.9,1.4,.3),.3,1.9,1.1,.06,(.86,.8,.82)) if t>.3 else f
    if t>2.1:                                                          # Германия выходит из дыма
        P,r=T.de(t);q=t-3.2;fl_=(1 if int(t*13)%7 else .15) if t<5.2 else 0
        g=A(CALM,U=.25,D=.23,yaw=.1) if t<3.6 else blink(A(SUS,U=.17,D=.18,bt=0,yaw=.35,px=.7,py=.1),t,.2) if t<4.4 else blink(A(CALM,U=.22,D=.20,yaw=-.35,px=-.7,py=.1),t,.2) if t<5.2 else A(CALM,U=.24,D=.22,yaw=.35,px=.7,py=.1)
        X=(P[0]+.72,P[1]-.12,P[2]+.12);x,y,z,p=k.P(X);an=-.12+.05*s_(t*3)
        if z>.7 and fl_: f=ov(f,lambda c:(c.save(),c.translate(x,y),c.rotate(an),c.move_to(.2*p,-.09*p),c.line_to(3.6*p,-.75*p),c.line_to(3.6*p,.75*p),c.line_to(.2*p,.09*p),c.close_path(),c.set_source_rgba(1,.96,.7,.34*fl_),c.fill(),c.restore()))
        f=sh2(k,f,'de',g,P,r,rot=.03*s_(t*5),S=ST(t,.5),post=lambda c,X_,Y_,R:gari(c,X_,Y_,R,1.),**RIC)
        if z>.7:
            f=k.za(f,lambda w:ov(w,lambda c:(c.translate(x,y),c.rotate(an),rr(c,-.24*p,-.06*p,.36*p,.12*p,.03*p),fs(c,'#2a2d48',.02*p),poly(c,[(.12*p,-.06*p),(.24*p,-.11*p),(.24*p,.11*p),(.12*p,.06*p)]),fs(c,'#ffcf3a',.02*p))),z-.3);f=ruki(f,[(x-.10*p,y+.02*p,.0014*p,-.2,1)])
            a,b,_,pp=k.P((P[0]-.70,P[1]-.12,P[2]+.22));f=ov(f,lambda c:(c.translate(a,b),c.rotate(-.10+.05*s_(t*2.5)),rr(c,-.15*pp,-.26*pp,.30*pp,.62*pp,.01*pp),fs(c,'#fffdf4',.018*pp),[(c.move_to(-.10*pp,(-.17+j*.075)*pp),c.line_to((.10-.03*(j%3))*pp,(-.17+j*.075)*pp),c.set_source_rgb(.25,.25,.35),c.set_line_width(.014*pp),c.stroke()) for j in range(6)]));f=ruki(f,[(a+.02*pp,b+.30*pp,.0014*pp,.2,-1)])
    return fin(f,k.f,4,1060000+k.f*300,4110000+k.f*30000)
if __name__=='__main__': main(frame)
