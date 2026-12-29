# pog2.py — ПОГОНЯ: рисованные герои, взрывы и пули поверх настоящего 3D. pog2.py папка3d лист файл шир кадр… | папка3d r от до папка
import sys;ARP=sys.argv[:];sys.argv=['x']
from obsh import *
import pog_t as T
D3=ARP[1]
RC={}
AT.clear();RC.update({127:2.55,26:4.35,7:6.75,129:9.95,212:11.98,213:14.27,205:20.0,206:21.75});AT.update(RC)
SVET=dict(rim=(255,130,170),tn=(1.02,.97,1.02))
class Kadr:
    def __init__(s,n):
        s.n=n;s.f=n/30;s.t=T.mir(s.f);s.K=T.kam(s.f);s.i=T.shot(s.f);p='%s/%05d'%(D3,n);im=cv2.imread(p+'.jpg')[...,::-1];s.img=(cv2.resize(im,(W,H),interpolation=cv2.INTER_LANCZOS4) if im.shape[1]!=W else im).astype(np.float32);z=np.load(p+'.npz')['z'].astype(np.float32)/50
        s.z=cv2.resize(z,(W,H),interpolation=cv2.INTER_NEAREST) if z.shape[1]!=W else z
    def P(s,p): return T.proj(p,s.K)
    def za(s,f,fn,d,bl=1.2):                                          # рисуем fn на глубине d: ближнее железо остаётся поверх
        g=fn(f.copy());m=np.abs(g-f).max(2)>.5;ys=np.where(m.any(1))[0]
        if not len(ys): return f
        xs=np.where(m.any(0))[0];y0,y1,x0,x1=max(0,ys[0]-4),min(H,ys[-1]+5),max(0,xs[0]-4),min(W,xs[-1]+5);a=(s.z[y0:y1,x0:x1]<d).astype(np.float32);a=np.clip(cv2.GaussianBlur(a,(0,0),bl)*1.35-.17,0,1)[...,None]
        g[y0:y1,x0:x1]=g[y0:y1,x0:x1]*(1-a)+f[y0:y1,x0:x1]*a;return g
def fly(k,f,n,g,P,r,rot=0.,**kw):                                     # шар в точке мира
    x,y,z,p=k.P(P)
    if z<.6 or x<-500 or x>W+500: return f
    return k.za(f,lambda q:B(q,n,g,k.f,x,y+r*p,r*p,rot=rot,**{**SVET,**kw}),z-r*.15)
BLI=[3.45,3.7,3.98,4.3,4.9,5.35,5.8,6.2,7.3,7.75,8.25,8.7,10.5,10.9]       # пуля рядом
def ispug(t,sd=0): return max([math.exp(-(t-b)*7) for b in BLI if t>=b] or [0])
def zhmur(g,k): return dict(g,U=g['U']*(1-.8*k),D=g['D']*(1-.7*k),lid=min(1,g.get('lid',0)+.8*k),by=g.get('by',-.4)+.10*k)
def lica(k):
    t=k.t;f=k.f;i=k.i;sp=ispug(t);side=i==1;nz2=.5*s_(t*9)
    dk={n:T.duck(t,n) for n in T.MEST}
    # США: храбрится, но жмурится
    us=blink(A(HA,yaw=.15*s_(f*.9),px=.3*s_(f*.9)),f,.4)
    if i==0: us=A(HA,yaw=.1,px=.1) if t<3.4 else A(SCARE,cl=.12,mw=.16) if 5.3<t<6.1 else tk(us,26,f,.03,.38)
    if side: us=A(WOW if 9<t<9.7 else CALM,yaw=.30,px=.6) if t<9.8 else tk(A(HA,yaw=-.3,px=-.7),129,f,.03,.36)
    if i==3: us=A(SCARE,cl=.02,lid=.4,mw=.14,by=-.25)
    if i==4: us=A(WOW,yaw=.1,px=.1,py=-.3,cl=.10) if t<17.4 else tk(blink(A(HA,yaw=.1,px=.1),f),206,f,.03,.38) if f>21.6 else blink(A(CALM,U=.27,D=.25,yaw=-.3 if t>18.4 else 0,px=-.7 if t>18.4 else 0,cl=.02),f)
    br=A(WOW,cl=.20+.18*abs(s_(f*9)),yaw=.25*s_(f*3),px=.4*s_(f*3))
    if i==0 and t<3.0: br=tk(A(WOW,yaw=.35 if t<2.5 else -.1,px=.7 if t<2.5 else 0),127,f,.05,.42)
    if side: br=A(WOW,cl=.25+.12*abs(s_(f*8)),yaw=-.3,px=-.7)
    if i==3: br=A(WOW,cl=.05,lid=1.,U=.05,D=.05,mw=.2)
    if i==4: br=A(WOW,U=.29,D=.27,cl=.03,mw=.13) if t>16.6 else A(WOW,cl=.3)
    inn=blink(A(CALM,yaw=-.15,px=-.3),f,.7) if t<3.4 else A(SCARE,cl=.10+.08*abs(s_(f*8)),mw=.2)
    if side: inn=A(SCARE,cl=.12,yaw=-.2,px=-.6)
    if i==4: inn=tk(A(CALM,U=.25,D=.23,yaw=.2*s_(f),px=.2) if f<19.8 else A(SUS,yaw=.15,px=.2) if f<21.7 else A(WOW,yaw=.4,px=.7,cl=.04),205,f,.02,.36)
    au=A(GRIN if t<5 else SMI,yaw=.2*s_(f*1.3),px=.4*s_(f*1.3),mw=.3)
    if side: au=tk(A(HA if t<8.3 else SMI,yaw=-.35,px=-.6),7,f,.02,.36);au=dict(au,U=.05,lid=1.) if 8.5<t<8.95 else au;au=A(GRIN,mw=.36,yaw=.25,px=.4) if t>9.3 else au
    if i==3: au=A(CALM,cl=.02,yaw=0,mw=.16)
    if i==4: au=A(GRIN,mw=.36,yaw=.1*s_(f*2))
    G=dict(us=us,br=br,au=au);G['in']=inn
    for n in G:
        if n!='au' and i<2: G[n]=zhmur(G[n],max(sp*.9,.75*dk[n]*(1 if n!='us' else .6)))
    return G,dk,sp
def bagazh(k,f,P,X,Y,p,duck):                                          # шляпа Австралии, сбитая пулей
    return f
def policy(k,f):
    t=k.t
    for j,c in enumerate((T.cop1,T.cop2,T.cop3)):
        P=c(t)
        if P is None or(j==1 and t>T.UD2) or (j==2 and t>T.UD3): continue
        for sg in(-1,1):
            po=.10*s_(t*4+j*2+sg);C=T.lok((sg*1.0,-.30,1.24+po),P);x,y,z,p=k.P(C)
            if z<1 or z>60 or not -200<x<W+200: continue
            n=('fr','it','jp','gb')[(j*2+(sg>0))%4]
            with policaj(n): f=fly(k,f,n,ZLO,C,.26,rot=.06*s_(t*7+j),S=ST(t,1.))
            if stre(t,j*2+sg,9) and 2.6<t<14.4 and p>9: x,y,z,p=k.P(T.lok((sg*1.12,-1.15,1.12+po),P));f=k.za(f,lambda q:vspyh(q,x,y,1.45 if k.i!=1 else 0.,p*.42,t,j*9+sg),z-.1)
    return f
def trass(k,f):                                                       # очереди летят в мире: от копов к машине героев и мимо
    t=k.t;L=[]
    if not 2.7<t<14.4: return f
    for j,c in enumerate((T.cop1,T.cop2)):
        P=c(t)
        if P is None: continue
        for i in range(3):
            u=t*4.+j*.37+i/3;q=int(u);u-=q;r=np.random.default_rng(q*7+i*3+j*31).uniform(-1,1,4);a=T.lok(((-1)**q*1.1,-1.3,1.12),P);h=T.hero(t);b=(h[0]+r[0]*2.2,h[1]-7,.55+1.1*abs(r[1]))
            pt=lambda v:tuple(mx(m,n_,v) for m,n_ in zip(a,b));A0,A1=k.P(pt(max(0,u-.10))),k.P(pt(u))
            if min(A0[2],A1[2])>.7 and max(A0[2],A1[2])<60: L.append((A0,A1))
    for A0,A1 in L:
        w=max(2.,min(9,A1[3]*.03))
        def fn(c): c.move_to(A0[0],A0[1]);c.line_to(A1[0],A1[1]);c.set_line_cap(1);c.set_source_rgba(1,.80,.30,.6);c.set_line_width(w*2.2);c.stroke_preserve();c.set_source_rgba(1,1,.88,1);c.set_line_width(w*.8);c.stroke()
        f=k.za(f,lambda q:gl(ov(q,fn),fn,12,.8),min(A0[2],A1[2]))
    return f
import json
HL=json.load(open(GD+'pog_dyr.json')) if os.path.exists(GD+'pog_dyr.json') else []
def popad(k,f):                                                       # искры там, где пуля пробила железо
    for t0,loc in HL:
        if 0<=k.t-t0<.35 and k.i<3: x,y,z,p=k.P(T.lok(loc,T.hero(k.t)));f=iskry(f,x,y,k.t,t0,12,min(.9,p/330)) if z>.5 else f
    return f
def ogon3(k,f,P,t0,R,sd=0,zem=1):                                      # взрыв в точке мира
    if not 0<=k.t-t0<1.9: return f
    x,y,z,p=k.P(P);
    if z<1: return f
    return k.za(f,lambda q:vzryv(q,x,y,k.t,t0,R*p,zem,sd),z-R*.4,2.)
def dymm(k,f,P,t0,n=8,q_=1.,col=(.22,.18,.25),D=1.1):
    if not 0<=k.t-t0<D: return f
    x,y,z,p=k.P(P);return k.za(f,lambda q:dym(q,x,y,k.t,t0,n,q_*p/170,col,D),z-.5,2.) if z>1 else f
def rake(k,f):
    t=k.t;fi,ht=8.72,T.BUM1;h=T.hero(t)
    if k.i==1 and 7.55<t<11.5:                                          # базука на плече Австралии, назад по ходу
        e=ss(t,7.6,8.0)*(1-ss(t,9.9,10.2))
        if e<.25: return f
        C=T.lok((.02,2.05-.20*math.exp(-max(0,t-fi)*7)*(t>fi),1.60-(1-e)*.9),h);x,y,z,p=k.P(C);f=k.za(f,lambda q:stvol(q,'bazuka',x,y,p*.92,-.02,-1,fi<=t<fi+.1,t,ruka=.0018*p)[0],z-.4)
    if fi<=t<ht:
        a=T.lok((0,3.1,1.62),T.hero(fi));u=(t-fi)/(ht-fi);c=T.cop1(ht-.01);P=[mx(m,n,u) for m,n in zip(a,(c[0],c[1]-2.4,.9))];x,y,z,p=k.P(P);f=dym(f,x,y,t,fi,6,.6);f=vspyh(f,x+.4*p,y,0,.6*p,t);f=spr(f,'raketa',x,y,p,270)
    return f
def kopot(k,f,P,t0,t1,q=1.,sh=.09,col=(.16,.13,.18)):                    # шлейф дыма за машиной: клубы остаются в мире
    for i in range(int((min(k.t,t1)-t0)/sh)+1):
        b=t0+i*sh
        if 0<=k.t-b<1.0 and b<=t1: f=dymm(k,f,P(b),b,3,q,col,1.0)
    return f
def hvost(k,f):                                                       # кто держится за что; шины в дрифте
    t=k.t
    for c,ta,sg in((T.cop1,1.95,-1),(T.cop2,2.3,1)):
        if ta-1.<t<ta+1.3: f=kopot(k,f,lambda b:T.lok((sg*-.5,2.2,.25),c(b) or c(8.9)),ta-.85,ta+.25,.8,.07,(.86,.82,.90))
    if t>4.2: f=kopot(k,f,lambda b:T.lok((.45,-1.9,.95),T.hero(b)),4.2,40.,.35 if t<9 else .5,.11,(.30,.27,.33) if t<9 else (.16,.13,.18)) if k.i in(0,2,4) else f
    return f
def geroi(k,f):
    t=k.t;G,dk,sp=lica(k);h=T.hero(t);pos={n:T.mesto(n,t) for n in G};pr={n:k.P(pos[n][0]) for n in G};an=(h[5] if k.i!=1 else -h[4])
    if k.i==2: return f
    for n in sorted(G,key=lambda n:-pr[n][2]):
        P,r=pos[n];d=dk[n];sq=.0 if n!='au' else 0;tr_=.05*s_(t*37+len(n))*(dk[n]>.3)
        if k.i==3: sq=.30*ss(t,14.6,14.75)*(1-ss(t,15.5,15.7))
        kw=RIC if n in('au','in') else RIM
        if n=='br' and k.i<2 and d>.4: P=(P[0]-.12*d,P[1]+.15*d,P[2])       # лезет за спину Индии
        if n=='au' and SHL<t<SHL+.75: bz=bez('au');bz.__enter__()
        else: bz=None
        f=fly(k,f,n,G[n],P,r,rot=an+(.05*s_(f_(k)*4+pr[n][0]*.01))+tr_,sq=sq,S=ST(k.f,1.5),capj=.30*max(0,s_((t-14.95)*9))*math.exp(-(t-14.95)*3) if t>14.95 else .10*sp,**kw)
        if bz: bz.__exit__()
        # руки
        if n=='us' and k.i in(0,4):
            Q=[k.P(T.lok((.40+sg*.18,-.62,1.06),h)) for sg in(-1,1)];z=min(q[2] for q in Q);f=k.za(f,lambda q:ruki(q,[(a[0],a[1],.0012*a[3],sg*.4,-sg) for a,sg in zip(Q,(-1,1))]),z-.35)
        if n=='br' and d>.5 and k.i in(0,1): x,y,z,p=k.P(P);f=k.za(f,lambda q:ruki(q,[(x+sg*r*p*.62,y-r*p*.78,.0013*p,sg*.5,-sg) for sg in(-1,1)]),z-.45)
    return f
f_=lambda k:k.f
SHL=10.55
def shlyapka(k,f):                                                    # пуля снесла шляпу Австралии; через миг на нём новая
    d=k.t-SHL
    if 0<=d<.9 and k.i==1: P,r=T.mesto('au',SHL);h=T.hero(SHL);x,y,z,p=k.P((P[0]+.3*d,P[1]-T.VH(SHL)*d+7.*d*(1+d),P[2]+.42+3.2*d-3.6*d*d));f=k.za(f,lambda q:shlyapa(q,x,y,r*p/290,-d*9),z);f=iskry(f,x,y,k.t,SHL,14,.4)
    return f
def steklo_(k,f):                                                     # пуля сбивает зеркало — искры; осыпается стекло
    t=k.t
    if 5.33<=t<6.3 and k.i==0:
        d=t-5.35;Q=np.random.default_rng(3).uniform(-1,1,(46,5));c=T.lok((0,-.62,1.0),T.hero(5.35));V=T.VH(5.3)
        def fn(cx):
            for q in Q:
                P=(c[0]+q[0]*.7+q[1]*1.2*d,c[1]-V*d-(1.6+1.6*q[2])*d*.6,max(.05,c[2]+q[3]*.16+(1.2+q[4])*d-4.9*d*d));x,y,z,p=k.P(P)
                if z>.4: s=p*.035*(1+abs(q[2]));cx.save();cx.translate(x,y);cx.rotate(d*9*q[4]+q[0]*6);poly(cx,[(-s,-s*.6),(s,-s*.2),(s*.2,s)]);fs(cx,'#dff4ff',2);cx.restore()
        f=ov(f,fn)
    return f
def stoiki(k,f):                                                      # из-за руля: зеркало с лицами
    t=k.t;sp=0;gi=A(SCARE,cl=.10,yaw=-.1) if t<13.9 else A(SCARE,cl=.3);gb=tk(A(WOW,yaw=.15,px=.2+.4*s_(t*5)),212,k.f,.05,.44) if k.f<14.55 else A(WOW,cl=.4)
    f=zerk(f,k.f,gi,gb);h=T.hero(t);st=.25*s_(t*2.1);Q=[k.P(T.lok((.40+.165*math.cos(q+st),-.60,.94+.15*math.sin(q+st)),h)) for q in(2.7,.45)];f=ruki(f,[(a[0],a[1],.0016*a[3],sg*.5,-sg) for a,sg in zip(Q,(-1,1))])
    if t>13.95:                                                       # Австралия свешивается сверху
        q=ss(t,13.95,14.1);g=tk(A(CALM,yaw=0,py=.2),213,k.f,.02,.34);f=B(f,'au',g,k.f,1500,mx(-60,430,q),200,rot=.10*s_(t*4),S=ST(t,1.),**RIC)
    return f
def plamya(c,x,y,h,t,sd=0,n=5):                                        # живое пламя: языки, от красного к белому
    for m,cl in((1.,'#d8300c'),(.80,'#ff6a14'),(.56,'#ffb01e'),(.30,'#fff0a0')):
        for i in range(n):
            u=(i-(n-1)/2)/max(1,(n-1)/2);a=x+u*h*.55*(.75+.25*m);H_=h*(1.25-.6*abs(u))*(.78+.30*math.sin(t*11+i*2.3+sd)+.12*math.sin(t*23+i+sd))*m;w=h*.30*(.55+.45*m);k_=h*.20*math.sin(t*8+i*1.7+sd)*m
            c.move_to(a-w,y);c.curve_to(a-w*1.25,y-H_*.45,a-w*.25+k_*.4,y-H_*.55,a+k_,y-H_);c.curve_to(a+w*.45+k_*.3,y-H_*.6,a+w*1.25,y-H_*.40,a+w,y);c.curve_to(a+w*.7,y+w*.35,a-w*.7,y+w*.35,a-w,y);c.close_path();c.set_source_rgb(*hx(cl));c.fill()
KAMD=[(3.5,8),(9.02,16),(14.98,26),(T.UD2,18),(T.UD3,14)]
def frame(n):
    k=Kadr(n);f=k.img;t=k.t;c1=T.cop1(T.BUM1-.01)
    f=policy(k,f)
    for u,x,sd in((T.UD2,-2.2,1),(T.UD3,2.9,2)): f=ogon3(k,f,(x,-276.4,2.4),u,5.2,sd)
    if t>T.BUM1:                                                      # подбитая полиция горит, пока кувыркается
        f=kopot(k,f,lambda b:(lambda q:(q[0],q[1],q[2]+1.1))(T.kuvyrok(b,c1,T.BUM1,14.,2.,vz=8.5)),T.BUM1,12.,1.1,.08)
        for s_t in(1.55,2.2): f=iskry(f,*k.P((lambda q:(q[0],q[1],.2))(T.kuvyrok(T.BUM1+s_t,c1,T.BUM1,14.,2.,vz=8.5)))[:2],t,T.BUM1+s_t,40,.6) if k.i==1 else f
    f=ogon3(k,f,(c1[0],c1[1]-.8,.9),T.BUM1,2.3,1)
    if k.i==4 and t>T.UD3:                                              # светофор горит
        for X in(5.4,2.0): x,y,z,p=k.P((X,-289.9,5.0));f=k.za(f,lambda w:ov(glow(w,x,y-p*.8,p*1.3,(255,110,30),.35),lambda c:plamya(c,x,y,p*1.15,t,X)),z,1.5)
    f=hvost(k,f);f=geroi(k,f);f=rake(k,f);f=trass(k,f);f=popad(k,f);f=steklo_(k,f);f=shlyapka(k,f)
    if k.i==3 and t>=T.UDAR: x,y,z,p=k.P((0,-281.3,1.3));f=iskry(f,x,y,t,T.UDAR,70,1.1) if z>1 else f;f=dymm(k,f,(-.8,-281.6,1.),T.UDAR,12,1.6,(.9,.75,.45),.7);f=dymm(k,f,(1.2,-281.6,1.2),T.UDAR+.05,12,1.6,(.9,.75,.45),.7)
    if k.i==2: f=stoiki(k,f)
    f=bloom(np.clip(f,0,400),.30,195);a=[(0,2),(2.9,3),(9.1,4)];q=[z for z in a if z[0]<=t][-1];f=tablo(f,k.f,q[1],q[0] if q[0] else -9,int(500000+k.f*3100),121000+k.f*21000,0,1.)
    return np.clip(f,0,255).astype(np.uint8)
if ARP[2]=='list':
    w=int(ARP[4]);I=[]
    for q in ARP[5:]: im=cv2.resize(frame(int(q)),(w,w*9//16),interpolation=cv2.INTER_AREA);cv2.putText(im,q,(8,w*9//16-10),0,.7,(255,255,0),2);I.append(im)
    nc=3 if w>500 else 4;I+=[I[0]*0]*(-len(I)%nc);Image.fromarray(np.vstack([np.hstack(I[i:i+nc]) for i in range(0,len(I),nc)])).save(ARP[3],quality=88)
elif ARP[2]=='r':
    cv2.setNumThreads(2);os.makedirs(ARP[5],exist_ok=True)
    for n in range(int(ARP[3]),int(ARP[4])):
            if os.path.exists('%s/%05d.npz'%(D3,n)) and not os.path.exists('%s/%05d.jpg'%(ARP[5],n)): cv2.imwrite('%s/%05d.jpg'%(ARP[5],n),frame(n)[...,::-1],[1,95])
elif ARP[2]=='spisok': cv2.setNumThreads(1);[cv2.imwrite('%s/%s.jpg'%(ARP[4],q.strip()),frame(int(q))[...,::-1],[1,95]) for q in open(ARP[3])]
