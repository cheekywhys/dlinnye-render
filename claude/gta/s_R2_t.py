# М9-2: Австралия падает вдоль небоскрёба на Кевина. «Летать умеешь?»
from dvig import *
ZT=40.;TP=5.6;TV2=12.4                                                # плюх; Кевин кусает вертолёт
def Z(t):
    if t<TP: return ZT+.4+ (TP-t)*24
    return ZT
def pryg(t): return ss(t,TV2-.45,TV2)*(1-ss(t,TV2+.45,TV2+1.0))
def au(t):
    if t<TP: w=min(1,(TP-t)/.6);return (.6+.5*S_(t*1.3)*w,-6.5+.4*S_(t*1.9)*w,Z(t))
    e=t-TP;d=max(0,e-1.15)
    if e<1.0: return None
    u=pryg(t);return (-.50-2.6*u,-7.35-3.2*u,ZT+mx(-1.2,.98,ss(e,1.0,1.6))+.26*ss(e,1.,1.6)+.06*S_(t*2.6)+1.3*u+.6*math.sin(math.pi*min(1,u)))
def kev(t):                                                           # точка пасти, длина, наклон
    e=t-TP
    if e<.8: return None
    u=ss(e,.9,1.6);return (.55,-6.6,ZT-.1+mx(-1.4,.10,u)+.06*S_(t*2.6)),4.6,0.
make(globals(),KON=18.6,V=0.,Y0=0.,geroj='net',karta=('terrasa',4,28),VST=False,kach=0.,EKIP=(),VYS=lambda t:ZT,SVZ=lambda t:Z(t) if t<TP else ZT,CELY=-7.,shake=.4,
 RC={117:1.2,118:7.9,119:10.75+3.2,120:17.1},DEN=(1598000,1598000),LIV=(11900000,12000000),ZV=[(0,0)],OG=((10.6,TV2),),
 EX=[dict(n='au',P=au,r=.48,z=.1,bezsh=lambda t:True)],
 VR=[dict(v='heli',x=-6.2,g=-13.5,z=2.4,a=9.4,b=TV2+.62,sm='pad',yaw=math.pi-.4,rel=1,dno=-60)],
 KAM=[(0,lambda t:((-3.0,-11.5,Z(t)-1.6),(.6,-6.5,Z(t)+.3),26)),(3.4,lambda t:((1.2,-6.0,Z(t)+3.6),(.4,-7.0,Z(t)-10),24)),(4.9,lambda t:((-7.5,-15.5,ZT+1.2),(.6,-6.5,mx(ZT+9,ZT+1.0,ss(t,5.05,TP))),22)),(7.0,lambda t:((-1.6+.5*ss(t,7,10.4),-13.4+.9*ss(t,7,10.4),ZT+1.9),(.1,-6.5,ZT+1.0),25)),
  (10.4,lambda t:((5.6,-3.6,ZT+2.6),(-3.6,-11.5,ZT+1.2+.4*ss(t,10.4,12)),21)),(13.7,lambda t:((-.6+.9*ss(t,13.7,17),-12.2+.8*ss(t,13.7,17),ZT+1.7),(.35,-6.5,ZT+1.05),27)),(17.0,lambda t:((.2,-11.2+.8*ss(t,17,18.6),ZT+1.4),(.0,-6.5,ZT+1.05),31))])
def cen_(i): P=P2M(vr(i,VR[i]['b']-.001));return tuple(P[:3,3]+np.array([0,0,1.2]))
VSP=[(TV2+.62,cen_(0),.6)]
