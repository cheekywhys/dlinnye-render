# kt.py — «Если бы страны были кроватями»: движение всех сцен, общее для Блендера и сборки. t — секунды внутри сцены
import math,numpy as np
S_=math.sin;C_=math.cos;P=math.pi
B=1156/60/48;NF=1156
cl=lambda v,a=0.,b=1.:max(a,min(b,v))
def ss(t,a,b): u=cl((t-a)/(b-a));return u*u*(3-2*u)
def li(t,a,b): return cl((t-a)/(b-a))
mx=lambda a,b,u:a+(b-a)*u
def dz(s,a=7.,w=22.): return math.exp(-a*s)*C_(w*s) if s>0 else 0.
def dy(s,a=7.,w=22.): return math.exp(-a*s)*S_(w*s) if s>0 else 0.
def KEY(t,L):                                                         # (t, значения…) гладко
    a=L[0];b=L[-1]
    if t<=a[0]: return a[1:]
    for p,q in zip(L,L[1:]):
        if t<q[0]: u=ss(t,p[0],q[0]);return tuple(mx(x,y,u) for x,y in zip(p[1:],q[1:]))
    return b[1:]
def tr(t,*Q): a=sum(q*math.exp(-(t-b)*6) for b,q in Q if t>=b);return a*S_(t*61),a*S_(t*73+1)
PIT=math.radians(56)
def kam(tx,ty,D,sx=0.,pit=PIT,z=1.1,dx=0.,dy_=0.,lens=35.):               # камера с юга сверху; sx — сдвиг вбок
    return (tx+sx+dx,ty-D*C_(pit)+dy_*.5,z+D*S_(pit)+dy_),(tx+dx,ty+dy_*.5,z+dy_),lens
def proj(P_,K,W=1080,H=1920):
    C,T,fl=K;f=np.subtract(T,C);f=f/np.linalg.norm(f);r=np.array([f[1],-f[0],0.]);r/=np.linalg.norm(r);u=np.cross(r,f);d=np.subtract(P_,C);z=float(d@f);k=H*fl/36/max(z,.01);return W/2+float(d@r)*k,H/2-float(d@u)*k,z,k
ZB=.95;T_=.42;ZT=1.44                                                  # низ матраса, толщина, верх
def sp(n,P_,r,m='сон',look=(0,0),bl=0,talk=.5,ro=0.,sx=1.,sy=1.,lag=0.,up=0.,**k): return dict(n=n,P=P_,r=r,m=m,look=look,bl=bl,talk=talk,ro=ro,sx=sx,sy=sy,lag=lag,up=up,**k)
dyh=lambda t,w=5.2:.5+.5*S_(t*w)                                         # дыхание спящего
class Sc: 
    KON=0.;beds=();pol='us';kov=None;room=(5.4,6.2);stena='#5a4ab8';defo=None;zq=None;sdvig=None;odeyalo=None;pod=None;shk=None
    def balls(s,t): return {}
SEAM=.42
# ---- ЧИЛИ: скатывается с доски
class Cl(Sc):
    KON=6*B;beds=('cl',);pol='cl';kov=('cl',2.35,.6);stena='#7a4ac8';HIT=3*B;GR=.42
    X0=.10;Y=.95;R=.80
    def ball(s,t):
        R=s.R;zl=ZT+R*.80;zf=R*.93;H_=s.HIT
        if t<.02: x=s.X0+.10+.05*S_(t*7);return x,zl,.16+.10*S_(t*7)
        if t<s.GR: u=li(t,.02,s.GR);v=u*u*(3-2*u);return mx(s.X0+.10,1.42,v),mx(zl,1.02,u**2.2),.16+(1.15)*v
        if t<.92: w=t-s.GR;return 1.42+.10*dy(w,2.5,9)+.10*w,1.02-.16*w+.05*dy(w,5,18),1.31+.22*dy(w,2.2,9)-.5*w
        if t<H_: u=li(t,.92,H_);return mx(1.47,1.95,u),mx(.94,zf,u*u),mx(1.06,.10,u)
        w=t-H_;h=.55*max(0,S_(P*cl(w/.30)))*(w<.30)+.16*max(0,S_(P*cl((w-.30)/.18)))*(.30<w<.48);return 1.95+.30*(1-math.exp(-w*5)),zf+h,.10*math.exp(-w*4)*C_(w*16)
    def balls(s,t):
        x,z,ro=s.ball(t);H_=s.HIT;w=t-H_;q=dict(m='сон',talk=dyh(t))
        if t>.10: q=dict(m='удивление',look=(.6,.3),talk=.6)
        if t>.24: q=dict(m='страх',look=(-.6,-.2) if t>s.GR else (.7,.6),talk=1)
        if .92<t: q=dict(m='рёв',look=(.3,.8),talk=1)
        if w>0: q=dict(m='оглушён',talk=.6,look=(0,0))
        k=dz(w,8,24) if w>0 else 0
        return dict(cl=sp('cl',(x,s.Y-.15*li(t,0,s.GR)-.35*li(t,.92,H_),z),s.R,ro=-ro*0+ro,sx=1+.42*k,sy=1-.40*k,lag=.5*dy(w,4,13)-.5*(s.GR<t<H_)*li(t,.9,1.0),up=.05+.25*li(t,.92,1.05)*(t<H_)+.18*max(0,k),**q))
    def kam(s,t):
        x,y,D=KEY(t,[(0,.05,-.28,12.2),(s.GR,.25,-.10,11.6),(.92,.7,.05,10.2),(s.HIT+.12,1.25,.35,8.4),(s.KON,1.30,.45,7.9)]);a,b=tr(t,(s.HIT,.20));z=1.1-.75*ss(t,.92,s.HIT+.1);return kam(x,y,D,0,z=z,dx=a,dy_=b)
    def odeyalo(s,t):                                                    # простыня: край на кровати, другой в руке
        x,z,ro=s.ball(t);y=s.Y;u=ss(t,.18,s.GR);v=li(t,.92,s.HIT+.10);w=ss(t,s.HIT,s.HIT+.30)
        return dict(tex='cl_o',uv=(1.,1.3),A=(mx(-.62,.75,v),y-.75),B=(mx(-.62,.80,v),y-2.25),C=(mx(.52,x-.80-.1*w,u),y-mx(2.15,.80,u)),D=(mx(.52,x-.80-.1*w,u),y-mx(.75,.22,u)),zc=mx(0,1,u*(1-w)),zh=z+.15,skl=.022,fr=.34,seed=1,bez=1)
# ---- ИТАЛИЯ: сапог пинает Сицилию
class It(Sc):
    KON=6*B;beds=('it',);pol='it';stena='#2aa06a';HIT=3*B;ST=4*B;room=(4.7,6.4);K0=(.55,.10)
    def ang(s,t):                                                        # поворот стопы
        a=.10*S_(P*li(t,.10,.32))-.0;a+=.13*S_(P*li(t,.38,.62))
        a+=.34*ss(t,.70,1.08)
        if t>1.08: a=mx(.34,-.40,li(t,1.08,s.HIT+.05)**1.6)
        if t>s.HIT+.05: w=t-s.HIT-.05;a=-.40*math.exp(-w*4.5)*C_(w*13)
        return a
    def defo(s,t,X,Y,i=0):
        if i==0:
            w=np.clip((s.K0[1]-Y+.35*(X-1.))/2.6,0,1);w=w*w*(3-2*w);a=s.ang(t)*w;c,q=np.cos(a),np.sin(a);dx,dy_=X-s.K0[0],Y-s.K0[1];return s.K0[0]+dx*c-dy_*q,s.K0[1]+dx*q+dy_*c
        return X,Y
    def sic(s,t):                                                        # Сицилия: сдвиг, высота, поворот, сплющенность к стене
        if t<s.HIT: return 0.,0.,0.,0.,0.,0.
        if t<s.ST: u=li(t,s.HIT,s.ST);return -5.50*u,5.2*u,1.45*u+1.7*S_(P*u),5.4*u,1.35*u,0.
        w=t-s.ST;return -5.50,5.2,1.45-1.25*ss(w,.16,.75),5.4,1.35,math.exp(-w*7)
    def balls(s,t):
        k=dy(t-s.HIT,5,20);g=t>s.ST-.05;w=t-s.ST
        return dict(it=sp('it',(-.95,2.45,ZT+.80*.72+.10*abs(S_(w*11))*math.exp(-w*2)*(w>0)),.92,m='сонрад' if g else 'сон',talk=(.75+.25*S_(t*17)) if g else dyh(t,9),ro=.05*S_(t*3)+.10*k+.05*S_(t*31)*(.7<t<s.HIT),lag=.25*S_(t*5)*.4+.5*k,sx=1+.03*S_(t*5),sy=1-.03*S_(t*5),up=.02+.06*(g)*abs(S_(w*11))))
    def kam(s,t):
        x,y,D,sx=KEY(t,[(0,.10,1.0,12.8,.4),(.70,.20,.78,12.2,.9),(s.HIT,-.3,.80,12.0,1.6),(s.ST-.03,-1.85,1.35,11.8,2.3),(s.KON,-1.75,1.4,12.0,2.1)]);a,b=tr(t,(s.HIT,.14),(s.ST,.22));return kam(x,y,D,sx,dx=a,dy_=b)
# ---- ИНДОНЕЗИЯ: матрасики разъезжаются
class Id(Sc):
    KON=8*B;beds=('id',);pol='id';stena='#e8703a';SN=5*B;POP=6*B;PL=7*B;R=1.0;room=(7.5,6.4);G=(.42,-.05)
    def raz(s,t): return .02*S_(t*5)+.16*ss(t,.35,1.0)+.24*ss(t,1.0,s.SN-.05)-.13*ss(t,s.SN+.02,s.SN+.35)
    def sdvig(s,t,i,c):
        k=s.raz(t);dx,dy_=c[0]-s.G[0],c[1]-s.G[1];w=t-s.SN;z=.12*max(0,dy(w,6,20))+.03*abs(S_(t*13+i))*(.3<t<s.SN)
        if i==s.MAL and t>s.PL-.42:                                       # островок прилетает на голову
            u=li(t,s.PL-.42,s.PL);X,Y,Z=s.G[0]+.05,s.G[1]+.12,ZT+1.22;h=.10*max(0,dy(t-s.PL,6,20));return (X-c[0])*u,(Y-c[1])*u,(Z-ZB-.1)*u+1.9*S_(P*u)*(t<s.PL)+h
        a=ss(t,s.SN-.05,s.POP-.05)
        if i==s.YAV: g=(s.G[0]-.10,s.G[1]-1.30);return mx(dx*k,g[0]-c[0],a),mx(dy_*k*.55,g[1]-c[1],a),z
        if i in(s.BOR,s.SUL): dx=(-1. if i==s.BOR else 1.)*1.9;return dx*k*1.05,dy_*k*.3,z
        if c[1]<-1.2: return dx*k,dy_*k*.55-1.1*a,z
        return dx*k,dy_*k*.55,z
    MAL=8;BOR=0;SUL=3;YAV=4
    def balls(s,t):
        R=s.R;k=s.raz(t);w=t-s.SN;zl=ZT+R*.55;st=ss(k,.05,.40);tr_=.03*S_(t*70)*ss(t,.9,s.SN)*(w<0)
        if w<0: P_=(s.G[0]+tr_,s.G[1],zl-.10*st);sx,sy=1.18+.42*st,.90-.24*st
        elif t<s.POP: u=li(w,0,.17);P_=(s.G[0],s.G[1]-.05,mx(zl-.1,R*.55,u*u)+.18*S_(P*li(w,.17,.36))*(w>.17));e=dz(w-.17,8,22);sx,sy=mx(1.5,.86,u)+.30*max(0,e)*(w>.17),mx(.7,1.18,u)-.24*max(0,e)*(w>.17)
        else: v=t-s.POP;a=1-math.exp(-v*10)*C_(v*17);p=t-s.PL;P_=(s.G[0],s.G[1]-.05,mx(R*.6,ZT+.02,a)-.16*(p>0)*(1-math.exp(-p*12)*C_(p*22)));sx,sy=1-.08*dz(v,7,17)+.10*max(0,dz(p,7,22)),1+.14*dz(v,7,17)-.14*max(0,dz(p,7,22))
        m=dict(m='сон',talk=dyh(t));
        if t>.45: m=dict(m='спокойный',bl=0,look=(-.9 if t<.65 else .9,.1))
        if t>.85: m=dict(m='страх',look=(.8*S_(t*15),.4),talk=1)
        if t>1.45: m=dict(m='натуга',talk=1)
        if w>-.02: m=dict(m='шок',look=(0,.4),talk=1)
        if t>s.POP: m=dict(m='смущение',look=(0,-.2),bl=1 if .16<t-s.POP<.24 else 0)
        if t>s.PL: m=dict(m='скука',look=(0,-.1),talk=.3)
        return dict(id=sp('id',P_,R,sx=sx,sy=sy,ro=.03*S_(t*4)+.02*S_(t*50)*st*(w<0),up=.55*S_(P*li(w,0,.42))*(w>0)*(t<s.POP),lag=.2*S_(t*4)+.4*dy(t-s.POP,4,14),**m))
    def kam(s,t):
        x,y,D=KEY(t,[(0,.35,.45,11.6),(s.SN,.42,.35,10.2),(s.POP,.42,.45,8.6),(s.KON,.42,.55,8.0)]);a,b=tr(t,(s.SN+.15,.17),(s.PL,.11));return kam(x,y,D,0,pit=math.radians(mx(56,38,ss(t,s.SN-.15,s.POP+.05))),dx=a,dy_=b)
# ---- ЮАР: храп из дырки
class Za(Sc):
    KON=8*B;beds=('za',);pol='za';kov=('za',0,-.2);stena='#e8a01c';H_=(1.42,-.52);PLG=3*B;POP=5*B;UD=5*B+.13;R=.98;room=(5.6,6.2)
    def balls(s,t):
        R=s.R;w=t-s.UD;x,y=-.95,.25;z=ZT+R*.74;hr=max(0,S_(t*2*P/(2*B)))**.6
        g=ss(t,.55,.95)*(1-ss(t,1.25,1.6));q=dict(m='скука',look=(.9,.5),talk=.2);ro=.0;sx=sy=1.;up=0
        if t<.30: q=dict(m='сон',talk=.4)
        if .80<t: q=dict(m='злой',look=(.8,.6),talk=.6)
        if t>s.PLG+.08: q=dict(m='гордый',look=(.8,.5))
        if t>1.55: q=dict(m='сонрад' if t<s.POP else 'сон',talk=.5)
        if w>0: q=dict(m='оглушён',talk=.8)
        if t>2.72: q=dict(m='плач' if 0 else 'скука',look=(.6,.5),talk=.2,bl=1 if 2.86<t<2.93 else 0)
        k=dz(w,6,19) if w>0 else 0;P_=(x+.55*g-.55*(1-math.exp(-max(0,w)*9)),y-.12*g+.18*(1-math.exp(-max(0,w)*9)),z+.10*g+.34*S_(P*li(w,0,.34)))
        r2=.52;L=(s.H_[0],s.H_[1],ZT-.38)
        return dict(za=sp('za',P_,R,ro=-.20*g-.38*k*(w>0)*1-.06*(w>0)+.02*S_(t*60)*(.3<t<.8),sx=1+.24*max(0,k),sy=1-.22*max(0,k),lag=.3*S_(t*4)*.4-.7*dy(w,4,12),up=.02+.2*max(0,k),**q),
         ls=sp('ls',L,r2,m='храп',talk=hr if not s.PLG<t<s.POP else .1,sx=1+.05*hr,sy=1+.07*hr,ro=-.10,up=.05*hr))
    def pod(s,t):                                                        # подушка-затычка: центр, масштаб, поворот, наклон
        a=(-2.35,1.55,ZT+.22,1.,1.,1.,.4,.15);h=(s.H_[0],s.H_[1]-.12,ZT+.06);b=s.balls(t)['za']['P']
        if t<.62: return a
        if t<s.PLG: 
            u=ss(t,.62,.92);v=li(t,.98,s.PLG)**1.7;p=[mx(a[i],(b[0]+.35,b[1]-.25,ZT+2.1)[i],u) for i in range(3)];return tuple(mx(p[i],h[i],v) for i in range(3))+(1+.12*v,1+.16*v,1.+.25*v*(1-v)*4,mx(.4,-.1,u),.25*(1-v))
        if t<s.POP: w=t-s.PLG;k=dz(w,8,24);bl=.5*ss(t,1.45,s.POP)*(.55+.45*S_(t*34));return h[0],h[1],h[2]+.14*bl,(1.12+.12*k+.10*bl),(1.16+.12*k+.10*bl),1-.45*k+1.1*bl,-.1,0
        f=(b[0]+.30,b[1]-.62,b[2]+.66)
        if t<s.UD: u=li(t,s.POP,s.UD);return tuple(mx(h[i],f[i],u) for i in range(3))+(1,.8,1.3,-.1+1.6*u,.9*u)
        w=t-s.UD;v=li(w,.10,.55);return mx(f[0],-1.9,v),mx(f[1],-1.75,v),mx(f[2],ZT+.24,v*v)+.5*S_(P*v),1+.2*dz(w,8,20),1+.2*dz(w,8,20),1-.5*max(0,dz(w,8,20)),1.5+.3*v,.9-.75*v
    def kam(s,t):
        x,y,D=KEY(t,[(0,.05,.85,11.0),(.95,.10,.80,10.6),(s.PLG+.15,.30,.62,9.9),(s.POP-.05,.36,.60,9.5),(s.UD+.25,-.1,.95,10.6),(s.KON,.0,.9,10.6)]);a,b=tr(t,(s.PLG,.12),(s.UD,.20));return kam(x,y,D,0,dx=a,dy_=b)
# ---- ЯПОНИЯ: землетрясение
class Jp(Sc):
    KON=6*B;beds=('jp',);pol='jp';stena='#d8385a';UD=3*B;R=.90;X=(1.62,.62);room=(6.3,5.2)
    def kv(s,t): return (ss(t,.0,.10))*(1-ss(t,1.45,1.9))
    def zq(s,t): return .20*s.kv(t)*abs(S_(t*24))+.03*S_(t*61)*s.kv(t)
    def balls(s,t):
        k=s.kv(t);u=(t/.40)%1;h=.95*4*u*(1-u)*k*(t<1.2);w=t-s.UD;R=s.R;v=ss(t,1.72,2.06);q=dict(m='сон',talk=dyh(t,7))
        if 1.42<t<1.80: q=dict(m='зевок',talk=S_(P*li(t,1.42,1.80)))
        e=dz(t%.40,14,26)*k*(t<1.2) if t>.05 else 0;ro=(.35*S_(t*7.8)*k if t<1.2 else -.22)*(1-v)+.38*v-.10*dy(t-2.06,7,18)
        return dict(jp=sp('jp',(s.X[0]+.12*S_(t*9)*k+.05*v,s.X[1],ZT+R*.72+h+.16*S_(P*li(t,1.72,2.06))),R,ro=ro,sx=1+.12*max(0,e),sy=1-.12*max(0,e),lag=.6*S_(t*8)*k-.4*dy(w,4,12)+.3*dy(t-2.06,5,14),up=.10*k*abs(S_(t*8)),**q))
    def shk(s,t):                                                        # стеллаж падает: угол от вертикали
        a=.05*S_(t*30)*s.kv(t)*(t<.7)
        if t>.62: u=li(t,.62,s.UD);a=-.04+u**2.4*(P/2-.30)
        if t>s.UD: a=P/2-.30-.10*max(0,dy(t-s.UD,6,24))
        return a
    def kam(s,t):
        x,y,D=KEY(t,[(0,1.15,.55,11.2),(s.UD,1.5,.8,10.2),(s.KON,1.62,.95,7.9)]);k=s.kv(t);a,b=tr(t,(s.UD,.26));return kam(x,y,D,0,dx=a+.10*k*S_(t*47),dy_=b+.10*k*S_(t*39+1))
# ---- ЕГИПЕТ: тишина
class Eg(Sc):
    KON=4*B;beds=('eg',);pol='eg';kov=('eg',0,-.1);stena='#c8862a';room=(5.6,6.0)
    def balls(s,t):
        o=ss(t,.72,.84)*(1-ss(t,1.18,1.28));return dict(eg=sp('eg',(-.55,.25,ZT+1.15*.74),1.18,m='мумия',talk=dyh(t,4),bl=o,look=(.0,0),ro=.012*S_(t*4),sx=1+.018*S_(t*4),sy=1-.018*S_(t*4)))
    def kam(s,t): u=li(t,0,s.KON);return kam(mx(-.2,-.42,u),mx(.55,.45,u),mx(11.0,8.8,u))
# ---- США, Канада и одеяло
class Us(Sc):
    KON=10*B;beds=('us','ca','ak');pol='us';kov=('us',-.4,.3);stena='#3a3aa8';room=(10.5,9.);UK=8*B;YU=(.55,-2.55);YC=(-1.35,2.95);ZAK=3.62
    def tug(s,t): return ss(t,2.0,2.25)*(1-li(t,s.UK,s.UK+.05))
    def ost(s,t): return .30*S_((t-2.1)*9.5)*s.tug(t)
    def balls(s,t):
        g=ss(t,1.0,1.95);R=1.28;w=t-s.UK;T=s.tug(t);o=s.ost(t);x,y=s.YU;z=ZT+R*.72
        q=dict(m='храп',talk=max(0,S_(t*2*P/(2*B)))**.6)
        if t>1.45: q=dict(m='страх',look=(0,.2),talk=.8,sin=ss(t,1.35,1.7))
        if t>1.95: q=dict(m='натуга',talk=1,look=(0,-.6),sin=.5)
        if w>0: q=dict(m='шок',look=(0,-.9),talk=1)
        dr=.04*S_(t*80)*ss(t,1.35,1.6)*(1-ss(t,1.95,2.1));y2=y+.35*T-.35*o*T-1.0*(1-math.exp(-max(0,w)*7));ca='сонрад' if (t>1.9 and w<0) else 'сон'
        return dict(us=sp('us',(x+dr,y2,z+.5*S_(P*li(w,0,.4))),R,ro=.04*S_(t*2.6)*(t<1.4)+.05*o,sx=1+.03*S_(t*7.8)*(t<1.4)+.10*T*abs(o)+.2*max(0,dz(w,7,18)),sy=1-.03*S_(t*7.8)*(t<1.4)-.05*T-.18*max(0,dz(w,7,18)),lag=.3*S_(t*3)*.5+.5*dy(w,4,12),up=.15*max(0,dz(w,7,18)),**q),
          ca=sp('ca',(s.YC[0]-.5*(1-ss(t,.7,1.5)),s.YC[1]+1.9*(1-ss(t,.7,1.5))-.45*T-.35*o*T+.5*(1-math.exp(-max(0,w)*7)),ZT+1.15*.72),1.18,m=ca,talk=dyh(t),ro=-.03*S_(t*2.4)-.04*o+.5*(1-ss(t,.7,1.5)),sx=1+.02*S_(t*5),sy=1-.02*S_(t*5),lag=.2*S_(t*2.4)-.3*dy(w,4,12)))
    def odeyalo(s,t):
        g=ss(t,.85,1.95);T=s.tug(t);o=s.ost(t);w=t-s.UK;X,Y=s.YU;x2,y2=s.YC
        # углы: A СЗ, B ЮЗ, C ЮВ, D СВ
        yn=mx(Y-1.22,y2-1.42,g)-.5*T-.35*o*T;ys=mx(Y-3.6,Y+1.95,g)+(-.35*T-.35*o*T);hw=mx(2.7,2.1,T);hs=mx(2.7,.95,T);xm=mx(X,x2,g);xs=mx(X,(X+x2)/2,g);xs=mx(xs,X,T)
        fl=ss(w,0,.45);return dict(tex='us_o',uv=(1.,1.),A=(xm-hw,yn),B=(xs-hs,ys),C=(xs+hs,ys),D=(xm+hw,yn),zc=0,zh=0,skl=.045+.03*T,fr=.55,seed=3,fly=fl)
    def kam(s,t):
        x,y,D=KEY(t,[(0,.55,-1.50,8.0),(.95,.5,-1.30,8.8),(1.90,-.75,1.1,21.5),(2.65,-.35,.55,17.0),(s.UK,-.25,.45,16.2),(s.KON,-.25,.45,16.2)]);a,b=tr(t,(s.UK,.30));T=s.tug(t);return kam(x,y,D,0,dx=a+.05*T*S_(t*50),dy_=b+.05*T*S_(t*43))
SC=dict(cl=Cl(),it=It(),id=Id(),za=Za(),jp=Jp(),eg=Eg(),us=Us());ORD=list(SC);BS=dict(cl=0,it=6,id=12,za=20,jp=28,eg=34,us=38);F0={n:round(b*B*60) for n,b in BS.items()}
PRE={'cl':28}                                                         # Чили снимается с запасом до нуля — для стыка
def kol(n): i=ORD.index(n);return (F0[ORD[i+1]] if i<6 else NF)-F0[n]
if __name__=='__main__': print(B,F0,{n:kol(n) for n in ORD})
