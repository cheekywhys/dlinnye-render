from dvig2 import *
S=scena('S2')
from dvig2 import T
def posle(k,f):
    t=k.t;h=T.hero(t);b,r=T.mesto('br',t)
    if t<T.TA+1.4: C=(b[0]+.02,b[1]-.42,b[2]-.36);f=shl3(k,f,C,.34,.05*s_(t*2));f=ruk(k,f,[((C[0]+sg*.28,C[1]-.05,C[2]-.03),sg*.3,-sg,.0011) for sg in(-1,1)],.35)
    if t<T.TA:                                                        # коктейли
        for n,cl in(('us','#ff7a3a'),('in','#ff4a8a')):
            P,r=T.mesto(n,t);C=(P[0]-r*.95,P[1]-.35,P[2]-.05+.03*s_(t*3+r*9));x,y,z,p=k.P(C)
            def st(c):
                c.save();c.translate(x,y);poly(c,[(-.10*p,-.13*p),(.10*p,-.13*p),(.07*p,.12*p),(-.07*p,.12*p)]);fs(c,cl,.014*p);c.move_to(.02*p,-.10*p);c.line_to(.09*p,-.30*p);c.set_source_rgb(1,1,1);c.set_line_width(.022*p);c.stroke();c.arc(-.09*p,-.14*p,.06*p,0,7);fs(c,'#ffd83a',.012*p);c.restore()
            f=k.za(f,lambda w:ov(w,st),z-.3) if z>.7 else f;f=ruk(k,f,[((C[0]+.03,C[1]-.05,C[2]-.08),.2,-1,.0011)],.3)
    P=T.de(t)
    if P and t>17.2:                                                  # грозит рукавицей
        f=ruk(k,f,[((P[0]-.60,P[1]-.2,P[2]+.25+.14*abs(s_(t*9))),.4,-1,.0014)],.4)
    for dt,dx in((1.72,0),(1.9,.8)): f=vspl3(k,f,(T.XP+dx-.4,T.YP+1.,.1),T.TJ+dt,2.2)
    return f
T.EX[0]['g']=lambda t:A(SUS,U=.2,D=.2)
frame=risuj(posle=posle)
if __name__=='__main__': main(frame)
