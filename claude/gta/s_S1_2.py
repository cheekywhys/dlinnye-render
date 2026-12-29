from dvig2 import *
S=scena('S1')
from dvig2 import T
PN=np.random.default_rng(8).uniform(0,1,(60,6))
def pena(c,x,y,p,L,a=1.):                                             # комья пены: L=[(dx,dy,r)] в метрах
    for q in(0,1):
        for dx,dy,r in L: c.new_path();c.arc(x+dx*p,y+dy*p,r*p+(0 if q else .014*p),0,7);c.set_source_rgba(*((1,1,1) if q else (.45,.62,.80)),a);c.fill()
    for dx,dy,r in L: c.arc(x+dx*p-.25*r*p,y+dy*p-.3*r*p,r*p*.45,0,7);c.set_source_rgba(.90,.96,1,a);c.fill()
NA={'br':[(-.20,-.10,.16),(.02,-.16,.13),(.20,-.02,.14),(-.05,.16,.12),(.12,.18,.10),(-.26,.12,.09)],'us':[(-.2,-.34,.14),(.05,-.42,.17),(.24,-.32,.12)],'au':[(-.22,.20,.12),(0,.27,.14),(.2,.21,.12)],'in':[(-.12,-.40,.12),(.1,-.44,.13)]}
def posle(k,f):
    t=k.t;h=T.hero(t);e=ss(t,7.2,8.2)*(1-ss(t,15.2,16.))
    if e>.02:
        for n,L in NA.items():
            P,r=T.mesto(n,t);x,y,z,p=k.P(P);q=e*(.58+.25*abs(s_(t*2+ord(n[0]))));f=k.za(f,lambda w:ov(w,lambda c:pena(c,x,y,p*r/.40,[(a,b,rr_*q) for a,b,rr_ in L])),z-.7) if z>.7 else f
        L=[]
        for i,q in enumerate(PN[:26]): L.append((lok_(((q[0]-.5)*2.,(q[1]-.45)*6.6,.90+.05*q[2]),h),.10+.12*q[3]))
        for C,r in sorted(L,key=lambda q:-k.P(q[0])[2]):
            x,y,z,p=k.P(C);f=k.za(f,lambda w:ov(w,lambda c:pena(c,x,y,p,[(0,0,r*e),(.16,.05,r*.7*e),(-.15,.04,r*.75*e)])),z-.1) if z>.8 else f
    if t>T.TP+.4 and t<33:                                            # струи и пузыри
        def fn(c):
            for i,q in enumerate(PN):
                a=(t*(.25+.3*q[0])+q[1])%1;P=(-3.4+6.8*q[2],h[1]-4+9*q[3],.4+3.6*a);x,y,z,p=k.P(P)
                if z>1: c.arc(x+8*s_(t*3+i),y,(.04+.09*q[4])*p,0,7);c.set_source_rgba(.75,.93,1,.28);c.fill_preserve();c.set_source_rgba(1,1,1,.75);c.set_line_width(max(1.2,.008*p));c.stroke()
            if t<15:
                for sg in(-1,1):
                    for j in range(5):
                        for m in range(3): u=(t*2.4+m/3+j*.13)%1;A_=k.P((sg*3.6,h[1]-2.+m*2.4,.9+j*.55));B_=k.P((sg*(3.6-2.8*u),h[1]-2.+m*2.4,.9+j*.55-.3*u*u));(A_[2]>.8 and B_[2]>.8) and (c.arc(B_[0],B_[1],.05*B_[3],0,7),c.set_source_rgba(.85,.95,1,.8),c.fill())
        f=ov(f,fn)
    if t>TD_-.05: f=isk(k,f,(1.9,T.Yh(25.)-5.6,1.3),T.TD+.1,16,.6,cols=((1,1,1),(.7,.9,1)))
    if T.TD+.3<t<33.5:                                                # губка в руке
        P=T.EX[0]['P'](t);C=(P[0]-.62+.10*s_(t*6),P[1]-.35,P[2]+.10+.12*s_(t*5));x,y,z,p=k.P(C)
        f=k.za(f,lambda w:ov(w,lambda c:(rr(c,x-.20*p,y-.13*p,.40*p,.26*p,.06*p),fs(c,'#ffd84a',.02*p),pena(c,x,y,p,[(-.14,-.12,.08),(.02,-.15,.09),(.14,-.11,.07)]))),z-.3) if z>.7 else f;f=ruk(k,f,[((C[0]+.02,C[1]-.05,C[2]-.13),.1,-1,.0014)],.3)
    if T.TP-.6<t<T.TP+.7:                                             # кнопка PREMIUM
        P,r=T.mesto('in',t);C=(P[0]-.55,P[1]-.4,P[2]+.05);x,y,z,p=k.P(C);d=.02*(T.TP<t<T.TP+.2)
        f=k.za(f,lambda w:ov(w,lambda c:(rr(c,x-.24*p,y-.22*p,.48*p,.44*p,.05*p),fs(c,'#2a2c44',.02*p),c.new_path(),c.arc(x,y+.05*p,(.12-d)*p,0,7),fs(c,'#ff3d8a',.02*p),nadpis(c,'PREMIUM',x,y-.13*p,.09*p,(1,.9,.4),(.1,.05,.1),.06))),z-.3);f=ruk(k,f,[((C[0]+.10,C[1]-.08,C[2]-.10+.05*(t>T.TP)),.3,1,.0013)],.35)
    return f
TD_=T.TD
frame=risuj(posle=posle)
if __name__=='__main__': main(frame)
