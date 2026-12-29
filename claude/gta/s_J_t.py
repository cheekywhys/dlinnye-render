# s_J_t.py — М3-1: тупик. Австралия делает выход
from ct import *
KON=6.9;CUT=[0,2.35,3.85,5.2,KON];shot=shot_(CUT);mir=lambda f:f
STY=15.;AX,AZ=-1.9,1.45                                                # стена; дыра Австралии
PR1=3.22;PR2=5.97                                                      # пробил Австралия; пробила машина
_p=lambda t:mx(-13,5.2,1-(1-min(1,t/1.15))**2.2)
def hero(t):
    y=_p(t);x=0;a=math.pi+.55*math.exp(-((t-.85)/.28)**2)*(t<1.6)+.0
    if t>5.35: d=t-5.35;y=5.2+.5*24*d*d*.9;a=math.pi+.05*S_(t*40)*(d<.35)
    return x,y,.02*abs(S_(t*37))*(t<1.1 or t>5.0)+(.18*abs(S_((t-PR2)*9)) if t>PR2 else 0),a,.05*math.exp(-abs(t-1.05)*6)*-1-.05*ss(t,5.35,5.5),.05*math.exp(-((t-.9)/.25)**2)
def put_h(t): return hero(t)[1]
def au(t):
    a,r=MEST0['au'][:3],.37;P0=lok(a,hero(min(t,2.62)))
    if t<2.62: return P0,r,0.
    u=(t-2.62)/(PR1-2.62);D=(AX,STY,AZ)
    if u<1: return tuple(mx(p,q,u) for p,q in zip(P0,D))[:2]+(mx(P0[2],AZ,u)+1.6*math.sin(math.pi*u),),r,-u*2*math.pi
    d=t-PR1;y=mx(STY,17.2,1-math.exp(-d*5));q=ss(t,3.75,4.0);return (AX,mx(y,15.3,q),mx(mx(AZ,.45,min(1,d*3)),1.35,q)+.05*S_(t*4)*q),mx(r,.42,q),0.
def kop_(i,t):
    d=t-(5.55,5.85)[i];y=mx(-26,4.4-2.6*i,1-(1-min(1,max(0,d)/.9))**2) ;return ((-1.7,1.9)[i],y,0,math.pi+(-1)**i*.5*ss(d,.4,.9),0,0) if d>-.3 else None
def akt(t): return dict(w0=(0,0,0) if t<PR1 else None,w1=(0,0,0) if PR1<=t<PR2 else None,w2=(0,0,0) if t>=PR2 else None,k0=kop_(0,t),k1=kop_(1,t))
def mesto(n,t): 
    if n=='au': return au(t)[:2]
    x,y,z,r=MEST0[n];return lok((x,y,z),hero(t)),r
def shary(t): return {n:mesto(n,t) for n in('us','br','in','au')}
VSP=[]
svet=lambda t:(0,min(hero(t)[1],14),0)
def kam(f):
    t=mir(f);i=shot(f)
    if i==0: q=KEY(t,[(0,1.6,-6.2,2.2,0,8,1.4,22),(1.2,1.5,-6.0,2.1,0,9,1.7,23),(2.35,1.0,-2.6,1.9,0,9,1.8,27)]);dx,dy=0,0
    elif i==1: q=KEY(t,[(2.35,2.6,1.4,1.7,-.6,12,1.7,24),(3.85,2.4,2.0,1.7,-1.,13,1.6,25)]);dx,dy=tr(t,(PR1,.10))
    elif i==2: q=KEY(t,[(3.85,-1.2,8.4,1.6,-1.7,15,1.45,30),(5.2,-1.3,9.2,1.55,-1.8,15,1.42,31)]);dx,dy=0,0
    else: q=KEY(t,[(5.2,2.6,-3.6,1.3,0,9,1.5,23),(5.9,2.7,-3.4,1.4,0,13,1.7,23),(6.9,2.4,-1.6,1.6,0,15,1.7,23)]);dx,dy=tr(t,(PR2,.16))
    return (q[0]+dx,q[1],q[2]+dy),(q[3]+dx,q[4],q[5]),q[6]
