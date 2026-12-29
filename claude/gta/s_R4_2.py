from dvig2 import *
S=scena('R4')
from dvig2 import T
from gl import T as TT,on
from gl4 import kevin
def kev_sam(k,f,P,op=0.,L=2.0):                                       # Кевин за вторым штурвалом
    C=lok_((0.,2.55,1.55),P);x,y,z,p=k.P(C)
    return k.za(f,lambda w:ov(w,on(TT(x,y,L*p/620,P[5]+.03*s_(k.t*5)),kevin,op,k.t,.4*s_(k.t),0)),z-.3) if z>.7 else f
def do(k,f):
    t=k.t
    # мешки в машине, потом летят следом на самолёт
    from gl import T as TT
    for sg in(-1,1):
        a=36.35+.2*sg;H=lok_((sg*.45,1.75,1.25),T.hero(t));Q=lok_((sg*.35,3.0,1.35),T.PL(t)) if t>T.TPL-2 else H;u=max(0,min(1,(t-a)/.9));C=(mx(H[0],Q[0],u),mx(H[1],Q[1],u),mx(H[2],Q[2],u)+3.2*math.sin(math.pi*u));x,y,z,p=k.P(C)
        if z>.7: f=k.za(f,lambda w:ov(w,on(TT(x,y,p*.0030,.1*sg+u*6.28*sg),meshok,t)),z+.2)
    if t>T.TPL-2.: f=kev_sam(k,f,T.PL(t),.25*abs(s_(t*3)))
    return f
def posle(k,f):
    t=k.t
    if t<36.: 
        b=T.mesto('br',t)[0];C=(b[0]+.02,b[1]-.40,b[2]-.36);f=shl3(k,f,C,.34,.05*s_(t*3)) if t>14 else f
    if 35.9<t<37.4: b=T.mesto('br',t)[0];f=shl3(k,f,(b[0]+.4,b[1]-.3,b[2]+.3),.36,.3)
    if t>T.TFL-.35: f=babah(k,f,(T.hero(t)[0],T.YS,1.),T.TFL-.35,4.6,3,0);f=kopot(k,f,lambda u:tuple(np.array(T.PL(u)[:3])+np.array([0,3.,1.])),T.TFL,41.4,.7,.07,(.9,.88,.92))
    if T.TPL-.2<t<T.TPL+1.2: f=vspl3(k,f,(13.,T.YS-1.,-6.),T.TPL-.6,3.) if 0 else f
    return f
frame=risuj(do=do,posle=posle)
if __name__=='__main__': main(frame)
