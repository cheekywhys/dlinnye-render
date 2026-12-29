# boj.py — бой: 3D-техника картинками, взрывы, трассеры, оружие, прохожие, трупы
from gl5 import *
TD=GD+'t3d/';FAR=dict(police=1.6,jeep=1.7,tank=1.75,heli=1.75,granata=2.6,super=1.6,sejf=2.4,bus=1.55,ponch=2.85,bochka=2.5,fonar=2.75,larek=2.75);LL=dict(sejf=2.6,bus=10.8,ponch=4.1,bochka=1.5,fonar=5.6,larek=3.2,police=5.4,jeep=5.0,tank=7.4,heli=7.6,super=5.0,bazuka=1.75,raketa=1.25,avtomat=1.35,pistol=.85,granata=.55,minigan=1.9);HH=dict(sejf=2.05,bus=3.2,ponch=4.08,bochka=1.25,fonar=5.4,larek=3.0,police=1.75,jeep=2.3,tank=2.4,heli=3.3,super=1.35)
_S={}
def SP(k,a,p=0,m=0):                                                # картинка техники → (rgba премульт., центр x,y, px на метр)
    q='%s_%03d%s_%d'%(k,a%360,'p%03d'%p if p else '',m)
    if q not in _S:
        im=cv2.imread(TD+q+('.png' if os.path.exists(TD+q+'.png') else '.webp'),-1);assert im is not None,q
        im=im[...,[2,1,0,3]].astype(np.float32)/255;im[...,:3]=np.minimum(im[...,:3],np.array([.90,.84,.80],np.float32)) if k=='super' and a in(0,15,345) else im[...,:3];im[...,:3]*=im[...,3:];ys,xs=np.where(im[...,3]>.01);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;yb=np.where((im[...,3]>.5).any(1))[0].max()
        D=LL[k]*FAR.get(k,1.6)*(1.85 if p else 1);_S[q]=(im[y0:y1,x0:x1],700-x0,(400 if p or k not in HH or k=='heli' else yb)-y0,1400*50/36/D)
        if len(_S)>60: _S.pop(next(iter(_S)))
    return _S[q]
def spr(f,k,x,y,ppm,a=90,p=0,m=0,an=0.,fl=1,tn=(1.06,1.,1.04),dk=1.,al=1.,clip=None,bl=0,sy=1.):   # y — земля (или центр, если кувырок)
    im,cx,cy,pp=SP(k,a,p,m);s=ppm/pp;h,w=im.shape[:2];co,si=math.cos(an)*s,math.sin(an)*s;C=np.array([[0,0],[w,0],[0,h],[w,h]],float)-(cx,cy);C[:,1]*=sy;X=C[:,0]*co*fl-C[:,1]*si+x;Y=C[:,0]*si*fl+C[:,1]*co+y
    x0,x1,y0,y1=max(0,int(X.min())-3),min(W,int(X.max())+4),max(0,int(Y.min())-3),min(H,int(Y.max())+4)
    if x1<=x0 or y1<=y0: return f
    M_=np.float32([[co*fl,-si*sy,x-x0-co*fl*cx+si*sy*cy],[si*fl,co*sy,y-y0-si*fl*cx-co*sy*cy]])
    if s<.5: im=cv2.resize(im,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);M_[:,:2]*=2
    q=cv2.warpAffine(im,M_,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR)*al
    if bl: q=cv2.blur(q,(int(bl),1))
    if clip is not None: q=q*clip[y0:y1,x0:x1,None]
    r=f[y0:y1,x0:x1];r*=1-q[...,3:];r+=q[...,:3]*np.array(tn,np.float32)*255*dk;return f
def ten(f,x,y,w,k=.7): return shad(f,[(x,y,w,max(6,w*.085),k)])
def mig(t,ph=0.): return 0 if s_(t*21+ph)>0 else 1
def polF(f,t,x,y,ppm,a=0,ph=0.,an=0.,fl=1):                          # полиция: машина, тень, маячок, фары
    y+=ppm*.012*s_(t*31+ph);f=ten(f,x,y,ppm*(1.15 if a in(0,15,345,180) else 2.6 if a in(90,270) else 2.),.75);m=mig(t,ph);f=spr(f,'police',x,y,ppm,a,0,m,an+.010*s_(t*13+ph),fl);yy=y-1.62*ppm;c=(255,40,50) if m==0 else (50,90,255);f=glow(f,x+(-.25 if m==0 else .25)*ppm,yy,ppm*.42,c,1.0)
    if a in(0,15,345): [f:=glow(f,x+sg*.70*ppm,y-.60*ppm,ppm*.20,(255,235,190),.9) for sg in(-1,1)]
    return f
# ---------- огонь
_e=np.random.default_rng(77);EX=[(_e.uniform(0,6.283),_e.uniform(.15,1.)**.6,_e.uniform(.30,.62),_e.uniform(0,.14),_e.uniform(-1,1)) for _ in range(34)]
def puh(c,P,col,ink=0):                                             # слитное облако: контур, потом заливка
    if ink:
        for x,y,r in P: c.new_path();c.arc(x,y,r+ink,0,7);c.set_source_rgb(*hx('#1a0a12'));c.fill()
    for x,y,r in P: c.new_path();c.arc(x,y,r,0,7);c.set_source_rgb(*col) if isinstance(col,tuple) else c.set_source_rgb(*hx(col));c.fill()
def vzryv(f,x,y,t,t0,R=300,zem=1,sd=0):                              # большой мультяшный взрыв
    d=t-t0
    if not 0<=d<1.9: return f
    E=EX[sd%5:]+EX[:sd%5];o=1-math.exp(-d*9);up=-R*.55*d*(1.6-.35*d)
    if d<.12: f=glow(f,x,y,R*1.5,(255,230,170),1.3*(1-d/.12))
    f=glow(f,x,y,R*1.25,(255,120,30),1.05*max(0,1-d/.75))
    def dymok(c):
        P=[(x+math.cos(a)*R*.92*q*o,y+math.sin(a)*R*.62*q*o*(1 if not zem or math.sin(a)<0 else .35)+up*(.6+.6*q),R*r*(.55+.6*o)*max(0,1-max(0,d-.55-e)/1.2)) for a,q,r,e,z in E]
        P=[p for p in P if p[2]>3];puh(c,P,'#38243a',7);puh(c,[(a_-r*.16,b_-r*.2,r*.74) for a_,b_,r in P],'#5a3f58')
    f=ov(f,dymok)
    def ogn(c):
        for col,s_k,te in(('#c4200f',.96,.80),('#ff5a12',.80,.68),('#ffa61e',.60,.54),('#ffe35a',.42,.40),('#fffbe0',.25,.24)):
            q_=max(0,1-d/te)**.6
            if q_>0: puh(c,[(x+math.cos(a)*R*.80*q*o*s_k**.35,y+math.sin(a)*R*.56*q*o*(1 if not zem or math.sin(a)<0 else .35)+up*.55,R*r*(.45+.6*o)*s_k*q_) for a,q,r,e,z in E],col,5 if s_k>.9 else 0)
    f=ov(f,ogn)
    if d<.34: u=d/.34;f=ov(f,lambda c:(c.save(),c.translate(x,y+(R*.1 if zem else 0)),c.scale(1,.34 if zem else 1),c.new_path(),c.arc(0,0,R*(.5+1.7*u),0,7),c.restore(),c.set_source_rgba(1,.95,.8,.85*(1-u)),c.set_line_width(30*(1-u)+2),c.stroke()))
    def obl(c):                                                     # обломки
        for i,(a,q,r,e,z) in enumerate(E[:20]):
            v=R*(3.+3.2*q);X=x+math.cos(a)*v*d;Y=y-abs(math.sin(a))*v*1.1*d+R*3.6*d*d
            if Y>y+R*.35: continue
            s=R*.05*(1+r);c.save();c.translate(X,Y);c.rotate(a+d*(9+6*z));poly(c,[(-s,-s*.5),(s*.8,-s*.8),(s,s*.4),(-s*.4,s*.8)]);fs(c,('#2a2440','#ff3a40','#8a90b0','#ffc93a')[i%4],4);c.restore()
    f=ov(f,obl);return iskry(f,x,y,t,t0,60,R/260)
def tryas(t,*Q):                                                    # тряска камеры: (момент, сила)
    a=sum(q*math.exp(-(t-b)*6) for b,q in Q if t>=b);return a*nz(t*2.4,1)*1.3,a*nz(t*2.6,5)*1.3
def vspyh(f,x,y,an,k,t,ph=0):                                         # пламя из ствола
    r=np.random.default_rng(int(t*30)+abs(int(ph))*77+500);n=9;L_=k*r.uniform(.8,1.25)
    def fn(c):
        for s,cl in((1.,'#ff7a14'),(.68,'#ffd23a'),(.38,'#fffdf0')):
            c.save();c.translate(x,y);c.rotate(an);c.new_path()
            for i in range(n*2): a=i*math.pi/n;q=(1.25*max(.32,math.cos(a/1.0)) if abs((a+math.pi)%(2*math.pi)-math.pi)<1.2 else .34)*(1 if i%2==0 else .45);c.line_to(q*L_*s*math.cos(a)+L_*.12,q*L_*s*.62*math.sin(a))
            c.close_path();c.set_source_rgb(*hx(cl));c.fill();c.restore()
    return ov(glow(f,x+math.cos(an)*L_*.4,y+math.sin(an)*L_*.4,L_*.8,(255,170,60),.9),fn)
def tras(f,L,w=7,col=(1,.86,.35)):                                    # трассеры: [(x0,y0,x1,y1,доля)]
    def fn(c):
        for x0,y0,x1,y1,u in L:
            a,b=max(0,u-.22),min(1,u);c.move_to(mx(x0,x1,a),mx(y0,y1,a));c.line_to(mx(x0,x1,b),mx(y0,y1,b));c.set_line_cap(1);c.set_source_rgba(*col,.55);c.set_line_width(w*2.1);c.stroke_preserve();c.set_source_rgba(1,1,.9,1);c.set_line_width(w*.8);c.stroke()
    return gl(ov(f,fn),fn,14,.9)
def och(t,x0,y0,x1,y1,ph=0.,v=5.,n=2,rz=60):                          # очередь пуль
    o=[]
    for i in range(n):
        u=(t*v+ph+i/n);k=int(u);r=np.random.default_rng(abs(k*13+int(ph*100)+i)+7);o.append((x0,y0,x1+r.uniform(-rz,rz),y1+r.uniform(-rz,rz),u-k))
    return o
stre=lambda t,ph=0,r=11.:s_(t*r*6.283+ph)>-.1
def ruki(f,T,rim=(1.,.93,.92)):                                       # перчатки: [(x,y,k,угол,отраж)]
    b=np.zeros((H,W,4),np.float32);[b:=put(b,KU,x,y,k,a,None,fl) for x,y,k,a,fl in T];return comp(f,b,.35,6)
def stvol(f,k,x,y,ppm,an=0.,fl=1,ogon=0,t=0.,ph=0,ruka=.6):             # оружие в руках: an — вверх плюс; возвращает кадр и дуло
    f=spr(f,k,x,y,ppm,90,0,0,-an*fl if fl>0 else an,fl);L_=dict(bazuka=1.02,avtomat=.78,pistol=.34,minigan=.90)[k]*ppm;dy=dict(bazuka=0,avtomat=-.02,pistol=-.05,minigan=0)[k]*ppm;A_=-an if fl>0 else math.pi+an;dx_,dy_=x+math.cos(A_)*L_,y+math.sin(A_)*L_+dy
    if ruka:
        for u,v in dict(bazuka=((.16,.17),(-.12,.18)),avtomat=((.24,.05),(-.12,.14)),pistol=((-.12,.13),),minigan=((-.18,.17),(-.38,.02)))[k]: q=u*ppm;f=ruki(f,[(x+math.cos(A_)*q-math.sin(A_)*v*ppm*(1 if fl>0 else -1),y+math.sin(A_)*q+math.cos(A_)*v*ppm*(1 if fl>0 else -1),ruka,-.2*fl,fl)])
    return (vspyh(f,dx_,dy_,A_,ppm*.42,t,ph) if ogon else f),(dx_,dy_)
def krest(c,X,Y,R,rot=0.):                                            # трупик: крестики вместо глаз и язык
    c.save();c.translate(X,Y-R);c.rotate(rot);c.scale(R,R)
    for sg in(-1,1):
        c.new_path();c.arc(sg*.36,-.14,.27,0,7);fs(c,'#fffdf6',.045);c.set_line_cap(1)
        for w,cl in((.17,'#1a0a12'),(.085,'#e8202e')): c.move_to(sg*.36-.14,-.28);c.line_to(sg*.36+.14,0);c.move_to(sg*.36+.14,-.28);c.line_to(sg*.36-.14,0);c.set_source_rgb(*hx(cl));c.set_line_width(w);c.stroke()
    c.move_to(-.22,.34);c.curve_to(-.1,.26,.14,.26,.26,.36);c.set_source_rgb(*hx('#1a0a12'));c.set_line_width(.075);c.stroke();c.move_to(.02,.32);c.curve_to(.0,.62,.26,.64,.24,.35);c.close_path();fs(c,'#ff6a86',.04);c.restore()
DED=dict(CALM,lid=1.,U=.03,D=.03,mw=.10,mc=0,by=-.62)
def trup(f,n,t,x,y,r,rot=0.,sq=0.,h=0.,post=None,**k):
    def po(c,X,Y,R): post and post(c,X,Y,R);krest(c,X,Y,R*(1-sq*.5),rot)
    return B(f,n,DED,t,x,y,r,rot=rot,sq=sq,h=h,S=ST(t,.6),post=po,**(k or RIC))
_b=np.random.default_rng(9);BR_=_b.uniform(-1,1,(40,4))
def bryzgi(f,x,y,t,t0,k=1.,n=22):                                     # мультяшные брызги
    d=t-t0
    if not 0<=d<.7: return f
    def fn(c):
        for i in range(n):
            q=BR_[i];X=x+q[0]*620*k*d;Y=y+q[1]*420*k*d-240*k*d+1300*k*d*d;r=(9+13*abs(q[2]))*k*(1-d/.7)
            for e,cl in((3.5,'#4a0510'),(0,'#ff2338')): c.new_path();c.arc(X,Y,r+e,0,7);c.set_source_rgb(*hx(cl));c.fill()
    return ov(f,fn)
def zvezdy(f,x,y,r,t):                                                # звёздочки над головой
    return ov(f,lambda c:[(zvezda(c,x+math.cos(t*5+i*2.094)*r,y+math.sin(t*5+i*2.094)*r*.32,r*.24,t*3+i),fs(c,'#ffd23a',4)) for i in range(3)])
def gari(c,X,Y,R,k=.8):                                               # копоть на лице
    c.new_path();c.arc(X,Y-R,R*.98,0,7);c.clip()
    for a,b,q in((-.5,-1.35,.42),(.45,-1.5,.36),(.1,-.55,.40),(-.62,-.7,.28),(.62,-.85,.30),(0,-1.75,.4)): g=cairo.RadialGradient(X+a*R,Y+b*R,0,X+a*R,Y+b*R,q*R);g.add_color_stop_rgba(0,.05,.03,.05,.85*k);g.add_color_stop_rgba(.6,.05,.03,.05,.55*k);g.add_color_stop_rgba(1,.05,.03,.05,0);c.new_path();c.arc(X+a*R,Y+b*R,q*R,0,7);c.set_source(g);c.fill()
class policaj:                                                      # на время даёт шару фуражку
    def __init__(s,*n): s.n=n
    def __enter__(s): s.o={n:(CAPS.get(n),HAT.get(n)) for n in s.n};[CAPS.__setitem__(n,furazhka) or HAT.__setitem__(n,('pusto',320,340,.93,-.56)) for n in s.n]
    def __exit__(s,*a):
        for n,(c_,h_) in s.o.items():
            CAPS.pop(n) if c_ is None else CAPS.__setitem__(n,c_);HAT.pop(n,None) if h_ is None else HAT.__setitem__(n,h_)
