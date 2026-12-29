from dvig2 import *
S=scena('Q9')
from dvig2 import T
from s_Q8_2 import kniga
import dvig2 as D2
S=scena('Q9');D2.T=S;T=S
import s_Q8_2 as Q8;Q8.T=S
def shtraf(c,x,y,p,a=0.):
    c.save();c.translate(x,y);c.rotate(a);rr(c,-.13*p,-.17*p,.26*p,.34*p,.015*p);fs(c,'#fbf8ee',.014*p);nadpis(c,'FINE',0,-.05*p,.09*p,(.85,.1,.12),(1,1,1),.05)
    for i in range(3): c.move_to(-.09*p,(.01+i*.05)*p);c.line_to(.09*p,(.01+i*.05)*p);c.set_source_rgb(.4,.36,.45);c.set_line_width(.01*p);c.stroke()
    c.restore()
def list_(k,f,P,a=0.):
    x,y,z,p=k.P(P);return k.za(f,lambda w:ov(w,lambda c:shtraf(c,x,y,p*1.3,a)),z-.4) if z>.7 else f
def posle(k,f):
    t=k.t
    if 5.4<t<8.9:                                                     # лепит квитанции на блины
        P=T.de(t);f=list_(k,f,(P[0]-.74,P[1]-.3,P[2]+.02),.1*s_(t*3));f=ruk(k,f,[((P[0]-.70,P[1]-.35,P[2]-.16),.2,-1,.0013)],.4)
        for i,(a,_,x) in enumerate(T.KT[3:5]):
            if t>6.2+i*1.0: Q=T.st(3+i,a);f=list_(k,f,(x+.7,Q[1][3]-1.4+i*.3,.62),.15*(-1)**i)
    if 9.5<t<13.6: P,r=T.mesto('in',t);C=(P[0],P[1]-r*1.1,P[2]-.30);f=kniga(k,f,C);f=ruk(k,f,[((C[0]+sg*.32,C[1]-.05,C[2]-.16),sg*.2,-sg,.0011) for sg in(-1,1)],.35)
    if 23.8<t<28.1:                                                   # рупор
        P=T.de2(t);x,y,z,p=k.P((P[0]-.38,P[1]-.45,P[2]-.10))
        def ru(c): poly(c,[(x-.02*p,y-.07*p),(x-.42*p,y-.24*p),(x-.42*p,y+.22*p),(x-.02*p,y+.07*p)]);fs(c,'#f2efe8',.02*p)
        f=k.za(f,lambda w:ov(w,ru),z-.3);f=ruk(k,f,[((P[0]-.34,P[1]-.48,P[2]-.22),.2,-1,.0013)],.4)
    if t>28.6: f=isk(k,f,(0,T.YZ+3.4,.8),28.65,70,1.6);f=dymm(k,f,(0,T.YZ+3.,.6),28.65,14,2.,(.8,.76,.8),1.)
    if t>34.6: f=dymm(k,f,(0,T.Yh(34.6)-3.6,1.6),34.62,16,2.4,(.85,.9,.95),1.)
    return f
frame=risuj(posle=posle)
if __name__=='__main__': main(frame)
