# s_I_t.py — М2-7: прыжок через разведённый мост
from ct import *
A_=math.radians(24);LP=22.;ZD=0.                                      # угол подъёма, длина крыла; дорога по z=0, петли в y=0 и y=-YG
YG=LP*math.cos(A_)*2+15.;VK=LP*math.cos(A_);HK=LP*math.sin(A_)          # полный проём, край крыла: вынос и высота
KON=8.9;CUT=[0,3.35,6.9,KON];shot=shot_(CUT);V=21.
TK=3.45                                                                # отрыв от края (время мира)
def mir(f): return f if f<3.5 else 3.5+(f-3.5)*.42 if f<6.9 else 3.5+3.4*.42+(f-6.9)
Y0=-VK+V*TK
G=9.8;VZ=V*math.tan(A_)*.93
def _vz():
    d=YG-2*VK+5;T=d/V;return T
TP=1.27                                                                # полёт до второго крыла
def Yh(t): return Y0-V*t if t<TK+TP else Y0-V*(TK+TP)-(16*(t-TK-TP)*(1-.0*(t)))
def Zdor(y):                                                          # высота дороги под точкой
    if y>0: return 0.
    if y>-VK: return -y*math.tan(A_)
    if y>-YG+VK: return None
    if y>-YG: return (y+YG)*math.tan(A_)
    return 0.
YL=Yh(TK+TP);ZL=Zdor(YL) if Zdor(YL) is not None else HK
def hero(t):
    y=Yh(t);x=.9*S_(t*1.2)*(1-ss(t,1.8,2.6))
    if t<TK: z=Zdor(y);p=A_*ss(-y,-1.6,1.6);return x,y,z+.012*S_(t*31),0,-p+.01*S_(t*23),.012*S_(t*17)
    d=t-TK
    if d<TP: h=(ZL-HK+.5*G*TP*TP)/TP;z=HK+h*d-.5*G*d*d;return x,y,z,.10*S_(d*2),-A_+(A_*2)*ss(d,.15,TP)+.06*S_(d*5),.10*S_(d*3.1)
    e=d-TP;z=Zdor(y);p=A_*(1-ss(-y-YG,-1.8,1.8));return x,y,z+.45*abs(S_(e*7))*math.exp(-e*3.5),.16*S_(e*5)*math.exp(-e*1.5),p+.05*math.exp(-e*4)*S_(e*17),.05*S_(e*6)*math.exp(-e*2)
def kop_(i,t):                                                        # полиция не долетает
    dt=(.62,1.0,1.45)[i];x=(-2.2,2.0,-.2)[i];v=(9.,8.,7.)[i];tk=TK+dt;y0=-VK
    if t<tk: s=tk-t;e=min(s,.6);y=y0+v*e+9.*e*e+(v+10.8)*max(0,s-.6);return x,y,Zdor(y),0,-A_*ss(-y,-1.6,1.6),.012*S_(t*18+i)
    d=t-tk;z=HK+v*math.tan(A_)*.62*d-.5*G*d*d;ZW=-6.8
    if z<ZW-2: return None
    return Tr(x,y0-v*d,z+.7)@Rx(-A_+(1.5+.5*i)*d*1.35)@Ry((-1)**i*.5*d)@Tr(0,0,-.7)
def voda_t(i):
    a=TK+(.62,1.0,1.45)[i];b=a
    while kop_(i,b) is not None and P2M(kop_(i,b))[2,3]>-6.2 and b<a+6: b+=.01
    return b,tuple(P2M(kop_(i,b-.01))[:3,3])
VT=[voda_t(i) for i in range(3)]
def akt(t): return {'k%d'%i:kop_(i,t) for i in range(3)}
def mesto(n,t):
    x,y,z,r=MEST0[n];d=t-TK;w=ss(d,.1,.5)*(1-ss(d,TP-.25,TP));i=dict(us=0,br=1,au=2).get(n,3);return lok((x,y+.15*w*(i-1),z+w*(.55+.22*(i%3)+.10*S_(t*3+i))),hero(t)),r
def shary(t): return {n:mesto(n,t) for n in('us','br','in','au')}
VSP=[]
def put_h(t): return -Yh(t)
def kam(f):
    t=mir(f);i=shot(f);h=hero(t);Y=h[1];Z=h[2]
    if i==0: q=KEY(t,[(0,-1.5,-5.6,1.7,.2,5,1.4,24),(1.0,-1.2,-5.2,1.6,.1,2,1.3,28),(1.8,-1.1,-5.1,1.6,.1,2,1.3,29),(2.5,-1.3,-5.8,2.4,.1,2,1.0,25),(3.4,-1.4,-6.2,2.6,.0,1.5,.8,23)]);zz=Zdor(Y-3.5);zz=HK if zz is None else zz;return (h[0]*.6+q[0],Y+q[1],max(zz,Z)+q[2]),(h[0]*.6+q[3],Y+q[4],Z+q[5]),q[6]
    if i==1: q=KEY(t,[(3.35,-27,3,4.6,0,2,7.2,24),(4.0,-23,1.,5.2,0,0,1.5,25),(4.3,-9.5,-2.,1.6,0,0,1.6,26),(5.0,-8.6,-1.2,1.5,0,.2,1.5,28),(5.6,-9,1.,1.2,0,1,1.2,25)]);a=ss(t,3.6,4.1);return (q[0],mx(-VK-7,Y,a)+q[1],mx(0,Z,a)+q[2]),(q[3],mx(-VK-7,Y,a)+q[4],mx(0,Z,a)+q[5]),q[6]
    u=ss(t,4.9,6.8);dx,dy=tr(t,*[(a,.10) for a,_ in VT]);return (-21+dx,-24-2*u,mx(3.2,-2.,u)+dy),(0,-27.5,mx(1.0,-3.6,u)),mx(21,24,u)
