from dvig2 import *
S=scena('R2')
from dvig2 import T
from gl import T as TT,on
from gl4 import kevin
def pas(t):                                                           # пасть: зевает от вертолёта, хвать
    o=ss(t,11.3,12.2)*(1-ss(t,T.TV2+.02,T.TV2+.14));o=max(o,.35*abs(s_(t*9))*(T.TV2+.2<t<T.TV2+1.5),.22*ss(t,17.9,18.2));return o
def pryg(t):                                                          # выпад к вертолёту и назад
    return ss(t,T.TV2-.45,T.TV2)*(1-ss(t,T.TV2+.45,T.TV2+1.0))
def do(k,f): return f
def kv(k,f):
    t=k.t;q=T.kev(t)
    if not q: return f
    P,L,an=q;u=pryg(t);P=(P[0]-2.6*u,P[1]-3.2*u,P[2]+2.0*math.sin(math.pi*min(1,u))*.5+1.2*u);x,y,z,p=k.P(P)
    if z<.7: return f
    f=k.za(f,lambda w:ov(w,on(TT(x,y,L*p/620,an+.03*s_(t*3)+.25*u),kevin,pas(t),t,.4*s_(t*1.1) if t<17 else -.6,0)),z-.9);return f
def posle(k,f):
    t=k.t;f=kv(k,f)
    for i in range(3): f=vspl3(k,f,(.6+(i-1)*1.3,-6.6,T.ZT-.4),T.TP+.04*i,3.0-.5*abs(i-1))
    f=vspl3(k,f,(.4,-6.6,T.ZT-.4),T.TP+1.0,1.8);f=vspl3(k,f,(0,-7.,T.ZT-.4),T.TV2-.45,2.0);f=vspl3(k,f,(0,-7.,T.ZT-.4),T.TV2+1.0,2.2)
    P=T.vr(0,T.TV2);C=(P[0]+1.,P[1]-1,P[2]+.8);f=isk(k,f,C,T.TV2,60,1.8)
    if t<4.9:                                                          # ветер: штрихи вверх
        P=T.au(t);r=np.random.default_rng(int(t*30))
        def fn(c):
            for i in range(16):
                a,b,l=r.uniform(0,1920),r.uniform(-200,1000),r.uniform(90,260);c.move_to(a,b);c.line_to(a,b+l);c.set_source_rgba(1,1,1,.35);c.set_line_width(5);c.stroke()
        f=ov(f,fn)
    return f
for e in T.EX: e['g']=lambda t:A(WORRY,U=.23,D=.21,by=-.38,mw=.2) if t<3.4 else A(WOW,cl=.12) if t<T.TP else A(WOW,cl=.05) if t<7.8 else A(GRIN,yaw=-.35,px=-.6,mw=.34)
frame=risuj(posle=posle)
if __name__=='__main__': main(frame)
