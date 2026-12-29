# s_O_t.py — М4-4: магазин взлетает на воздух, джип уносит всех, Германия с фонариком и чеком
from ct import *
KON=6.6;CUT=[0,3.75,KON];shot=shot_(CUT);mir=lambda f:f if f<.55 else .55+(f-.55)*.6 if f<1.9 else 1.36+(f-1.9)
BO=.5
MJ=dict(us=(.40,-.24,1.64,.40),br=(-.02,1.45,2.62,.40),**{'in':(-.40,-.22,1.58,.31)},au=(-1.12,.35,1.35,.37))
def hero(t):                                                          # джип: ждал у входа, срывается вправо
    d=max(0,t-.25);x=-1.5+1.5*d*d*4.2 if d<1.2 else -1.5+1.5*1.44*4.2+15.1*(d-1.2);z=.35*math.exp(-abs(t-.75)*4)*abs(S_((t-.55)*7))*(t>.55)
    return x,1.4,z,math.pi/2+.06*S_(t*6)*math.exp(-d),.05*math.exp(-abs(t-.8)*3)*(t>.5),.04*S_(t*11)*math.exp(-d)
def put_h(t): return hero(t)[0]
def mesto(n,t):
    x,y,z,r=MJ[n];P=lok((x,y,z),hero(t));i=dict(us=0,au=1,br=3).get(n,2);t0=.05+.10*i;u=min(1,max(0,(t-t0)/.42))
    if u<1: S0=((-2.5,-1.2,.2,1.5)[i],9.5,1.6);P=tuple(mx(a,b,u) for a,b in zip(S0,P))[:2]+(mx(S0[2],P[2],u)+1.3*math.sin(math.pi*u),)
    return P,r
def de(t): return (-.9,mx(9.2,3.2,ss(t,2.2,3.2)),.5+.04*abs(S_(t*6))*(t<3.3)),.5
def akt(t): return dict(s0=(0,0,0) if t<BO else None,s1=(0,0,0) if t>=BO else None)
def shary(t):
    o={n:mesto(n,t) for n in('us','br','in','au')}
    if t>2.1: o['de']=de(t)
    return o
VSP=[(BO,(0,10,3.),2.4),(BO+.25,(-4,9,2.),1.),(BO+.42,(4.,9,2.5),1.)]
svet=lambda t:(min(hero(t)[0],5) if t<2 else -.9,1.5 if t<2 else 2.5,0)
def kam(f):
    t=mir(f);i=shot(f);dx,dy=tr(t,(BO,.24),(BO+.25,.12),(BO+.42,.12))
    if i==0: q=KEY(t,[(0,-.6,-9.4,1.6,-.4,8,2.9,24),(.9,.0,-9.4,1.45,.6,6,2.7,24),(1.6,.8,-9.5,1.4,3.5,5,2.2,24),(2.3,.6,-9.4,1.5,1.0,6,2.0,25),(3.3,.2,-8.0,1.4,-.6,6,1.4,27)])
    else: q=KEY(t,[(3.2,-.5,-.9,1.05,-.85,4,.85,30),(6.0,-.45,-.3,1.0,-.85,4,.80,33)])
    return (q[0]+dx,q[1],q[2]+dy),(q[3]+dx,q[4],q[5]),q[6]
