# dv2.py — общее для рисовки поверх 3D. Сцена s_X_2.py: from dv2 import *; init('X'); AT…; def frame(n); main(frame)
import sys;_A=sys.argv[:];sys.argv=['x',_A[1] if len(_A)>1 else '/tmp','net']
import pog2 as P2,importlib
from pog2 import *
from ct import tm,P2M,ss,mx
D3=_A[1] if len(_A)>1 else '/tmp'
class _G: T=None
def init(q):
    m=importlib.import_module('s_%s_t'%q);P2.T=m;P2.D3=D3;_G.T=m;AT.clear();return m
Kadr=P2.Kadr
def sh2(k,f,n,g,P,r,z=.12,**kw):                                       # шар в мире
    x,y,q,p=k.P(P)
    if q<.6 or not -400<x<W+400: return f
    return k.za(f,lambda w:B(w,n,g,k.f,x,y+r*p,r*p,**{**SVET,**kw}),q-r*z)
def ruk(k,f,L,dz=.3):                                                 # перчатки: [(точка мира, угол, отраж, размер)]
    Q=[(k.P(P),a,fl,s) for P,a,fl,s in L];Q=[q for q in Q if q[0][2]>.6]
    if not Q: return f
    return k.za(f,lambda w:ruki(w,[(p[0],p[1],s*p[3],a,fl) for p,a,fl,s in Q]),min(p[2] for p,*_ in Q)-dz)
def trosik(k,f,A,B_,prov=.25,w=.05,col='#d8b070'):                      # трос с провисом между точками мира
    P=[k.P([mx(a,b,u) for a,b in zip(A,B_)][:2]+[mx(A[2],B_[2],u)-prov*math.sin(math.pi*u)+.05*s_(k.t*31+u*9)*math.sin(math.pi*u)]) for u in np.linspace(0,1,14)]
    if min(p[2] for p in P)<.6: return f
    def fn(c):
        for e,cl in((1.6,'#1a0a12'),(1.,col)):
            for a,b in zip(P,P[1:]): c.move_to(a[0],a[1]);c.line_to(b[0],b[1]);c.set_line_cap(1);c.set_source_rgb(*hx(cl));c.set_line_width(max(2,w*a[3]*e));c.stroke()
    return k.za(f,lambda q:ov(q,fn),sum(p[2] for p in P)/len(P)-.4)
def ekip(k,f,G,car,mesto,sort=True,**kw):                              # экипаж по местам
    L=sorted(G,key=lambda n:-k.P(mesto(n,k.t)[0])[2])
    for n in L: P,r=mesto(n,k.t);f=sh2(k,f,n,G[n],P,r,rot=car[5]-car[3]*.0+.05*s_(k.f*4+len(n)*2+P[0]*.0),S=ST(k.f,1.5),**{**(RIC if n in('au','in') else RIM),**kw})
    return f
def rul_(k,f,car,z=1.06):
    return ruk(k,f,[(lok_((.40+sg*.18,-.62,z),car),sg*.4,-sg,.0012) for sg in(-1,1)],.35)
from pog_t import lok as lok_
def babah(k,f,P,t0,R=2.5,sd=0,zem=1): return P2.ogon3(k,f,P,t0,R,sd,zem)
def isk(k,f,P,t0,n=40,q=1.,cols=None):
    if not 0<=k.t-t0<1.1: return f
    x,y,z,p=k.P(P);kw=dict(cols=cols) if cols else {};return k.za(f,lambda w:iskry(w,x,y,k.t,t0,n,min(1.6,q*p/220),**kw),z-1.,2) if z>.7 else f
def baks(k,f,P,t0,n=50,v=6.,life=2.2,sd=1,vy=0):                         # купюры летят в мире
    d=k.t-t0
    if not 0<=d<life: return f
    r=np.random.default_rng(sd);Q=r.uniform(-1,1,(n,6));L=[]
    for q in Q:
        e=(1-math.exp(-1.8*d))/1.8;X=(P[0]+q[0]*v*e,P[1]+q[1]*v*e+vy*e,max(.05,P[2]+(2.4+abs(q[2])*v)*e-1.5*d*d));p=k.P(X)
        if p[2]>.7 and (not(0<=p[0]<W and 0<=p[1]<H) or k.z[int(p[1]),int(p[0])]>p[2]-.25): L.append((p,q))
    def fn(c):
        for (x,y,z,p),q in L:
            s=.17*p;c.save();c.translate(x,y);c.rotate(q[3]*3+d*4*q[4]);c.scale(1,.35+.65*abs(math.sin(d*6*q[5]+q[0]*5)));rr(c,-s,-s*.5,2*s,s,s*.1);fs(c,'#7fe08a',max(1.5,s*.09));c.new_path();c.arc(0,0,s*.28,0,7);c.set_source_rgb(.12,.45,.2);c.set_line_width(max(1,s*.09));c.stroke();c.restore()
    return ov(f,fn)
def puli_m(k,f,L,w=.03):                                              # трассеры: [(A,B,доля)]
    O=[]
    for a,b,u in L:
        pt=lambda v:[mx(m,n,v) for m,n in zip(a,b)];A0,A1=k.P(pt(max(0,u-.12))),k.P(pt(min(1,u)))
        if A0[2]>.7 and A1[2]>.7: O.append((A0,A1))
    for A0,A1 in O:
        q=max(2.,min(10,A1[3]*w))
        def fn(c): c.move_to(A0[0],A0[1]);c.line_to(A1[0],A1[1]);c.set_line_cap(1);c.set_source_rgba(1,.80,.30,.6);c.set_line_width(q*2.1);c.stroke_preserve();c.set_source_rgba(1,1,.88,1);c.set_line_width(q*.8);c.stroke()
        f=k.za(f,lambda w_:gl(ov(w_,fn),fn,12,.8),min(A0[2],A1[2]))
    return f
def ocher(t,a,b,ph=0.,v=4.,n=3,rz=.9):                                 # очередь из точки a в точку b
    o=[]
    for i in range(n): u=t*v+ph+i/n;q=int(u);r=np.random.default_rng(q*7+i*3+int(ph*97)).uniform(-1,1,3);o.append((a,[b[j]+r[j]*rz for j in range(3)],u-q))
    return o
def pal(k,f,A,B_,r=.42,ph=0): 
    a,b=k.P(A),k.P(B_)
    if a[2]<.6: return f
    an=math.atan2(b[1]-a[1],b[0]-a[0]) if b[2]>.6 else 1.5;return k.za(f,lambda w:vspyh(w,a[0],a[1],an,r*a[3],k.t,ph),a[2]-.15)
def fin(f,t,zv,dengi,live,bl=.28,new=-9): f=bloom(np.clip(f,0,400),bl,195);return np.clip(tablo(f,t,zv,new,int(dengi),live,0,1.),0,255).astype(np.uint8)
def kopbal(k,f,P,t,ph=0,storony=(-1,1),r=.26,g=None):                    # полицейские в окнах машины
    for sg in storony:
        C=lok_((sg*1.0,-.30,1.24+.08*s_(t*4+ph+sg)),P);n=('fr','it','jp','gb')[int(ph*2+(sg>0))%4]
        with policaj(n): f=sh2(k,f,n,g or ZLO,C,r,rot=.06*s_(t*7+ph),S=ST(t,1.),**RIC)
    return f
def main(frame):
    a=_A
    if len(a)<3: return
    if a[2]=='list':
        w=int(a[4]);I=[]
        for q in a[5:]: im=cv2.resize(frame(int(q)),(w,w*9//16),interpolation=cv2.INTER_AREA);cv2.putText(im,q,(8,w*9//16-10),0,.7,(255,255,0),2);I.append(im)
        nc=max(1,min(4,2400//w));I+=[I[0]*0]*(-len(I)%nc);Image.fromarray(np.vstack([np.hstack(I[i:i+nc]) for i in range(0,len(I),nc)])).save(a[3],quality=88)
    elif a[2]=='r':
        cv2.setNumThreads(2);os.makedirs(a[5],exist_ok=True)
        for n in range(int(a[3]),int(a[4])):
            if os.path.exists('%s/%05d.npz'%(D3,n)) and not os.path.exists('%s/%05d.jpg'%(a[5],n)): cv2.imwrite('%s/%05d.jpg'%(a[5],n),frame(n)[...,::-1],[1,95])
    elif a[2]=='spisok':
        cv2.setNumThreads(1);[cv2.imwrite('%s/%s.jpg'%(a[4],q.strip()),frame(int(q))[...,::-1],[1,95]) for q in open(a[3])]
