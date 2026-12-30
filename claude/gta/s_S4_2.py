from dvig2 import *
S=scena('S4')
from dvig2 import T
from gl import T as TT,on
from gl4 import kevin
RN=np.random.default_rng(21).uniform(0,1,(420,6))
def dozhd3(k,f,far,y0=-3.4,m=1.):                                     # купюры падают на город
    t=k.t;S_=[]
    for i,q in enumerate(RN[:int(420*m)]):
        v=1.3+.9*q[0];z_=15-((t*v+q[1]*15)%15);X=(q[2]-.5)*20+.6*s_(t*1.7+q[3]*6);Y=-10+36*q[4]+.4*s_(t*1.3+q[5]*6)
        if (Y>y0)!=far: continue
        x,y,z,p=k.P((X,Y,z_))
        if z>1.4 and -60<x<1980 and -60<y<1140: S_.append((z,x,y,p,i))
    S_.sort(reverse=True);g=[S_[j:j+110] for j in range(0,len(S_),110)]
    for G_ in g:
        def fn(c):
            for z,x,y,p,i in G_:
                s=max(2.4,p*.30);c.save();c.translate(x,y);c.rotate(RN[i][3]*6.3+t*1.4*(1 if i%2 else -1));c.scale(max(.15,abs(math.cos(t*3.2+i))),1);c.rectangle(-s*.5,-s*.24,s,s*.48);c.set_source_rgb(*((.40,.82,.42) if i%2 else (.55,.90,.50)));c.fill_preserve();c.set_source_rgb(.06,.22,.10);c.set_line_width(max(1,s*.06));c.stroke()
                if s>14: c.arc(0,0,s*.13,0,7);c.set_source_rgb(.12,.45,.20);c.fill()
                c.restore()
        f=k.za(f,lambda w:ov(w,fn),min(q[0] for q in G_))
    return f
def telefon(k,f,P,r,sg=-1,cl='#101426',nap=None,s=1.):                # телефон в руке у шара
    C=(P[0]+sg*r*.95,P[1]-.35,P[2]+.02);x,y,z,p=k.P(C)
    if z<.7: return f
    def fn(c):
        c.save();c.translate(x,y);c.rotate(.08*sg);c.scale(s,s);rr(c,-.11*p,-.19*p,.22*p,.38*p,.03*p);fs(c,cl,.012*p);rr(c,-.09*p,-.165*p,.18*p,.32*p,.012*p);fs(c,lin(0,-.16*p,0,.16*p,[(0,'#ff8a5c'),(.5,'#c04a9a'),(1,'#2a2050')]),0);rr(c,-.08*p,-.15*p,.08*p,.035*p,.01*p);fs(c,'#ff1a3c',0)
        if nap: nadpis(c,nap,0,.05*p,.055*p,(.5,1,.5),(.05,.2,.08),.10)
        c.restore()
    f=k.za(f,lambda w:ov(w,fn),z-.3);return ruk(k,f,[((C[0],C[1]-.05,C[2]-.20*s),.1,sg,.0012)],.3)
def raketa(t):                                                        # ракета вертолёта → в пасть; обратно
    H=T.HX;K0=(-4.9,-2.2,3.0)
    if T.TR0<=t<T.TE: u=(t-T.TR0)/(T.TE-T.TR0);return (mx(H[0],K0[0],u),mx(H[1]+2,K0[1],u),mx(H[2],K0[2],u)+.5*math.sin(math.pi*u)),1
    if T.TB_<=t<T.TV: u=(t-T.TB_)/(T.TV-T.TB_);return (mx(-4.9,H[0],u),mx(-2.4,H[1],u),mx(1.9,H[2]+1.,u)+1.*math.sin(math.pi*u)),-1
    return None,0
def pas(t):
    o=ss(t,T.TR0+.5,T.TE-.1)*(1-ss(t,T.TE,T.TE+.12));o=max(o,ss(t,T.TB_-.12,T.TB_)*(1-ss(t,T.TB_+.2,T.TB_+.4)))
    if 17.5<t: o=max(o,.10*abs(s_(t*2.4)))
    return o
def kv(k,f):
    q=T.kev(k.t)
    if not q: return f
    P,L,a=q;t=k.t;puh=1+.18*(T.TE+.2<t<T.TB_)*abs(s_(t*14));x,y,z,p=k.P(P)
    return k.za(f,lambda w:ov(w,on(TT(x,y,L*p/620*puh,a+.03*s_(t*3)),kevin,pas(t),t,.4*s_(t*1.2),0)),z-.4) if z>.7 else f
def do(k,f): return dozhd3(k,f,True)
def posle(k,f):
    t=k.t;f=kv(k,f)
    if T.TL<t<T.TS+.2:                                                # брюхо скребёт асфальт
        for j in range(3):
            a=T.TL+int((t-T.TL)*10-j)/10.
            if a>=T.TL: P=T.PL(a);f=isk(k,f,(P[0],P[1]-.5,.2),a,30,1.4)
        f=kopot(k,f,lambda u:tuple(np.array(T.PL(u)[:3])+np.array([0,3.,.3])),T.TL,T.TS,1.1,.06,(.85,.8,.82))
    if 6.<t<30: f=kopot(k,f,lambda u:(-4.4,.6,1.2),6.,30.,.35,.28,(.3,.28,.32))
    P,v=raketa(t)
    if P:
        x,y,z,p=k.P(P);Q=k.P(raketa(min(t+.03,(T.TE if v>0 else T.TV)-.001))[0]);f=k.za(f,lambda w:glow(w,x,y,p*.5,(255,170,70),.8),z-.2) if z>.8 else f
        f=k.za(f,lambda w:spr(w,'raketa',x,y,p*1.2,270 if Q[0]<x else 90),z-.3) if z>.8 else f;f=kopot(k,f,lambda u:raketa(u)[0] or P,(T.TR0 if v>0 else T.TB_),t,.5,.05,(.9,.88,.92))
    f=dymm(k,f,(-4.9,-2.5,1.9),T.TB_,10,1.2,(.75,.9,.6),1.)
    if t>T.TV+.9: f=babah(k,f,(4.6,-15.,1.),T.TV+1.0,4.4,1)
    # огонёк на шапке: лучик
    if 21.6<t<24.2:
        A_=T.our('us')(t);x,y,z,p=k.P((A_[0]+.18,A_[1]-.4,A_[2]+.40));b=.5+.5*s_(t*8);f=glow(f,x+.02*p,y,p*(.10+.10*b),(255,40,50),.9*b)
    for n,sg,a,b,s in(('us',1,27.8,33.4,1.),('mx',-1,T.TM-.9,44.,1.25),('in',-1,43.6,51.6,1.35)):
        if a<t<b:
            A_=T.mxx(t) if n=='mx' else T.our(n)(t);f=telefon(k,f,A_,T.R.get(n,.5),sg,'#101426' if n!='mx' else '#c8921a',('$%s'%format(int(T.DENF(t)),',') if n=='in' and t>46 else None),s) if A_ else f
    if t>T.TRI: f=isk(k,f,(.4,-2.,1.2),T.TRI+math.floor((t-T.TRI)*2)/2,30,1.6,cols=((1,.85,.3),(.5,1,.6),(1,.5,.8)))
    return dozhd3(k,f,False,m=1. if t<34 or t>50 else .6)
G=dict(us=lambda t:A(HA,mw=.32) if 27<t<33.6 else A(WOW,cl=.2) if T.TG<t<T.TM else A(SCARE,cl=.1) if 11.2<t<T.TV else A(LAUGH) if t>T.TRI else HAR['us'](t),
 br=lambda t:A(WORRY,U=.25,D=.22,by=-.34) if 7<t<11.2 else A(WOW,cl=.3) if 11.2<t<T.TV else A(ZLO,mw=.28) if 33.2<t<T.TM+.3 else A(LAUGH) if t>T.TRI else A(SUS,U=.2,D=.2,yaw=-.3,px=-.6) if 24<t<33.2 else HAR['br'](t),
 au=lambda t:A(LAUGH) if 36<t<40 or t>T.TRI else HAR['au'](t),mx=lambda t:A(ZLO,mw=.24),**{'in':lambda t:A(SUS,U=.17,D=.17,yaw=.35,px=.7) if 18<t<24 else A(WOW,cl=.08) if 24<t<34 else A(CALM,U=.27,D=.25,cl=.05,yaw=-.2,px=-.6,py=.2) if 43<t<T.TRI else A(LAUGH) if t>T.TRI else HAR['in'](t)})
for i,e in enumerate(T.EX):
    n=e['n']
    if i<len(T.CR): e['g']=lambda t,i=i:A(LAUGH if not 11.<t<T.TV+.3 else WOW,cl=.06,yaw=.2*s_(t*2+i));e['ro']=lambda t,i=i:.18*s_(t*6.2+i)
    else: e['g']=G[n]
    if n in GN: e['post']=lambda c,X,Y,R:tsep(c,X,Y,R)
frame=risuj(do=do,posle=posle)
if __name__=='__main__': main(frame)
