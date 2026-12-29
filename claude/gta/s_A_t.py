# s_A_t.py — М1-1: банк взлетает, машина вылетает из дыры, сейф следом
from ct import *
KON=5.4;CUT=[0,KON];shot=shot_(CUT);mir=lambda f:f if f<.35 else .35+(f-.35)*.55 if f<1.55 else .35+1.2*.55+(f-1.55);BO=.12
_p=put([(.0,0,16.5),(.35,0,14.),(1.0,.1,4.0),(1.5,-.9,-1.2),(2.0,-.6,-3.6),(2.55,2.4,-5.0),(3.2,9.,-5.3),(3.9,22,-5.4),(5.,50,-5.4)])
def put_(t):
    x,y,a=_p(t);return x,y,(a or 0)
def zem(y): return .86 if y>9.5 else 0.
def hero(t):
    if t<.30: return None
    x,y,a=put_(t);u=(t-.30)/.92;z=.86*(1-min(1,u))+1.5*math.sin(math.pi*min(1,u)) if u<1 else .12*math.exp(-(t-1.22)*4)*abs(S_((t-1.22)*14))
    return x,y,z,a+.35*math.exp(-((t-2.1)/.35)**2),(-.16+.42*u if u<1 else .05*math.exp(-(t-1.22)*4)*S_((t-1.22)*16)),.09*math.exp(-((t-2.2)/.4)**2)
def sejf(t):
    d=.62;
    if t<.30+.40: return None
    x,y,a=put_(t-d);u=(t-.70)/.95
    if u<1: return tuple([x,y,0])and Tr(x+.2,y,.86*(1-u)+1.9*math.sin(math.pi*u)+1.0)@Rx(-u*2*math.pi)@Tr(0,0,-1.0)
    return x,y,.10*abs(S_((t-1.65)*13))*math.exp(-(t-1.65)*2)+.03*abs(S_(t*13)),a+.5*S_(t*4)*math.exp(-(t-1.65)*.8),0,.06*S_(t*11)
def bra(t):
    if t<.62: return None
    x,y,a=put_(t-.36);u=min(1,(t-.62)/.75);return x-.1,y,.42+.86*(1-u)+2.0*math.sin(math.pi*u)+(.34*abs(S_((t-1.37)*7)) if u>=1 else 0)
def akt(t): return dict(sejf=sejf(t),b0=(0,0,0) if t<BO else None,b1=(0,0,0) if t>=BO else None)
def mesto(n,t):
    if n=='br': return bra(t),.42
    x,y,z,r=MEST0[n];return lok((x,y,z),hero(t)),r
def shary(t): return {} if t<.31 else {n:mesto(n,t) for n in('us','in','au')+(('br',) if t>.62 else ())}
VSP=[(BO,(0,10.5,3.),2.2),(BO+.2,(-3.4,8,2),1.),(1.55,(4.6,8.5,2.),.8)]
svet=lambda t:(put_(max(t,.3))[0],min(4,put_(max(t,.3))[1]),0)
rul=lambda t:.35*ss(t,1.6,1.9)*(1-ss(t,2.4,2.8))
def kam(f):
    t=mir(f);q=KEY(t,[(0,0,-9.6,1.75,0,10,3.4,24),(.9,.2,-9.6,1.5,0,6,2.2,25),(1.6,.6,-9.8,1.35,-.3,2,1.4,26),(2.5,1.2,-10.,1.4,1.8,0,1.3,27),(3.3,1.6,-10.2,1.5,6.5,0,1.3,26),(5.,1.7,-10.2,1.6,8.,0,1.4,26)]);dx,dy=tr(t,(BO,.22),(1.22,.12),(1.6,.10));return (q[0]+dx,q[1],q[2]+dy),(q[3]+dx,q[4],q[5]),q[6]
