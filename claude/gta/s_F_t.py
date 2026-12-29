# s_F_t.py — М2-4: гигантский пончик катится следом, Германия в дырке
from ct import *
KON=11.0;CUT=[0,2.6,6.45,9.35,KON];shot=shot_(CUT);mir=lambda f:f if f<9.5 else 9.5+(f-9.5)*.65;V=17.
def Yh(t): return 32-V*t
def hx(t): return -.4+.9*S_(t*1.3)
def hero(t): return hx(t),Yh(t),.012*S_(t*31)+.01*S_(t*47),.07*math.cos(t*1.3),.01*S_(t*23),.016*S_(t*17)
HOP=1.45                                                              # пончик переехал машину Германии
def kd(t):
    P=lambda t:(1.5+.2*S_(t),Yh(t)+9.5,.012*S_(t*29),0.,.01*S_(t*21),.012*S_(t*19))
    if t<HOP: return P(t)
    p=P(HOP);d=t-HOP;s=(1-math.exp(-1.2*d))/1.2;return (p[0]+1.8*s,p[1]-15*s,0.,-3.6*s,0,0)
BAM=9.72;R=2.04
def ponP(t):                                                          # путь пончика: x, y, z
    y=Yh(t)+(mx(26,10.2,ss(t,0,1.5)) if t<1.5 else mx(10.2,7.6,ss(t,1.5,2.8)) if t<7.6 else mx(7.6,5.6,ss(t,7.6,9.3)));z=1.25*math.sin(math.pi*min(1,max(0,(t-HOP+.28)/.75)));z+=.55*abs(S_((t-2.3)*5))*math.exp(-(t-2.3)*1.1)*(t>2.3)+.07*abs(S_(t*7));return 1.5+.35*S_(t*.9),y,z
def ponch(t):
    if t>=BAM: return None
    x,y,z=ponP(t);return Tr(x,y,z)@Rx(0)@Rz(-math.pi/2+.07*S_(t*1.7))@Tr(0,0,2.04)@Ry(-y/R)@Tr(0,0,-2.04)
def de(t):
    if t<HOP: return lok((-1.0,-.35,1.26),kd(t)),.33
    if t<BAM: x,y,z=ponP(t);u=ss(t,HOP,HOP+.25);a=lok((-1.0,-.35,1.26),kd(HOP));return (mx(a[0],x-.35,u),mx(a[1],y,u) if u<1 else y,mx(a[2],z+2.04,u)),mx(.33,.62,u)
    d=t-BAM;x,y,z=ponP(BAM);return (x-1.2*d,y-15*(1-math.exp(-d))-.2,max(.45,2.04+6.5*d-6*d*d)),.45
CY=ponP(BAM)[1]-2.8
def akt(t):
    a=dict(kd=kd(t),ponch=ponch(t))
    k=round(-CY/70);a['p0']=None
    P=(1.2+11*(t-BAM),CY,0,math.pi/2);a['p0']=P if t<BAM else kuv(t-BAM,(1.2,CY,0,math.pi/2),(4,-9),0,1.1,7.5,.55,polov=3)
    for i,(x,v,y0,) in enumerate(((-4.7,11,-60),(-4.7,12,-120),(-4.7,11,-185))): a['v%d'%i]=(x,y0+v*(t-3),0,math.pi)
    for i,(k,s,yl,t0) in enumerate(((0,-1,-2.6,3.1),(0,1,2.6,.9),(1,1,2.6,7.5))): a['q%d'%i]=(s*12*(t-t0),-70*k+yl,0,s*math.pi/2)
    return a
DUCK=[(HOP,HOP+.9),(BAM,11)]
def mesto(n,t):
    x,y,z,r=MEST0[n];d=max([ss(t,a,a+.15)*(1-ss(t,b,b+.2)) for a,b in DUCK]);return lok((x,y,z-(.35*d if n!='au' else 0)),hero(t)),r
def shary(t): return {**{n:mesto(n,t) for n in('us','br','in','au')},'de':de(t)}
VSP=[]
svet=lambda t:(hero(t)[0],Yh(t)+(0 if not CUT[1]<=t<CUT[2] else 6.5),0)
def kam(f):
    t=mir(f);i=shot(f);Y=Yh(t);X=hx(t)
    if i==0: q=KEY(t,[(0,-1.6,-5.4,1.9,.8,8,1.7,23),(1.6,-1.7,-5.4,2.2,1.0,8,1.9,23),(2.6,-1.6,-5.2,2.1,1.0,7,1.8,24)]);dx,dy=tr(t,(HOP+.45,.08));return (.5*X+q[0]+dx,Y+q[1],q[2]+dy),(.5*X+q[3],Y+q[4],q[5]),q[6]
    if i==1: q=KEY(t,[(2.6,-6.4,5.6,1.7,1,5.6,1.8,20),(3.6,-6.2,7.0,1.75,1,7.2,1.95,24),(6.45,-5.6,7.3,1.85,1,7.4,2.02,29)]);return (q[0],Y+q[1],q[2]),(q[3],Y+q[4],q[5]),q[6]
    if i==2: q=KEY(t,[(6.45,-1.1,-4.9,1.65,.5,4,1.55,27),(8.4,-1.1,-4.9,1.7,.6,4,1.6,27),(9.35,-1.2,-5.0,1.7,.6,5,1.65,26)]);return (.7*X+q[0],Y+q[1],q[2]),(.7*X+q[3],Y+q[4],q[5]),q[6]
    dx,dy=tr(t,(BAM,.12));u=ss(t,9.35,10.6);return (-4.6+dx,CY-9.5,1.3+dy),(mx(.2,.6,u),mx(CY+7,CY-1,u),mx(1.5,2.2,u)),23
