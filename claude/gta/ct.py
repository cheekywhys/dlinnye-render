# ct.py — общие движения для 3D-сцен (без Блендера): позы, камера, кувырки. Позы: (x,y,z,yaw,тангаж,крен) или матрица 4×4 numpy
import math,numpy as np
from pog_t import ss,mx,KEY,proj,tr,lok,S_
FPS=30
def Rx(a): c,s=math.cos(a),math.sin(a);return np.array([[1,0,0,0],[0,c,-s,0],[0,s,c,0],[0,0,0,1.]])
def Ry(a): c,s=math.cos(a),math.sin(a);return np.array([[c,0,s,0],[0,1,0,0],[-s,0,c,0],[0,0,0,1.]])
def Rz(a): c,s=math.cos(a),math.sin(a);return np.array([[c,-s,0,0],[s,c,0,0],[0,0,1,0],[0,0,0,1.]])
def Tr(x,y,z): m=np.eye(4);m[:3,3]=(x,y,z);return m
def P2M(P): return P if isinstance(P,np.ndarray) else Tr(*P[:3])@Rz(P[3] if len(P)>3 else 0)@Rx(P[4] if len(P)>4 else 0)@Ry(P[5] if len(P)>5 else 0)
def tm(P,p): return tuple((P2M(P)@np.array([*p,1.]))[:3])             # точка предмета → мир
def shot_(CUT): return lambda f:max(i for i in range(len(CUT)-1) if f>=CUT[i]) if f>0 else 0
def prygi(d,z0,vz,g=11.,k=.4,n=3):                                     # высота с подскоками, и доля пути до покоя
    T1=(vz+math.sqrt(vz*vz+2*g*z0))/g
    if d<T1: return z0+vz*d-g*d*d/2,T1
    v=(g*T1-vz)*k;e=d-T1;TT=T1
    for _ in range(n):
        T2=2*v/g;TT+=T2
        if e<T2: return v*e-g*e*e/2,TT
        e-=T2;v*=k
    return 0.,TT
def _TT(z0,vz,g,k,n):
    T1=(vz+math.sqrt(vz*vz+2*g*z0))/g;v=(g*T1-vz)*k;t=T1
    for _ in range(n): t+=2*v/g;v*=k
    return t
def kuv(d,P,V,wx=6.,wz=.8,vz=7.,c=.65,g=11.,k=.4,tr_=1.2,n=3,polov=None):    # машину/предмет подбросило: P поза в миг удара, V=(vx,vy) скорость, ложится на крышу или на колёса
    x,y,z,a=P[:4];h,_=prygi(d,max(0,z),vz,g,k,n);T=_TT(max(0,z),vz,g,k,n);u=min(1,d/T);N=polov if polov is not None else round(wx*T/math.pi);an=N*math.pi*(1-(1-u)**1.5)
    s=(1-math.exp(-d*tr_))/tr_;return Tr(x+V[0]*s,y+V[1]*s,h+c+.12*abs(math.sin(an)))@Rz(a+wz*(1-math.exp(-d*1.5)))@Rx(-an)@Tr(0,0,-c)
def put(L):                                                           # путь по точкам (t,x,y) с гладкой скоростью: Катмулл–Ром → x,y,yaw (нос в −Y при 0)
    def f(t,q=.04):
        def p(t):
            i=max(0,min(len(L)-2,sum(1 for l in L if l[0]<=t)-1));a,b=L[i],L[i+1];u=(t-a[0])/(b[0]-a[0]);p0=L[i-1] if i else [2*m-n for m,n in zip(a,b)];p3=L[i+2] if i+2<len(L) else [2*n-m for m,n in zip(a,b)]
            h=b[0]-a[0];o=[]
            for j in(1,2): m0=(b[j]-p0[j])/(b[0]-p0[0])*h;m1=(p3[j]-a[j])/(p3[0]-a[0])*h;o.append((2*u**3-3*u*u+1)*a[j]+(u**3-2*u*u+u)*m0+(3*u*u-2*u**3)*b[j]+(u**3-u*u)*m1)
            return o
        x,y=p(t);x1,y1=p(t+q);x0,y0=p(t-q);dx,dy=x1-x0,y1-y0;return x,y,(math.atan2(dx,-dy) if abs(dx)+abs(dy)>1e-4 else None)
    return f
MEST0=dict(us=(.52,-.02,1.30,.40),br=(-.50,.02,1.28,.38),**{'in':(.02,.74,1.22,.31)},au=(-.60,1.50,1.33,.37))
def bum_kach(t,t0,k=.05): return k*math.exp(-(t-t0)*4)*S_((t-t0)*18)*(t>t0)
