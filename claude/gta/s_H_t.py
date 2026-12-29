# s_H_t.py — М2-6: вертолёт в промзоне
from ct import *
KON=9.8;CUT=[0,2.75,5.7,KON];shot=shot_(CUT);mir=lambda f:f if f<6.55 else 6.55+(f-6.55)*.75;V=18.
def Yh(t): return 25-V*t
def hx(t): return 1.9*S_(t*1.7)*(1-.5*ss(t,5.4,6.2))
def hero(t): return hx(t),Yh(t),.012*S_(t*31)+.01*S_(t*47),1.9*1.7*math.cos(t*1.7)/V*1.4,.01*S_(t*23),.016*S_(t*17)-.05*math.cos(t*1.7)
PUSK=6.05;POP=6.5;ZEM=7.75                                              # пуск ракеты, попадание, удар об землю
def heli(t):
    f=lambda t:(mx(-14,-1.8,ss(t,.1,1.5))+1.6*S_(t*1.1)+0,Yh(t)+mx(24,12.5,ss(t,0,1.7))+1.2*S_(t*.9),mx(13,6.2,ss(t,0,1.6))+.5*S_(t*1.9),.12*S_(t*1.1),.16+.03*S_(t*2.),-.10*math.cos(t*1.1))
    if t<POP: return f(t)
    P=f(POP);d=min(t,ZEM)-POP;u=d/(ZEM-POP);e=t-ZEM
    if e<0: return P[0]+8.5*u*u,P[1]-V*.55*d,P[2]*(1-u*u)+1.9*math.sin(math.pi*min(1,u*1.1))*(1-u)+.2,P[3]+9.5*d,.16+.35*u,.5*S_(d*7)
    return P[0]+8.5,P[1]-V*.55*(ZEM-POP)-2.5*(1-math.exp(-e*2)),-.1,P[3]+9.5*(ZEM-POP)+.6*(1-math.exp(-e*2)),.35,1.15
def kd(i,t):
    y=Yh(t)+(9.5,13.5)[i]+1.*S_(t*.9+i);return ((-3.2,3.1)[i]+.3*S_(t*1.4+i),y,.012*S_(t*29),0,.01*S_(t*21),.012*S_(t*19)) if t<POP+.2 else ((-3.2,-1.)[i]-.0,kd(i,POP+.19)[1]-13*(t-POP-.2),0,.0,0,0)
BO=[(9.2,1.6,.10),(8.8,2.0,2.),(-9.0,2.35,1.),(-9.3,2.6,3.),(9.0,3.4,2.5),(9.3,3.7,4.),(-9.2,4.4,2.),(9.1,4.9,3.)]     # бочки у обочины: x, миг взрыва, сдвиг
def akt(t):
    a=dict(h=heli(t),k0=kd(0,t),k1=kd(1,t))
    for i,(x,t0,dy) in enumerate(BO): P=(x,Yh(t0)+dy+2,0,i);a['b%d'%i]=P if t<t0 else kuv(t-t0,P,(-2 if x>0 else 2,-6),0,2.,8.5,.62,polov=4) if t<t0+1.5 else None
    for i,(x,v,y0) in enumerate(((-4.9,11,-70),(-4.9,12,-160))): a['v%d'%i]=(x,y0+v*t,0,math.pi)
    return a
DU=[(1.75,2.6),(3.0,3.7),(4.1,5.2),(6.5,7.3)]
def mesto(n,t):
    x,y,z,r=MEST0[n];d=max([ss(t,a,a+.15)*(1-ss(t,b,b+.2)) for a,b in DU])
    if n=='br': k=ss(t,3.0,3.15)*(1-ss(t,5.3,5.6));x+=.42*k;z+=.12*k;d*=1-k     # вцепился в США
    return lok((x,y,z-(.32*d if n not in('au',) else 0)),hero(t)),r
def shary(t): return {n:mesto(n,t) for n in('us','br','in','au')}
VSP=[(POP,tuple(np.array(heli(POP)[:3])+(0,0,1.5)),.5),(ZEM,tuple(np.array(heli(ZEM)[:3])+(0,0,2.)),.9)]+[(t0,(x,Yh(t0)+dy+2,1.2),.35) for x,t0,dy in BO]
def kam(f):
    t=mir(f);i=shot(f);Y=Yh(t);X=hx(t)
    if i==0: q=KEY(t,[(0,1.9,-5.4,1.2,-1.0,10,3.4,21),(1.5,1.9,-5.4,1.2,-.6,10,3.1,21),(2.75,1.8,-5.2,1.25,-.5,8,2.7,23)]);return (.5*X+q[0],Y+q[1],q[2]),(.5*X+q[3],Y+q[4],q[5]),q[6]
    if i==1: q=KEY(t,[(2.75,.3,-4.6,1.6,.05,2,1.35,30),(5.7,.3,-4.4,1.6,.05,2,1.33,32)]);dx,dy=tr(t,*[(a,.03) for _,a,_ in BO]);return (.8*X+q[0]+dx,Y+q[1],q[2]+dy),(.85*X+q[3],Y+q[4],q[5]),q[6]
    dx,dy=tr(t,(POP,.05),(ZEM,.14));q=KEY(t,[(5.7,2.6,-3.2,1.5,-.9,6,2.6,23),(6.5,2.8,-4.0,1.6,-.6,8,3.4,21),(7.75,1.0,-8.0,1.8,3.5,7,1.9,22),(9.2,.4,-9.5,1.9,5.0,10,1.7,24)]);k=mx(1,.62,ss(t,6.6,7.6));yy=Yh(min(t,7.75))-V*.86*max(0,t-7.75);return (.5*X*k+q[0]+dx,yy+q[1],q[2]+dy),(.5*X*k+q[3]+dx,yy+q[4],q[5]),q[6]
