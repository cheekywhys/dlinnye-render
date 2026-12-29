from dv2 import *
T=init('F');AT.update({210:2.95,211:6.6})
def frame(n):
    k=Kadr(n);t=k.t;f=k.img;h=T.hero(t);P,r=T.de(t);i=k.i
    g=blink(A(SUS,U=.17,D=.18,bt=0,yaw=.3,px=.5),t,.3) if t<1.1 else A(WOW,cl=.25) if t<2.55 else tk(A(CALM,U=.20,D=.2,yaw=.12,px=.25,cl=.05+.10*abs(s_(t*11))*(t<4.7)),210,k.f,.02,.34) if t<6.4 else blink(A(SUS,U=.17,D=.18,bt=0,yaw=-.1 if i==2 else 0,px=-.2),t) if t<T.BAM else A(CALM,U=.27,D=.25,cl=.03)
    def de_(f):
        def usy(c,X,Y,R):                                              # глазурь на щеках
            if t>2.7:
                for a,b,q in((-.42,-.62,.13),(.45,-.55,.11),(-.1,-.30,.12),(.25,-.28,.08)): c.new_path();c.arc(X+a*R,Y+b*R,q*R,0,7);c.set_source_rgb(1,.45,.68);c.fill()
        f=sh2(k,f,'de',g,P,r,.3 if t>T.HOP else .12,rot=.10*s_(t*5) if t<T.BAM else (t-T.BAM)*8,S=ST(t,.8),post=usy,**RIC)
        if 2.7<t<T.BAM and i==1:
            for q in range(3): b=math.floor(t*5)/5-.2*q;f=isk(k,f,(P[0]-.3,P[1],P[2]-.3),b,8,.6,((1,.6,.75),(.9,.65,.35),(1,1,1)))
        return f
    if i==1: f=de_(f)
    else: f=de_(f)
    G=dict(us=blink(A(HA,yaw=.1*s_(t)),t),br=A(WOW,cl=.2+.1*abs(s_(t*8)),yaw=.2*s_(t*3)),au=A(GRIN,mw=.36));G['in']=A(CALM,yaw=.1) if t<1.3 else A(WOW,cl=.2)
    if i==2: G=dict(us=tk(A(SUS if t<7.4 else WOW,U=.25,D=.22,yaw=.35 if 7.6<t<8.6 else .05,px=.6 if 7.6<t<8.6 else 0),211,k.f,.04,.40),br=A(WOW,yaw=.4,px=.7,cl=.14),au=A(SMI,yaw=.35,px=.6));G['in']=A(CALM,U=.27,D=.25,yaw=.3,px=.6,cl=.03)
    f=ekip(k,f,G,h,T.mesto);f=rul_(k,f,h) if i!=1 else f
    if t>T.HOP-.1: f=isk(k,f,(1.5,T.kd(T.HOP)[1],1.2),T.HOP,50,1.2);x,y,z=T.ponP(T.HOP+.45);f=dymm(k,f,(x,y,.2),T.HOP+.47,12,2.,(.95,.75,.85),1.)
    x,y,z=T.ponP(T.BAM);f=isk(k,f,(x,y-2,1.4),T.BAM,60,1.4,((1,.5,.7),(1,.85,.3),(1,1,1)));f=dymm(k,f,(x,y-1,1.6),T.BAM,16,3.,(1.,.72,.84),1.2)
    return fin(f,k.f,4,603000+k.f*3000,840000+k.f*24000)
main(frame)
