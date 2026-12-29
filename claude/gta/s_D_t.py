# s_D_t.py — М2-3: пончиковая: вылет сквозь витрину, пончик-гигант катится следом
from ct import *
KON=3.5;CUT=[0,KON];shot=shot_(CUT);mir=lambda f:f if f<.42 else .42+(f-.42)*.6 if f<1.6 else 1.128+(f-1.6);BO=.25
_p=put([(0,-.3,24),(.25,-.3,18.),(.5,-.2,12.5),(1.0,-.2,3.),(1.4,-1.0,-2.6),(1.9,-.2,-5.6),(2.5,5.,-7.0),(3.4,22,-7.2),(4,34,-7.2)])
def pt(t): x,y,a=_p(t);return x,y,(a or 0)
def hero(t):
    x,y,a=pt(t);u=(t-.42)/.62;z=.25*(1-min(1,max(0,u)))+(.8*math.sin(math.pi*u) if 0<u<1 else 0)+(.10*math.exp(-(t-1.04)*4)*abs(S_((t-1.04)*14)) if u>=1 else 0)
    return x,y,z,a+.35*math.exp(-((t-1.75)/.35)**2),(.05*math.exp(-(t-1.04)*4)*S_((t-1.04)*16) if u>=1 else -.10*(1-2*max(0,min(1,u)))*(u>0)),.09*math.exp(-((t-1.8)/.4)**2)
PAD=.95                                                                # пончик сорвался с крыши
def ponch(t):                                                         # стоит колесом; дырка вдоль Y; катится по x после поворота
    z0=5.68;P=(0,11.6)
    if t<PAD: k=.12*ss(t,.4,PAD)*S_(t*17);return Tr(P[0],P[1]-1.0*ss(t,.6,PAD),z0)@Rx(-.0+k)
    d=t-PAD;h,T_=prygi(d,z0,1.0,11.,.42,3);y=P[1]-1-9.5*(1-math.exp(-d*1.35))/1.35*1.05;yaw=0.;dx=max(0,d-.75);x=5.2*dx*dx+0
    return Tr(x,y,h)@Rz(yaw)@Tr(0,0,2.04)@Ry((x/2.0) if 1 else 0)@Tr(0,0,-2.04)
def akt(t): return dict(ponch=ponch(t),s0=(0,0,0) if t<BO else None,s1=(0,0,0) if t>=BO else None)
def mesto(n,t): x,y,z,r=MEST0[n];return lok((x,y,z),hero(t)),r
def shary(t): return {n:mesto(n,t) for n in('us','br','in','au')}
VSP=[(BO+.05,(0,13,2.5),.5)]
svet=lambda t:(pt(t)[0],min(6,pt(t)[1]),0)
rul=lambda t:.35*ss(t,1.3,1.6)*(1-ss(t,2.1,2.5))
def kam(f):
    t=mir(f);q=KEY(t,[(0,.2,-12.5,1.6,0,10,4.4,24),(.7,.3,-12.5,1.45,0,9,3.6,24),(1.3,.4,-12.6,1.3,0,4,2.8,24),(2.1,.8,-12.7,1.35,1.2,0,2.2,24),(3.0,1.2,-12.8,1.5,6.,0,1.9,24),(4,1.3,-12.8,1.5,8,0,1.9,24)]);dx,dy=tr(t,(BO,.10),(1.04,.12),(PAD+.95,.16));return (q[0]+dx,q[1],q[2]+dy),(q[3]+dx,q[4],q[5]),q[6]
