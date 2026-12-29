# obsh.py — общее для миссий: камера, табло, запуск
from banda import *
from b1 import *
import b1 as B1_
def foto(n): return np.array(cv2.resize(cv2.imread(GD+'bg/m/%s.jpg'%n),(W,H),interpolation=cv2.INTER_AREA)[...,::-1]).astype(np.float32)
_FT={}
def FT(n):
    if n not in _FT: _FT[n]=foto(n)
    return _FT[n].copy()
def kamk(f,K,t):
    if not K or t<K[0][0]: return f
    a=max(k for k in K if k[0]<=t);n=[k for k in K if k[0]>t]
    if not n: return nz_(f,*a[1:4])
    n=n[0];u=ss(t,a[0],n[0]);return nz_(f,*[mx(a[j],n[j],u) for j in(1,2,3)])
def trub(f,L,w=7,cl='#c9a26a'):                                       # трос/верёвка по точкам
    def fn(c):
        for q,col in((w+6,'#1a0a12'),(w,cl)):
            c.move_to(*L[0]);[c.line_to(*p) for p in L[1:]];c.set_line_join(1);c.set_line_cap(1);c.set_source_rgb(*hx(col));c.set_line_width(q);c.stroke()
    return ov(f,fn)
def tros(x0,y0,x1,y1,sl,t,n=18): return [(mx(x0,x1,i/n),mx(y0,y1,i/n)+sl*math.sin(math.pi*i/n)+5*s_(t*30+i*.9)*math.sin(math.pi*i/n)) for i in range(n+1)]
def kub(t,sp=1.): return int(t*sp*12)%12*30                             # кадр кувырка (шаг 30)
def P30(a): a=int(round(a/30.))*30%360;return a
def zemlya(f,x,y,t,k=1.,n=5,cl=(.8,.7,.85)):                             # пыль из-под колёс/волочения
    for i in range(n): t0=math.floor(t*7-i)/7;f=dym(f,x-(t-t0)*300*k,y,t,t0,3,.45*k,cl,.6)
    return f
def kupyury(f,t,t0,x,y,n=40,k=1.,g=700,life=2.6,sd=1):                      # купюры разлетаются и планируют
    d=t-t0
    if not 0<=d<life: return f
    r=np.random.default_rng(sd);Q=r.uniform(-1,1,(n,5))
    def fn(c):
        for a,b,p,q,z in Q:
            v=1-math.exp(-d*3);X=x+a*900*k*v+40*s_(d*5+p*9);Y=y+(b-.6)*620*k*v+g*.22*d*d+30*s_(d*6+q*7)
            if -80<X<W+80 and -80<Y<H+80: c.save();bill(c,X,Y,(.55+.5*abs(z))*k,p*3+d*4*q,.35+.65*abs(s_(d*7+p*8)));c.restore()
    return ov(f,fn)
def meshki(f,L):                                                      # мешки с деньгами [(x,y,k,угол)]
    for x,y,k,a in L: f=ov(f,on(T(x,y,k,a),meshok,0.))
    return f
def sosiska(c,x,y,k,a):
    c.save();c.translate(x,y);c.rotate(a);c.scale(k,k);rr(c,-46,-20,92,40,20);fs(c,'#e2a356',6);rr(c,-58,-12,116,24,12);fs(c,'#c8371c',5);c.move_to(-44,0)
    for i in range(1,9): c.line_to(-44+i*11,(-7 if i%2 else 7))
    c.set_source_rgb(*hx('#ffd23a'));c.set_line_width(5);c.stroke();c.restore()
def mission(name,SC,C,CAM,ZV,dengi_,live_,vis=lambda t:1):
    """запуск: name.py s лист t… | r от до папка | k файл t"""
    def frame(t):
        i=max(k for k in range(len(SC)) if t>=C[k]);f=kamk(SC[i](t),CAM.get(i),t);f=bloom(np.clip(f,0,400),.38,185)
        if vis(t): a,n=[q for q in ZV if q[0]<=t][-1];f=tablo(f,t,n,a if n else -9,dengi_(t),live_(t),0,1.)
        return np.clip(f,0,255).astype(np.uint8)
    if len(ARZ)>1 and ARZ[0].endswith(name+'.py'):
        cv2.setNumThreads(1)
        if ARZ[1]=='s':
            o=[]
            for q in ARZ[3:]: im=cv2.resize(frame(float(q)),(640,360),interpolation=cv2.INTER_AREA);cv2.putText(im,q,(8,350),0,.6,(255,255,0),2);o.append(im)
            o+=[np.zeros((360,640,3),np.uint8)]*(-len(o)%3);Image.fromarray(np.vstack([np.hstack(o[i:i+3]) for i in range(0,len(o),3)])).save(ARZ[2],quality=88)
        elif ARZ[1]=='k': Image.fromarray(frame(float(ARZ[3]))).save(ARZ[2],quality=92)
        else:
            os.makedirs(ARZ[4],exist_ok=True)
            for n in range(int(ARZ[2]),int(ARZ[3])): cv2.imwrite('%s/%04d.jpg'%(ARZ[4],n),frame(n/30)[...,::-1],[1,95])
    return frame
def krut(f,k,x,y,ppm,a,an,R,**kw):                                      # предмет катится: вращение вокруг центра, y — земля, R — радиус в метрах
    r=R*ppm;return spr(f,k,x-r*math.sin(an),y-r+r*math.cos(an),ppm,a,an=an,**kw)
def vsplesk(f,x,y,t,t0,k=1.,T_=1.15,sd=0):                              # столб воды короной
    d=t-t0
    if not 0<=d<T_: return f
    r=np.random.default_rng(40+sd);Q=r.uniform(0,1,(11,4));u=d/T_;hh=math.sin(math.pi*min(1,u*1.05)**.7)
    def fn(c):
        for e,cl in((6,'#1c1440'),(0,'#7fd4f4')):
            for i,q in enumerate(Q):
                a=(i-5)/5;X0=x+a*70*k;X1=x+a*(120+150*u)*k;h=(150+190*q[0])*(1-.45*abs(a))*hh*k;w=(24+16*q[1])*k*(1-.35*u)+e
                c.move_to(X0-w,y);c.curve_to(X0-w,y-h*.6,X1-w*.5,y-h*.9,X1,y-h-e);c.curve_to(X1+w*.5,y-h*.9,X0+w,y-h*.6,X0+w,y);c.close_path();c.set_source_rgb(*hx(cl));c.fill()
        for i,q in enumerate(Q): a=(i-5)/5;c.move_to(x+a*70*k-6*k,y-8);c.curve_to(x+a*80*k-6*k,y-60*hh*k,x+a*100*k,y-110*hh*k,x+a*(116+140*u)*k,y-(140+170*q[0])*(1-.45*abs(a))*hh*k);c.set_source_rgba(1,1,1,.85);c.set_line_width(7*k*(1-u)+2);c.set_line_cap(1);c.stroke()
        for q in np.random.default_rng(80+sd).uniform(-1,1,(16,3)):
            X=x+q[0]*330*k*d*1.4;Y=y-(420+260*q[1])*k*d+820*k*d*d
            if Y<y: [(c.new_path(),c.arc(X,Y,(9+7*abs(q[2]))*k+e,0,7),c.set_source_rgb(*hx(cl)),c.fill()) for e,cl in((4,'#1c1440'),(0,'#d8f4ff'))]
        c.save();c.translate(x,y);c.scale(1,.24);c.arc(0,0,(90+330*u)*k,0,7);c.restore();c.set_source_rgba(1,1,1,.8*(1-u));c.set_line_width(9*k);c.stroke()
    return ov(f,fn)
# общее для миссий 3–4
def KRI(t): return A(WOW,cl=.20+.18*abs(s_(t*9)),yaw=.25*s_(t*3),px=.4*s_(t*3))
GA=dict(mx=SHRAM,pl=tsep,tr=tsep,za=tsep)
def kirpichi(f,t,t0,x,y,n=40,k=1.,sd=1):
    d=t-t0
    if not 0<=d<1.8: return f
    Q=np.random.default_rng(sd).uniform(-1,1,(n,4))
    def fn(c):
        for q in Q:
            z=1+1.6*d*abs(q[3]);X=x+q[0]*900*k*d;Y=y+(q[1]-.5)*620*k*d+760*d*d
            if Y<H+60: c.save();c.translate(X,Y);c.rotate(q[2]*3+d*8*q[3]);c.scale(z*k,z*k);rr(c,-26,-13,52,26,4);fs(c,('#8a3a34','#a8504a','#6a2a2c')[int(abs(q[2])*3)%3],4);c.restore()
    return ov(f,fn)
