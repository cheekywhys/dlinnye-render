from dvig2 import *
S=scena('Q8')
from dvig2 import T
def kniga(k,f,P):                                                     # инструкция к танку
    x,y,z,p=k.P(P)
    if z<.7: return f
    def fn(c):
        c.translate(x,y);c.rotate(.05*s_(k.t*3))
        for sg in(-1,1): c.save();c.scale(sg,1);poly(c,[(0,-.02*p),(.30*p,-.07*p),(.30*p,.31*p),(0,.36*p)]);fs(c,'#3c6a2e' ,.018*p);c.restore()
        nadpis(c,'TANK',.0,.10*p,.13*p,(1,.92,.6),(.1,.2,.08),.10);nadpis(c,'MANUAL',.0,.22*p,.10*p,(1,.92,.6),(.1,.2,.08),.10)
    return k.za(f,lambda w:ov(w,fn),z-.3)
def posle(k,f):
    t=k.t
    if t<9.5 or 13<t<14.6:
        P,r=T.mesto('in',t);C=(P[0],P[1]-r*1.1,P[2]-.30);f=kniga(k,f,C);f=ruk(k,f,[((C[0]+sg*.32,C[1]-.05,C[2]-.16),sg*.2,-sg,.0011) for sg in(-1,1)],.35)
    C=(8.8,T.Yh(11.85)-34,5.);f=babah(k,f,C,11.86,6.5,2,0)
    if 11.9<t<14: f=kopot(k,f,lambda u:C,11.9,13.6,2.4,.12,(.2,.16,.2))
    return f
frame=risuj(posle=posle)
if __name__=='__main__': main(frame)
