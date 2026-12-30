# v_t.py — шортс «Пять звёзд розыска»: движение всех сцен (без Блендера). Время f — секунды внутри сцены, 60 к/с, кадр вертикальный
from ct import *
from types import SimpleNamespace as NS
B=.4152
MEST0=dict(us=(.54,-.05,1.47,.53),br=(-.52,-.02,1.45,.51),au=(-.66,1.20,2.02,.50),**{'in':(.62,1.15,1.98,.47)})   # крупнее, задние выше
NAMES=('bank','bra','ind','per','kro','kra','zel','mos1','mos2','fin')
def base(**k):
    q=NS(mir=lambda f:f,VSP=[],svet=None,rul=lambda t:0.,shary=lambda t:{},akt=lambda t:{},hero=lambda t:None,karta=None,SV=(1,0,0),zhiv=lambda n,t:True,vint=0,put_h=None);q.__dict__.update(k);return q
def kach(t,k=1.): return .012*S_(t*31)*k,.012*S_(t*23)*k,.018*S_(t*17)*k
def sidit(MT,hero,sm=None):
    def m(n,t):
        x,y,z,r=MT[n];P=lok((x,y,z+.05*abs(S_(t*9+x*3))),hero(t))
        if sm: P=sm(n,t,P)
        return P,r
    return m
# ---- 1. банк: взрыв с первого кадра, машина вылетает на нас
def _bank():
    KON=7*B;BO=0.
    P=[(-.4,0,17.),(0.,0,13.6),(.35,0,8.2),(.8,.2,2.2),(1.3,.55,-2.0),(1.9,-.25,-5.6),(2.5,-.2,-8.2),(3.2,-.1,-10.6)];p_=put(P)
    def hero(t):
        x,y,a=p_(t);u=min(1,(t+.05)/.85);z=.86*(1-u)+1.35*math.sin(math.pi*u) if u<1 else .16*math.exp(-(t-.8)*4)*abs(S_((t-.8)*13));a=.45*math.exp(-((t-1.55)/.42)**2)-.20*math.exp(-((t-2.35)/.3)**2);kz=kach(t)
        return x,y,z+kz[0],a,(-.20+.42*u if u<1 else .07*math.exp(-(t-.8)*4)*S_((t-.8)*16))+kz[1],.10*math.exp(-((t-1.6)/.35)**2)+kz[2]
    M=sidit(MEST0,hero)
    def kam(f):
        t=f;h=hero(t);dx,dy=tr(t,(0,.24),(.80,.14));Y=min(-8.4,h[1]-6.2);q=KEY(t,[(0,.0,1.55,3.2,21),(.8,.0,1.35,2.6,21),(1.6,-.35,1.25,2.0,22),(2.9,.3,1.35,1.9,24)]);return (q[0]+.5*h[0]+dx,Y,q[1]+dy),(h[0]*.8,max(h[1]+4,Y+9),q[2]),q[3]
    return base(KON=KON,BO=BO,hero=hero,mesto=M,shary=lambda t:{n:M(n,t) for n in MEST0},akt=lambda t:dict(b0=None,b1=(0,0,0)),kam=kam,VSP=[(0.,(0,10.5,3.),2.4),(.18,(-3.4,8,2),1.1),(.42,(3.8,8.5,2.),.9)],svet=lambda t:(hero(t)[0],hero(t)[1],0),rul=lambda t:.4*S_(t*4))
# ---- 2. Бразилия: мяч → вертолёт (набережная)
def _bra():
    KON=6*B;V=17.;Y0=40.;KICK=2.5*B;HIT=3.35*B;ZEM=HIT+.80
    Yh=lambda t:Y0-V*t;hx=lambda t:.55*S_(t*2.1)
    def hero(t): k=kach(t);return hx(t),Yh(t),k[0],.10*math.cos(t*2.1),k[1],k[2]-.03*math.cos(t*2.1)
    def heli(t):
        f=lambda t:(1.0+.7*S_(t*2.2),Yh(t)+7.6+.5*S_(t*1.7),mx(8.6,4.55,ss(t,-.3,.75))+.22*S_(t*3.1),.22+.10*S_(t*1.9),.20+.03*S_(t*3),-.06*math.cos(t*2.2))
        if t<HIT: return f(t)
        P=f(HIT);d=min(t,ZEM)-HIT;u=d/(ZEM-HIT);e=max(0,t-ZEM);return P[0]+7.2*u**1.4+.0,P[1]-V*.72*d-1.5*(1-math.exp(-3*e)),(P[2]+1.7*math.sin(math.pi*min(1,u*1.15))*(1-u))*(1-u*u*u)+.15,P[3]+8.5*d+.4*(1-math.exp(-2*e)),.2+.5*u,.7*S_(d*7)*(1-.5*u)+.5*u
    def kd(i,t): k=kach(t+i*3);return ((-3.5,3.4)[i]+.3*S_(t*1.7+i*2),Yh(t)+(7.4,10.5)[i]+.5*S_(t*1.3+i),k[0],.05*S_(t*1.7+i),k[1],k[2])
    def br(t):                                                        # прыжок к мячу и назад в кресло
        b=t/B;P=lok(MEST0['br'][:3],hero(t));
        if not 1.55<b<4.3: return P,MEST0['br'][3]
        v=(b-1.55)/2.75;w=ss(v,0,.35)*(1-ss(v,.42,1));T_=(hx(t)-.05,Yh(t)-2.05,1.55);z=.85*math.sin(math.pi*min(1,v));return (mx(P[0],T_[0],w),mx(P[1],T_[1],w),mx(P[2],T_[2],w)+z*.75),.40
    def M(n,t): return br(t) if n=='br' else (lok((MEST0[n][0],MEST0[n][1],MEST0[n][2]+.05*abs(S_(t*9+len(n)))),hero(t)),MEST0[n][3])
    def myach(t):                                                     # мяч: скачет навстречу → летит в вертолёт → отскок
        b=t/B;h=hero(t)
        if t<KICK: u=t/KICK;return (mx(-1.25,.05,u)+h[0],Yh(t)-mx(4.0,2.35,u),.2+abs(S_(u*math.pi*2.5))*mx(1.05,1.75,u) if u<1 else 1.9),.21
        Q=heli(HIT);K_=(hx(KICK)+.05,Yh(KICK)-2.35,1.95)
        if t<HIT: u=(t-KICK)/(HIT-KICK);return tuple(mx(a,c,u) for a,c in zip(K_,(Q[0]-.1,Q[1]-1.9,Q[2]+1.2))),.21
        d=t-HIT;return (Q[0]-.1-3.2*d,Q[1]-1.9-V*d*1.02,Q[2]+1.2+1.8*d-6.5*d*d),.21
    def kam(f):
        t=f;Y=Yh(t);X=hx(t);dx,dy=tr(t,(KICK,.03),(HIT,.10),(ZEM,.13));return (.5*X+.2+dx,Y-5.3,1.9+dy),(.6*X+.1,Y+4,3.35),20.5
    return base(KON=KON,hero=hero,mesto=M,shary=lambda t:{n:M(n,t) for n in MEST0},akt=lambda t:dict(h=heli(t),k0=kd(0,t),k1=kd(1,t)),kam=kam,heli=heli,kd=kd,myach=myach,KICK=KICK,HIT=HIT,ZEM=ZEM,Yh=Yh,VSP=[(HIT,tuple(np.array(heli(HIT)[:3])+(0,-1,1.)),.35),(ZEM,tuple(np.array(heli(ZEM)[:3])+(0,0,1.5)),1.1)],karta=('nab',-1,2),svet=lambda t:(hx(t),Yh(t),0),vint=1)
# ---- 3. Индия крупно
def _ind():
    KON=2.4*B;V=17.;Yh=lambda t:-8-V*t;MT=dict(MEST0);MT['in']=(-.50,.02,1.34,.42);MT['br']=(.02,.80,1.30,.36)
    hero=lambda t:(.3*S_(t*2),Yh(t),kach(t)[0],0,kach(t)[1],kach(t)[2]);M=sidit(MT,hero);kd=lambda i,t:((-3.4,3.5)[i],Yh(t)+(9,12)[i],kach(t+i)[0],0,0,kach(t+i)[2])
    def kam(f): h=hero(f);u=ss(f,0,KON);return (h[0]-1.0+.10*u,h[1]-2.5+.25*u,1.60),(h[0]-.30,h[1]+1.2,1.42),27+2*u
    return base(KON=KON,hero=hero,mesto=M,shary=lambda t:{n:M(n,t) for n in MT},akt=lambda t:dict(k0=kd(0,t),k1=kd(1,t)),kd=kd,kam=kam,karta=('centr',-1,2),svet=lambda t:(-.5,Yh(t),0))
# ---- 3б. перекрёсток: всем зелёный, куча-мала
def _per():
    KON=3.6*B;H_=.60;Cy=-70.
    Yh=lambda t:-49-34*t;hero=lambda t:(.7+2.0*ss(t,.35,.85),Yh(t),kach(t)[0],.05*S_(t*5),kach(t)[1],kach(t)[2]);M=sidit(MEST0,hero)
    # k0,k1 сзади; k2 слева, k3 справа; k4,k5 падают сверху
    K=[dict(a=(-.6,-48.,0.),v=(0,-36.),f=(-.2,-70.2,1.30,.35,.10,.22),h=2.2),dict(a=(1.2,-41.,0.),v=(0,-36.),f=(.5,-69.4,2.75,-.5,.12,math.pi-.18),h=4.2),
       dict(a=(-24.,-70.6,math.pi/2),v=(37.,0),f=(-1.9,-70.9,.0,1.25,0,-.10),h=.9),dict(a=(24.,-69.2,-math.pi/2),v=(-37.,0),f=(1.95,-70.6,.0,-1.15,0,.12),h=.9),
       dict(a=(-.5,-24.,0.),v=(0,-36.),f=(-.5,-71.2,3.95,.9,-.25,.12),h=4.6,s=.30),dict(a=(1.,-60.,0),v=(0,0),f=(1.0,-68.0,.0,2.5,0,0),h=.5,s=.0)]
    def k(i,t):
        q=K[i];s=H_+q.get('s',0.);x,y,a=q['a'];
        if i==5: return None
        if t<s: d=s-t;return x+q['v'][0]*(s-d)*1.,y+q['v'][1]*(s-d),kach(t+i)[0],a,0,0
        P=(x+q['v'][0]*s,y+q['v'][1]*s,0,a,0,0);D=.42+.10*(i>1)*0+.12*(i in(1,4));u=min(1,(t-s)/D);e=t-s-D;F=q['f'];w=1-(1-u)**1.6;o=[mx(P[j],F[j],w) for j in range(6)];o[2]+=q['h']*4*u*(1-u)*.5;o[5]+=(1-w)*0
        if e>0: b=math.exp(-e*6);o[5]+=.10*b*S_(e*26);o[4]+=.05*b*S_(e*21)
        return tuple(o)
    def kam(f):
        t=f;dx,dy=tr(t,(H_,.20),(H_+.42,.10),(H_+.75,.12));u=ss(t,H_,KON);return (-.75+.5*u+.15*S_(t*1.2)+dx,-81.2+.8*u,2.0+dy),(.1,-66,mx(2.9,2.7,u)),mx(21,23,u)
    return base(KON=KON,H=H_,hero=lambda t:hero(t) if t<1.2 else None,mesto=M,shary=lambda t:{n:M(n,t) for n in MEST0} if t<1.15 else {},akt=lambda t:{'k%d'%i:k(i,t) for i in range(5)},k=k,kam=kam,karta=('centr',-1,3),SV=(0,0,1),VSP=[(H_,(0,-70,1.6),1.5),(H_+.45,(1.,-69.5,2.6),.7),(H_+.75,(-.5,-70,3.6),.7)],svet=lambda t:(0,Yh(min(t,.9)),0))
# ---- 4. Австралия и Кевин
def _kro():
    KON=6*B;V=16.;Yh=lambda t:-72-V*t;BR=1.9*B;PO=3.05*B
    hero=lambda t:(.25*S_(t*2.1)-.95,Yh(t),kach(t)[0],.04*math.cos(t*2),kach(t)[1],kach(t)[2])
    def au(n,t,P):
        if n!='au': return P
        e=ss(t/B,0,.7)*(1-ss(t/B,2.6,3.4));return P[0]+.05*e,P[1]+.10*e,P[2]+.22*e
    M=sidit(MEST0,hero,au);UX=lambda t:2.35+(1.0*S_((t-PO)*7.5)*math.exp(-(t-PO)*1.9) if t>PO else 0)
    k0=lambda t:(UX(t),Yh(t)+5.6+.2*S_(t*2),kach(t)[0],(.38*math.cos((t-PO)*7.5)*math.exp(-(t-PO)*1.9) if t>PO else .03*S_(t*3)),kach(t)[1],kach(t)[2]+(.10*S_((t-PO)*9)*math.exp(-(t-PO)*2) if t>PO else 0))
    ks=lambda i,t:((-3.9,2.6)[i],Yh(t)+(12,17)[i],kach(t+i)[0],0,0,0)
    def krok(t):                                                      # центр крокодила в мире, размах в метрах, поворот
        P,r=M('au',t);h=(P[0]+.75,P[1]-.05,P[2]+1.0+.05*S_(t*13));w=(UX(PO)+.0,Yh(PO)+5.6-.75,1.45)
        if t<BR: e=ss(t/B,.1,.8);z=ss(t/B,1.45,1.9);return (h[0],h[1],h[2]-(1-e)*1.2+.30*z),3.6*max(.02,e),.06*S_(t*17)
        u=min(1,(t-BR)/(PO-BR));P0,_=M('au',BR);a=(P0[0]+.75,P0[1]-.05,P0[2]+1.30);return (mx(a[0],w[0],u),mx(a[1],w[1],u),mx(a[2],w[2],u)+2.2*u*(1-u)*2),3.6,2*math.pi*u
    def kam(f): t=f;dx,dy=tr(t,(PO,.09));X=hero(t)[0];return (.3*X+.28+dx,Yh(t)-4.75,3.75+dy),(.3*X+.56,Yh(t)+4.5,2.5),21.
    return base(KON=KON,BR=BR,PO=PO,hero=hero,mesto=M,shary=lambda t:{n:M(n,t) for n in MEST0},akt=lambda t:dict(k0=k0(t),k1=ks(0,t),k2=ks(1,t)),k0=k0,ks=ks,krok=krok,kam=kam,karta=('centr',0,4),VSP=[],svet=lambda t:(hero(t)[0],Yh(t),0),Yh=Yh)
# ---- 5. красный свет. Три плана: 0 — тормозит, 1 — банда смотрит назад, 2 — жёлтый
def _kra():
    KON=6*B;SL=-59.1;C1,C2=2.45*B,4.55*B;ZH=5.0*B
    def de(t): u=min(1,t/.42);y=SL+2.95+9*(1-u)**2;return (-1.75,y,.0,0,.07*u*(1-u)*4*1.0+.05*math.exp(-(t-.42)*6)*S_((t-.42)*20)*(t>.42),0)
    R=[(1.9,3.1,.05),(-1.75,9.0,.10),(1.9,9.4,.16),(-1.75,15,.12),(1.9,15.6,.2),(-4.9,6.5,.14)]
    def ks(i,t): x,d,z=R[i];u=min(1,max(0,t-z)/.42);return (x,SL+d+3+8*(1-u)**2,0,0,.05*math.exp(-max(0,t-z-.42)*6)*S_((t-z-.42)*20)*(t>z+.42),0)
    hero=lambda t:(.6,-73.8,0,.0,0,0);M=sidit(MEST0,lambda t:hero(t))
    def kam(f):
        t=f
        if t<C1: u=ss(t,0,C1);return (-1.15+.12*u,SL-5.6+.5*u,1.35),(-1.75,SL+2,3.0),21.5+2*u
        if t<C2: u=ss(t,C1,C2);return (.35,-78.7+.3*u,3.0),(.15,-66,2.3),22+1.0*u
        u=ss(t,C2,KON);return (-1.9+.1*u,SL-4.7+.7*u,1.55),(-1.85,SL+2,3.25),21.5+1.5*u
    return base(KON=KON,C1=C1,C2=C2,ZH=ZH,hero=hero,mesto=M,shary=lambda t:{n:M(n,t) for n in MEST0},akt=lambda t:dict([('k0',de(t))]+[('k%d'%(i+1),ks(i,t)) for i in range(6)]),de=de,ks=ks,kam=kam,karta=('centr',-1,2),SV=lambda t:(1,0,0) if t<ZH else (0,1,0),svet=lambda t:(-1.75,SL+3,0) if not C1<=t<C2 else (.6,-73.8,0),put_h=lambda t:0.)
# ---- 6. зелёный: все сразу
def _zel():
    KON=4.5*B;V=18.;Yh=lambda t:-74.5-V*t;hero=lambda t:(.7*S_(t*4.2),Yh(t),kach(t)[0],.14*math.cos(t*4.2),kach(t)[1]-.03,kach(t)[2]-.05*math.cos(t*4.2));M=sidit(MEST0,hero)
    L=[('k0',-3.2,5.6,8.5),('k1',3.3,6.6,10),('t0',-4.5,12.,14),('t1',4.4,13.,15),('k2',.0,15.0,17),('k3',-2.6,20.,22),('k4',2.7,20.5,24),('k5',0,25.,30),('t2',.4,31.,40)]
    def vr(i,t): n,x,g,d=L[i];u=ss(t,0,.9);return (x+.35*S_(t*2.3+i*1.7),Yh(t)+mx(d+7,g-1.6*ss(t,.6,KON),u),kach(t+i)[0]*(n[0]=='k'),.05*math.cos(t*2.3+i*1.7),(-.05 if t<.4 else 0)+kach(t+i)[1],kach(t+i)[2])
    he=lambda i,t:((-3.6,3.9,.3)[i]+.6*S_(t*2+i*2),Yh(t)+(13,16,22)[i],(6.6,7.6,9.8)[i]+.3*S_(t*3+i),.1*S_(t*2+i),.22,.07*S_(t*2.4+i))
    def kam(f): t=f;dx,dy=tr(t,(.30,.05),(.75,.06),(1.2,.07));X=hero(t)[0];return (.45*X+dx,Yh(t)-4.9,3.7+dy),(.5*X,Yh(t)+7,3.2),20.5
    VZ=[(.30,(-5.6,Yh(.30)+1.5,.6),2.4),(.75,(5.4,Yh(.75)+1.,.6),2.6),(1.2,(-5.2,Yh(1.2)+1.,.6),2.7),(1.55,(5.3,Yh(1.55)+1.2,.6),2.6)]
    A=lambda t:dict([(L[i][0],vr(i,t)) for i in range(len(L))]+[('h%d'%i,he(i,t)) for i in range(3)]);return base(KON=KON,hero=hero,mesto=M,shary=lambda t:{n:M(n,t) for n in MEST0},akt=A,L=L,vr=vr,he=he,kam=kam,VZ=VZ,VSP=[(a,P,.5) for a,P,_ in VZ],karta=('centr',-1,5),SV=(0,0,1),svet=lambda t:(hero(t)[0],Yh(t),0),vint=1)
# ---- 7. мост
A_=math.radians(24);LP=22.;YG=LP*math.cos(A_)*2+15.;VK=LP*math.cos(A_);HK=LP*math.sin(A_)
def Zdor(y): return 0. if y>0 else -y*math.tan(A_) if y>-VK else HK
def _most(kto):
    V=21.;TK=3.45;Y0=-VK+V*TK;Yh=lambda t:Y0-V*t
    def hero(t):
        y=Yh(t)
        if t<TK: z=Zdor(y);k=kach(t);return .5*S_(t*1.2)*(1-ss(t,1.8,2.6)),y,z+k[0],0,-A_*ss(-y,-1.6,1.6)+k[1],k[2]
        d=t-TK;return 0.,y,HK+7.6*d-4.9*d*d,.10*S_(d*2),-A_+.62*ss(d,.1,1.2)+.05*S_(d*5),.12*S_(d*3.1)
    MT=dict(MEST0)
    if kto==1: MT['in']=(-.50,.02,1.34,.42);MT['br']=(.02,.80,1.30,.36)
    if kto==2: MT['us']=(-.54,-.05,1.47,.53);MT['br']=(.52,.10,1.50,.51);MT['au']=(.66,1.25,2.02,.50);MT['in']=(-.62,1.15,1.95,.47)
    def par(n,t,P): d=t-TK;w=ss(d,.1,.5);i=dict(us=0,br=1,au=2).get(n,3);return P[0],P[1],P[2]+w*(.10+.07*(i%3))
    M=sidit(MT,hero,par)
    def kp(i,t):
        dt=(.60,1.0)[i];x=(-2.2,2.0)[i];tk=TK+dt;v=9.;y0=-VK;d=tk-t
        if d>0: return x,y0+v*d+6*d*d+(4 if i else 0),Zdor(y0+v*d+6*d*d+(4 if i else 0)),0,-A_*ss(-(y0+v*d+6*d*d+(4 if i else 0)),-1.6,1.6),0
        return x,y0+.9+(4 if i else 0),Zdor(y0+.9+(4 if i else 0)),0,-A_,0
    if kto==1:
        KON=2.4*B;mir=lambda f:.35+f
        def kam(f): h=hero(mir(f));u=ss(f,0,KON);return (h[0]-1.02,h[1]-2.55+.25*u,1.62),(h[0]-.28,h[1]+1.2,1.46),27+2*u
    else:
        FR=1.70;KON=3.0;mir=lambda f:TK-1.05+(f if f<FR else FR+(f-FR)*.07)
        def kam(f):
            t=mir(f);h=hero(t);u=ss(f,.42,1.15);w=ss(f,FR,KON);a=((-24.,-VK-5.,HK+6.5),(0,-VK+.6,HK+.6),21.);b=((-7.9+.8*w,h[1]-3.2+.5*w,h[2]+.15),(0,h[1]-.1,h[2]+1.0),24.+1.5*w);return tuple(tuple(mx(p,q,u) for p,q in zip(a[j],b[j])) for j in(0,1))+(mx(a[2],b[2],u),)
    return base(KON=KON,mir=mir,hero=hero,mesto=M,shary=lambda t:{n:M(n,t) for n in MT},akt=lambda t:{'k%d'%i:kp(i,t) for i in range(2)},kd=kp,kam=kam,TK=TK,FR=1.70,svet=lambda t:(hero(t)[0],hero(t)[1],hero(t)[2]),put_h=lambda t:-Yh(t),SVZ=1,most=1)
# ---- 8. падают на крышу того же банка: камера та же, что в первом кадре
def _fin():
    KON=7*B+0;F=48*B-(37.9*B+3.0);KON=F;UD=F-.035
    def hero(t):
        u=max(0,t)/UD;z=mx(16.5,9.4,u**2.0);return .25*S_(t*5)*(1-u),mx(-1.5,9.4,u),z,.30*(1-u)*S_(t*4)+.12,1.22*(1-.55*u*u)+.05*S_(t*17),.10*S_(t*13)
    _m=sidit(MEST0,lambda t:hero(t))
    def M(n,t): h=hero(t);P,r=_m(n,t);return tuple(h[j]+1.6*(P[j]-h[j]) for j in range(3)),r*1.6
    def kam(f): u=ss(f,.35,F);h=hero(f);w=ss(f,.55,F);return (0,-8.4,1.55),(h[0]*.7*(1-w),mx(h[1]+1,12,w),mx(h[2]+.8,2.8+.4,w)),mx(25,21,w)
    return base(KON=KON,UD=UD,hero=hero,mesto=M,shary=lambda t:{n:M(n,t) for n in MEST0},akt=lambda t:dict(b0=(0,0,0),b1=None),kam=kam,svet=lambda t:(0,6,8),put_h=lambda t:0.,SVZ=1)
S=dict(bank=_bank(),bra=_bra(),ind=_ind(),per=_per(),kro=_kro(),kra=_kra(),zel=_zel(),mos1=_most(1),mos2=_most(2),fin=_fin())
def P2S(P,K,W=1080,H=1920):                                           # мир → вертикальный кадр
    x,y,z,k=proj(P,K,1920,1080);return x-960+W/2,y-540+H/2,z,k
if __name__=='__main__':
    for n in NAMES: s=S[n];print(n,round(s.KON,3),round(s.KON*60,1))
