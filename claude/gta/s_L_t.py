# s_L_t.py — М3-3: на джипе банды, Бразилия за пулемётом
from ct import *
KON=12.6;CUT=[0,4.1,8.7,KON];shot=shot_(CUT);mir=lambda f:f;V=17.
def Yh(t): return 30-V*t
def hx(t): return 1.7*S_(t*1.25)
def hero(t): return hx(t),Yh(t),.02*S_(t*31)+.015*S_(t*47),1.7*1.25*math.cos(t*1.25)/V*1.4,.014*S_(t*23),.026*S_(t*17)-.05*math.cos(t*1.25)
rul=lambda t:-.25*math.cos(t*1.25)
MJ=dict(us=(.40,-.24,1.64,.40),br=(-.02,1.45,2.62,.40),**{'in':(-.40,-.22,1.58,.31)},au=(-1.12,.35,1.35,.37))
def mesto(n,t): x,y,z,r=MJ[n];q=.05*abs(S_(t*9+x*3)) if n!='br' else .05*S_(t*60)*(OG(t));return lok((x,y,z+q),hero(t)),r
OG=lambda t:.9<t<9.7
# полиция: полоса, дистанция, появилась, подбита
KP=[(-3.4,9.5,-1,1.75),(3.5,12.,-1,2.75),(-3.2,10.5,1.6,4.7),(3.3,9.5,2.6,5.75),(0.2,13.,4.0,6.9),(-3.6,10.,5.2,8.0),(3.4,11.,6.2,9.2)]
def kp(i,t):
    x,g,a,b=KP[i]
    if t<a: return None
    f=lambda t:(x+.35*S_(t*1.5+i),Yh(t)+mx(34,g,ss(t,a,a+1.5))+.6*S_(t*1.1+i),.012*S_(t*29+i),0.,.01*S_(t*21),.012*S_(t*19+i))
    if t<b: return f(t)
    d=t-b;return kuv(d,f(b),((-1)**i*2.2,-V*.55),0,(-1)**i*1.1,(9,7.5,10,8.5,11,8,9.5)[i],polov=(3,2,3,4,3,2,3)[i],tr_=.8) if d<2.4 else None
def akt(t):
    a={'k%d'%i:kp(i,t) for i in range(len(KP))}
    for i,(x,v,y0) in enumerate(((-4.9,11,-50),(-4.9,12,-120),(-4.9,11,-190))): a['v%d'%i]=(x,y0+v*t,0,math.pi) if t<9.9 or i==2 else None
    for i,(k,s,yl,t0) in enumerate(((0,1,2.6,.6),(1,-1,-2.6,6.9),(2,1,2.6,8.8))): a['q%d'%i]=(s*12*(t-t0),-70*k+yl,0,s*math.pi/2)
    return a
def shary(t): return {n:mesto(n,t) for n in('us','br','in','au')}
VSP=[(b,tuple(np.array(P2M(kp(i,b-.001))[:3,3])+(0,-1,1.6)),.55) for i,(*_,b) in enumerate(KP)]
def kam(f):
    t=mir(f);i=shot(f);Y=Yh(t);X=hx(t);dx,dy=tr(t,*[(b,.07) for *_,b in KP])
    if i==0: q=KEY(t,[(0,-2.0,-6.4,1.7,.3,6,1.9,23),(1.6,-1.6,-5.8,1.8,.2,5,2.05,24),(2.4,-.9,-4.8,2.3,.0,3,2.3,26),(4.1,-.9,-4.6,2.3,.0,3,2.3,27)])
    elif i==1: q=KEY(t,[(4.1,2.8,-4.6,1.5,-.6,7,2.0,22),(6.4,3.0,-5.6,1.7,-.8,8,2.0,21),(8.7,2.4,-5.8,2.0,-.6,8,2.0,22)])
    else: q=KEY(t,[(8.7,-1.0,-5.0,1.9,0,3,1.85,27),(9.8,-.9,-4.8,1.9,0,2.5,1.8,28),(11.0,-.75,-4.0,1.75,-.12,1,1.62,33),(12.6,-.7,-3.9,1.7,-.12,1,1.6,34)])
    r=.012*OG(t);return (.7*X+q[0]+dx+r*S_(t*71),Y+q[1],q[2]+dy+r*S_(t*83)),(.8*X+q[3],Y+q[4],q[5]),q[6]
