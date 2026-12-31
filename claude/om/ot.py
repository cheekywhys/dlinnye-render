# ot.py — «Страны поменялись местами», сцена 1: движение, позы, камера (без Блендера)
import math,numpy as np
S_=math.sin;C_=math.cos;P=math.pi
cl=lambda v,a=0.,b=1.:max(a,min(b,v))
def ss(t,a,b): u=cl((t-a)/(b-a));return u*u*(3-2*u)
def li(t,a,b): return cl((t-a)/(b-a))
mx=lambda a,b,u:a+(b-a)*u
def dz(s,a=7.,w=22.): return math.exp(-a*s)*C_(w*s) if s>0 else 0.
def dy(s,a=7.,w=22.): return math.exp(-a*s)*S_(w*s) if s>0 else 0.
def KEY(t,L):
    a=L[0];b=L[-1]
    if t<=a[0]: return a[1:]
    for p,q in zip(L,L[1:]):
        if t<q[0]: u=ss(t,p[0],q[0]);return tuple(mx(x,y,u) for x,y in zip(p[1:],q[1:]))
    return b[1:]
def tr(t,*Q): a=sum(q*math.exp(-(t-b)*6) for b,q in Q if t>=b);return a*S_(t*61),a*S_(t*73+1)
def kam(tx,ty,tz,D,pit,yaw=0.,dx=0.,dy_=0.,lens=35.):
    p,y=math.radians(pit),math.radians(yaw);return (tx+D*C_(p)*S_(y)+dx,ty-D*C_(p)*C_(y),tz+D*S_(p)+dy_),(tx+dx,ty,tz+dy_),lens
def proj(P_,K,W=1080,H=1920):
    C,T,fl=K;f=np.subtract(T,C);f=f/np.linalg.norm(f);r=np.array([f[1],-f[0],0.]);r/=np.linalg.norm(r);u=np.cross(r,f);d=np.subtract(P_,C);z=float(d@f);k=H*fl/36/max(z,.01);return W/2+float(d@r)*k,H/2-float(d@u)*k,z,k
VZ=1.0                                                                 # верх плиты
# ==== А: Египет на месте Норвегии
class A:
    KON=2.95;UD=.42;F0=.92;F1=1.72;CH=2.42                              # удар, мороз от-до, чих
    VP=(-1.75,-1.55);VS=1.02;VR=-.42                                     # верблюд: место, рост, разворот
    BP=(1.62,-1.75);BR=1.10
    def plita(s,t):                                                    # высота и наклоны летящей плиты
        w=t-s.UD
        if w<0: u=li(t,-.35,s.UD);h=4.6*(1-u**1.7);return h,-.13*(1-u)+.0,.16*(1-u),.55*(1-u)**1.2
        return .22*max(0,dy(w,7,17)),.030*dy(w,6,19),-.022*dy(w,6,23),0.
    def moroz(s,t): return mx(5.0,-4.8,li(t,s.F0,s.F1)**.9)              # южная граница холода (y)
    def zamerz(s,t): return ss(t,1.42,1.60)                              # верблюд застыл
    def verb(s,t):
        w=t-s.CH;z=s.zamerz(t);fl=1-li(t,s.UD,s.UD+.12);tw=min(t,1.52);g={}
        if t<1.58 or w<0:                                                # полёт — ноги врозь; потом шаг; потом лёд
            a=tw*15;sh=.42*(1-fl)*ss(tw,.85,1.05);k=fl
            for n,f in(('ppL',0),('zzP',.6),('ppP',P),('zzL',P+.6)):
                q=S_(a+f);b=max(0,C_(a+f));d=S_(tw*26+f*2)*.5*k
                if n[0]=='p': g[n[:0]+'pp1'+n[2]]=(-sh*q+d-.35*k,(.35 if n[2]=='L' else -.35)*k,0);g['pp2'+n[2]]=(sh*1.5*b+.5*k+d,0,0);g['pp3'+n[2]]=(-sh*.6*b,0,0)
                else: g['zz1'+n[2]]=(-sh*q+d+.45*k,(.35 if n[2]=='L' else -.35)*k,0);g['zz2'+n[2]]=(sh*1.1*b-.2*k,0,0);g['zz3'+n[2]]=(-sh*.9*b-.3*k,0,0);g['zz4'+n[2]]=(0,0,0)
            sway=S_(tw*7.5)*.10*(1-fl);oz=.7*ss(t,.60,.85)*S_((t-.6)*9)*(1-ss(t,1.2,1.4))
            g['shea1']=(.10*S_(a*.5)*(1-fl)-.35*k,0,oz*.25);g['shea2']=(-.05+sway-.25*k,0,oz*.35);g['shea3']=(.06-sway*.8,0,oz*.35);g['golova']=(.10*S_(tw*8+1)-.25*k,.10*S_(tw*9)*k,oz*.3);g['chel']=(.10+.22*k+(.13*S_(tw*19)+.05)*(1-k)*(1-z),0,.12*S_(tw*19+1)*(1-k)*(1-z))
            hv=.35*S_(tw*11);g['hvost1']=(-.9*k+.1,0,hv);g['hvost2']=(-.4*k,0,hv)
            for q,sg in(('L',1),('P',-1)): g['uho'+q]=(0,sg*(.35*S_(tw*13+sg)+.5*k)*(1-z),0)
            dr=.012*S_(t*95)*z*(1-0);g['_']=(dr,0,.05*abs(S_(a))*(1-fl)*ss(tw,.85,1.05)-.10*max(0,dz(t-s.UD,9,22)))
            v=ss(t,2.08,2.36)*(w<0)                                       # набирает воздух
            for n,q in(('shea1',-.10),('shea2',-.22),('shea3',-.26),('golova',-.42)): a_=g[n];g[n]=(a_[0]+q*v+.03*S_(t*70)*v,a_[1],a_[2])
            a_=g['chel'];g['chel']=(a_[0]+.30*v,0,0);return g
        # чих
        k=1-math.exp(-w*26);b=math.exp(-w*4.2);d=dy(w,4.5,17);g=dict(shea1=(.16*k*b+.05*d,0,0),shea2=(.34*k*b+.08*d,0,0),shea3=(.36*k*b+.10*d,0,.05*d),golova=(.42*k*b+.10*d,0,.10*d),chel=(.62*math.exp(-w*7)+.12+.10*max(0,S_(w*17-2)),0,0),hvost1=(-1.3*b,0,.5*d),hvost2=(-.8*b,0,.5*d),uhoL=(0,-1.0*b+.5*d,0),uhoP=(0,1.0*b-.5*d,0),tors=(.07*k*b,0,0),_=(-.42*k*(1-ss(w,.25,.5)*.35),0,.26*S_(P*li(w,0,.22))))
        for q in 'LP': g['pp1'+q]=(-.30*b*k,0,0);g['zz1'+q]=(.22*b*k,0,0);g['pp2'+q]=(.25*b*k,0,0);g['zz2'+q]=(.12*b*k,0,0)
        return g
    def vek(s,t):                                                       # веки 0 открыты…1 закрыты; взгляд
        w=t-s.CH
        if t<s.UD: return .0,0,-.1
        if t<1.45: return (.85 if .74<t<.80 else .28),.35*S_(t*8),0
        if w<-.34: return .12,(.55 if (t*3.6)%1<.5 else -.55),.0
        if w<0: return mx(.2,1,ss(t,2.08,2.38)),0,.3
        return mx(1,.32,ss(w,.14,.34)),0,0
    def ball(s,t):
        h,rx,ry,rz=s.plita(t);w=t-s.UD;v=t-s.CH;x,y=s.BP;R=s.BR;zs=VZ+.06;q=dict(m='рёв',look=(0,.9),talk=1);ro=.12*S_(t*21)*(w<0);sx=1+.34*max(0,dz(w,8,21)) if w>0 else .96;sy=1-.32*max(0,dz(w,8,21)) if w>0 else 1.06;z=zs+R*.93+h+(.35 if w<0 else 0)+.55*S_(P*li(w,.02,.34))*(w>0);led=0.
        if w>.05: q=dict(m='оглушён' if w<.26 else 'недоумение',look=(-.8,.2),talk=.4)
        if t>.98: q=dict(m='страх',look=(.2,-.9),talk=1)
        if t>1.32: q=dict(m='страх',look=(0,0),talk=.8);led=ss(t,1.32,1.62)
        if led>0: ro=.022*S_(t*88)
        if 1.62<t and v<0: q=dict(m='страх',look=((.7 if (t*3.6)%1>.5 else -.7),0),talk=.3)
        if t>2.10 and v<0: q=dict(m='шок',look=(-.9,-.1),talk=.5)
        if v>=0: led=0;q=dict(m='шок',look=(-.8,0),talk=1);u=1-math.exp(-v*4.2);x+=2.1*u;z+=.75*S_(P*li(v,0,.36));ro=2.4*u;sx=1+.25*max(0,dz(v,8,20));sy=1-.2*max(0,dz(v,8,20))
        return dict(P=(x,y,z),r=R,ro=ro,sx=sx,sy=sy,lag=.6*S_(t*17)*(w<0)+.5*dy(w,4,13)-.8*dy(v,4,12),up=.18*(w<0)+.15*max(0,dz(w,7,18)),led=led,**q)
    def kam(s,t):
        x,y,z,D,p,a=KEY(t,[(-.1,1.0,.2,2.9,20.5,38,-7),(s.UD,.45,-.2,2.0,16.8,35,-4),(1.0,.12,-.7,2.25,14.2,30,-1),(1.72,.05,-1.2,2.25,12.0,17,4),(2.30,.05,-1.5,2.35,10.4,11,7),(s.CH+.12,.25,-1.3,2.25,12.6,14,4),(s.KON,.35,-1.2,2.2,13.0,15,2)]);b,c=tr(t,(s.UD,.42),(s.CH,.30));return kam(x,y,z,D,p,a,b,c)
# ==== Б: Норвегия на месте Египта
class Bb:
    KON=1.75;UD=.13;OF=(2.2,2.9);BP=(.95,-2.35);BR=1.12;LP=(-.95,-6.8);PD=.30
    def plita(s,t):
        w=t-s.UD
        if w<0: u=li(t,-.35,s.UD);return 4.*(1-u**1.7)+s.PD,.12*(1-u),-.10*(1-u),.3*(1-u)
        return s.PD+.20*max(0,dy(w,7,17)),.028*dy(w,6,19),.02*dy(w,6,23),0.
    def sneg(s,t): return mx(1.05,3.4,li(t,.30,1.35)**.85)                # нижняя граница снега
    def tayan(s,t): return ss(t,.28,1.45)
    def ship(s,t): w=t-s.UD;return (.55*max(0,1-w/.13)*1.6 if w<.13 else .12*max(0,dy(w-.13,7,18))),.46*(1-math.exp(-max(0,w-.10)*5)*C_(max(0,w-.10)*9)),-.06
    def ball(s,t):
        h,_,_,_=s.plita(t);w=t-s.UD;x,y=s.BP;R=s.BR;zs=VZ+.05;m=s.tayan(t);k=max(0,dz(w,8,21)) if w>0 else 0;q=dict(m='страх',look=(0,.6),talk=1)
        if w>.06: q=dict(m='оглушён',look=(0,0),talk=.5)
        if t>.42: q=dict(m='недоумение',look=(.1,-.9),talk=.4)
        if t>.72: q=dict(m='страх',look=(.4,-.6),talk=.8)
        if t>1.12: q=dict(m='плач',look=(0,.1),talk=1)
        sy=(1-.22*m)*(1-.30*k)+.02*S_(t*9);sx=(1+.22*m)*(1+.30*k)-.02*S_(t*9);return dict(P=(x,y,zs+R*.93*sy+h+.4*S_(P*li(w,.02,.30))*(w>0)),r=R,ro=.05*S_(t*7)+.10*S_(t*21)*(w<0),sx=sx,sy=sy,lag=.4*dy(w,4,13)+.12*S_(t*5),up=.15*(w<0)+.10*k-.10*m,taet=m,**q)
    def kam(s,t):
        x,y,z,D,p,a=KEY(t,[(-.1,.1,-1.7,2.7,14.8,25,9),(s.UD,.05,-1.8,2.3,14.0,21,7),(.9,.15,-1.9,2.1,12.6,13,2),(s.KON,.40,-2.1,2.05,11.0,9,-3)]);b,c=tr(t,(s.UD,.36));return kam(x,y,z,D,p,a,b,c)
SC=dict(A=A(),B=Bb())
