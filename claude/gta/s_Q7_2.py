from dvig2 import *
S=scena('Q7')
from dvig2 import T
from gl import T as TT,on
from gl4 import kevin,brevno
def pas(t):
    o=0
    for a in(T.TK,T.TE): o=max(o,ss(t,a-.75,a-.35)*(1-ss(t,a-.02,a+.10)))
    if T.TK+.2<t<T.TK+2.6: o=max(o,.30*abs(s_(t*9)))
    if T.TE+.3<t<T.TE+4.: o=max(o,.32*abs(s_(t*7)))
    i=T.ikota(t)
    if i: o=max(o,math.exp(-i[1]*5) if i[1]>.03 else i[1]/.03)
    return o
def kvn(k,f,far):
    t=k.t;q=T.kev(t)
    if q and (k.P(q[0])[2]>k.P(T.mesto('us',t)[0])[2]+.2)==far:
        P,L,an=q;i=T.ikota(t);hop=.35*math.exp(-i[1]*6)*(L/3.) if i else 0;P=(P[0],P[1],P[2]+hop);x,y,z,p=k.P(P)
        if z>.7:
            kk=L*p/620;op=pas(t);f=dymm(k,f,(P[0],P[1]-.6,.05),t-.3,4,.5,(.75,.92,.90),.8) if 0 else f
            if t<T.TK-1.4: f=k.za(f,lambda w:ov(w,on(TT(x,y,kk*.8,.02*s_(t*2)),brevno,t)),z-.2)
            else: f=k.za(f,lambda w:ov(w,on(TT(x,y,kk,an+.03*s_(t*3)),kevin,op,t,.4*s_(t*1.1),1 if T.TK<t<T.TK+3 else 0)),z-.5)
            r=np.linspace(0,1,2)
            if i and T.ogn(t):                                        # икает очередями
                j=cel_(k);n,d=i
                if d<.42:
                    m=(P[0]-.45*L*.72,P[1]-.1,P[2]+.05*L);A_=m;Q=T.vr(j,t) if j is not None else None;C=tuple(P2M(Q)[:3,3]+np.array([0,0,.9])) if Q is not None else (P[0]-3,P[1]+18,2.)
                    f=puli_m(k,f,[(A_,(C[0]+.5*s_(n*3+u*9),C[1],C[2]+.4*s_(n*5+u*7)),(d*3.2+u)%1) for u in(0,.25,.5,.75)],.05);f=pal(k,f,A_,C,.9*L/3.,n)
    return f
def posle(k,f):
    t=k.t;f=kvn(k,f,False)
    # мешок в пасть
    if T.TK-.9<t<T.TK:
        h=T.hero(t);u=(t-T.TK+.9)/.9;C=(mx(h[0]+.9,h[0]+2.1,u),h[1]-.2,1.0+.9*math.sin(math.pi*u));x,y,z,p=k.P(C);f=k.za(f,lambda w:ov(w,on(TT(x,y,p*.0040,.3*u),meshok,t)),z-.3)
    f=baks(k,f,(T.hero(T.TK)[0]+1.4,T.hero(T.TK)[1]-3,1.4),T.TK,46,3.,2.4,5,-14.)
    if t>T.TE-.05: P=T.vr(3,T.TE-.01);f=isk(k,f,(P[0],P[1],1.),T.TE,50,1.6);f=vspl3(k,f,(P[0],P[1]-2,0),T.TE+.25,2.2)
    f=vspl3(k,f,(T.hero(T.TK+.6)[0]+3.,T.hero(T.TK+.6)[1]-3,0),T.TK+.65,1.2)
    # пена у носа
    h=T.hero(t)
    for sg in(-1,1): f=kopot(k,f,lambda u,sg=sg:lok_((sg*1.2,-1.6,.05),T.hero(u)),max(0,t-.5),t,.42,.09,(.80,.93,.93))
    if t>T.TB+.4: P=T.st(0,T.TB);f=isk(k,f,(T.vr(9,T.TB)[0],P[1]-1,3.6),T.TB+.42,70,1.6);f=babah(k,f,(P[0]-1.5,P[1]-6.,.4),T.TB+1.35,4.6,2);f=vspl3(k,f,(P[0]-1.5,P[1]-6,0),T.TB+1.4,2.6)
    return f
frame=risuj(do=lambda k,f:kvn(k,f,True),posle=posle)
main(frame)
