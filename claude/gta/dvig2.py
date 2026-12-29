# dvig2.py — рисовка для сцен движка: from dvig2 import *; S=scena('X'); frame=risuj(до=…,после=…); main(frame)
from dv2 import *
import dv2 as DV
GA_=dict(mx=SHRAM if 'SHRAM' in globals() else None,pl=tsep,tr=tsep,za=tsep)
KTO_={l['n']:l['who'].lower() for l in json.load(open(GD+'v/lines.json',encoding='utf8'))['lines']}
STIL={l['n']:l['style'] for l in json.load(open(GD+'v/lines.json',encoding='utf8'))['lines']}
BLZ=[('fr','it'),('jp','gb'),('it','fr'),('gb','jp')]
class nichego:
    def __enter__(s): pass
    def __exit__(s,*a): pass
class bezsh:                                                          # шар без своей шляпы
    def __init__(s,n): s.n=n
    def __enter__(s): s.o=(CAPS.pop(s.n,None),HAT.get(s.n));HAT[s.n]=('pusto',320,340,.93,-.56);s.p=OD['probka'].copy();OD['probka'][...]=0
    def __exit__(s,*a):
        OD['probka'][...]=s.p
        if s.o[0] is not None: CAPS[s.n]=s.o[0]
        if s.o[1] is None: HAT.pop(s.n,None)
        else: HAT[s.n]=s.o[1]
def shl3(k,f,P,r=.42,an=0.):                                          # шляпа Австралии в мире
    from gl4 import shlyapa
    x,y,z,p=k.P(P);return k.za(f,lambda w:shlyapa(w,x,y,p*r/280,an),z-.4) if z>.6 else f
T=None
def scena(q):
    global T
    T=init(q);AT.update(T.RC);return T
def dlina(n): return len(V[n])/30.
def govorit(n,t):                                                     # какая реплика идёт у n
    for l,a in T.RC.items():
        if KTO_[l]==n and a-.05<=t<a+dlina(l)+.12: return l
    return None
def kto(t):
    for l,a in T.RC.items():
        if a-.1<=t<a+dlina(l)+.1: return KTO_[l]
    return None
def bazis(l):
    s=STIL[l].lower()
    if any(q in s for q in('scream','terrif','panic','horrif','desper','begging','aaaah')): return A(WOW),.46
    if any(q in s for q in('shout','fast','urgent','order','furious')): return A(HA,U=.25,D=.23,by=-.40) if 'happ' in s or 'cheer' in s or 'heroic' in s or 'excit' in s else A(WOW,U=.26,D=.24),.42
    if any(q in s for q in('smug','cheer','happy','proud','relax','casual','delight','excited','warm','laugh','sweet','friendly','confident')): return A(HA),.36
    if any(q in s for q in('sad','quiet','sorry','tear','hurt','guilty','broken','sob','embarr','ashamed','worried')): return A(WORRY),.28
    if any(q in s for q in('suspic','accus','cold','annoy','angry','serious')): return A(SUS,U=.17,D=.17),.32
    return A(CALM,U=.22,D=.21),.30
def strah(k,sd=0): return max([math.exp(-(k.t-b)*3.2) for b,_ in T.BV if k.t>=b]+[math.exp(-(k.t-a)*3.) for a,_,_ in T.VZ if k.t>=a]+[0])
HAR=dict(us=lambda t:A(HA,yaw=.15*s_(t*.9),px=.3*s_(t*.9)),au=lambda t:A(GRIN,yaw=.2*s_(t*1.1+1),px=.35*s_(t*1.1+1),mw=.32),br=lambda t:A(WOW,cl=.12+.10*abs(s_(t*7)),yaw=.25*s_(t*2.3),px=.4*s_(t*2.3)),
    de=lambda t:A(CALM,U=.20,D=.19,yaw=.05*s_(t)),ca=lambda t:A(SMI,yaw=.1*s_(t*1.3)),gb=lambda t:A(CALM,U=.16,D=.17,lid=.2),mx=lambda t:dict(SUS,U=.17,D=.17,bt=.18,mw=.2),tr=lambda t:dict(SUS,U=.17,D=.17,bt=.18,mw=.2),pl=lambda t:dict(SUS,U=.17,D=.17,bt=.18,mw=.2),za=lambda t:dict(SUS,U=.19,D=.19,bt=.1,mw=.2),**{'in':lambda t:A(SCARE,cl=.05+.05*abs(s_(t*5)),mw=.18,yaw=-.1+.15*s_(t*1.7),px=.3*s_(t*1.7))})
def lico(k,n,x=0.,tuda=None):                                         # лицо n: говорит, слушает, боится, переопределено
    t=k.t;l=govorit(n,t);sp=strah(k)
    for a,b,m,g in getattr(T,'MI',()):
        if m==n and a<=t<b:
            g=g(t) if callable(g) else A(g)
            return tk(g,l,t,.03,.36) if l else blink(g,t,ord(n[0])*.1)
    if l: g,am=bazis(l);g=dict(g,yaw=g.get('yaw',0)+.10*s_(t*3.1),px=.2*s_(t*1.9));return tk(g,l,t,.04,am)
    g=HAR[n](t);w=kto(t)
    if w and w!=n and tuda is not None and w in tuda: s=1 if tuda[w]>x else -1;g=dict(g,yaw=.30*s,px=.6*s,cl=min(.05,g.get('cl',0)))
    if sp>.25 and n!='au': g=A(WOW,cl=.10+.25*sp,yaw=.1*s_(t*9))
    d=T.duck(n,t) if hasattr(T,'duck') else 0
    if d>.3 and n!='au': g=zhmur(g,.7*d)
    return blink(g,t,ord(n[0])*.13)
def cel_(k):                                                          # ближайший живой враг
    L=[(abs(q['g']),i) for i,q in enumerate(T.VR) if q['a']+1.<k.t<q['b'] and q['sm']!='uhod']
    return min(L)[1] if L else None
def shar_gang(k,f,n,P,r,**kw):
    g=kw.pop('g',None) or lico(k,n);return sh2(k,f,n,g,P,r,.12,rot=.05*s_(k.t*4+ord(n[0])),S=ST(k.t,1.2),post=(lambda c,X,Y,R:tsep(c,X,Y,R)),**RIC)
GN=('mx','pl','tr','za')
def ekip_vraga(k,f,i,P,zhiv=True):                                    # кто сидит во вражеской машине
    q=T.VR[i];t=k.t;v=q['v'];h=T.hero(t);og=T.ogn(t) and q['a']+1.<t<q['b'] and q.get('og',1);L=[]
    cl=lambda j:(h[0]+(.8 if j%2 else -.8),h[1]+getattr(T,'CELY',-4),1.3+T.VYS_(t))
    if v=='police':
        who=q.get('who')
        for sg in(-1,1):
            C=lok_((sg*1.0,-.30,1.24+.08*s_(t*4+i+sg)),P);n=(who if who and sg==q.get('whos',-1) else BLZ[i%4][sg>0])
            if n=='de': 
                with policaj('de'): f=sh2(k,f,'de',lico(k,'de'),C,.29,rot=.04*s_(t*5),S=ST(t,.8),**RIC)
                continue
            with policaj(n): f=sh2(k,f,n,ZLO,C,.26,rot=.06*s_(t*7+i),S=ST(t,1.),**RIC)
            if og and stre(t,i*2+sg,8): f=pal(k,f,lok_((sg*1.12,-1.2,1.15),P),cl(i),.36,i*5+sg)
        A_=lok_((1.1,-1.4,1.15),P);w=1
    elif v=='jeepb':
        n1,n2=GN[i%4],GN[(i+1)%4];n1=q.get('who') or n1;f=shar_gang(k,f,n2,lok_((-.02,1.45,2.62),P),.40);dr=.06*s_(t*63)*og;C=lok_((-.02+dr,.80,2.62),P);x,y,z,p=k.P(C);X=k.P(cl(i))
        if z>.9: sg=1 if X[0]>x else -1;f=k.za(f,lambda w_:stvol(w_,'minigan',x,y,p*.62,-.15,sg,og and int(t*30)%2==0,t,i,ruka=.0016*p)[0],z-.2)
        f=shar_gang(k,f,n1,lok_((.40,-.24,1.62),P),.39);A_=lok_((.2,.2,2.6),P);w=2
    elif v=='katerp':
        for sg in(-1,1):
            n=(q.get('who') if q.get('who') and sg<0 else BLZ[i%4][sg>0]);C=lok_((sg*.42,-.05,1.36+.05*s_(t*6+sg)),P)
            with policaj(n): f=sh2(k,f,n,lico(k,'de') if n=='de' else ZLO,C,.34,rot=.05*s_(t*5+i),S=ST(t,1.),**RIC)
        A_=lok_((0,-2.2,1.2),P);w=2
        if og and int(t*24)%2: f=pal(k,f,A_,cl(i),.45,i)
    elif v=='katbandy':
        n=q.get('who') or GN[i%4];f=shar_gang(k,f,n,lok_((0,-.35,1.32+.04*abs(s_(t*9))),P),.44);A_=lok_((0,-1.9,1.35),P);w=2
        if og and int(t*24)%2: f=pal(k,f,A_,cl(i),.45,i)
    elif v=='heli':
        A_=tm(P,(1.22,-1.9,.62));w=2
        if q.get('who')=='de':
            with policaj('de'): f=sh2(k,f,'de',lico(k,'de'),tm(P,(0,-1.95,1.62)),.56,1.5,rot=.03*s_(t*3),S=ST(t,.5),**RIC)
        if og and int(t*24)%2: f=pal(k,f,A_,cl(i),.6,i)
    elif v=='tank':
        n=q.get('who') or GN[i%4];C_=lok_((.55,.30,2.62),P);f=shar_gang(k,f,n,C_,.44) if n in GN else sh2(k,f,n,lico(k,'de') if n=='de' else ZLO,C_,.44,.4,rot=.05*s_(t*4),S=ST(t,1.),**RIC);A_=lok_((0,-4.5,1.76),P);w=1
    else: return f
    if og:
        for j in range(w): f=puli_m(k,f,ocher(t,A_,cl(i+j),i*.13+j*.31,4.,1 if w==1 else 2,1.4))
    return f
def vragi(k,f,blizhe=None):
    t=k.t;zh=k.P(T.hero(t)[:3])[2]
    L=[]
    for i,q in enumerate(T.VR):
        P=T.vr(i,t)
        if P is None: continue
        C=P2M(P)[:3,3];L.append((k.P(C)[2],i,P))
    for z,i,P in sorted(L,key=lambda q:-q[0]):
        if blizhe is not None and (z<zh)!=blizhe: continue
        q=T.VR[i];b=q['b']
        if t<b or q['sm']=='uhod': f=ekip_vraga(k,f,i,P);continue
        d=t-b;Q0=T.vr(i,b-.001);nn=BLZ[i%4] if q['v'] in('police','katerp') else (GN[i%4],GN[(i+1)%4]);nn=(q['who'],nn[1]) if q.get('who') else nn
        for sg in(-1,1):
            C=tm(Q0,(sg*1.,-.3,1.26));X=(C[0]+sg*3.*d,C[1]-9*d,C[2]+(7+sg)*d-6*d*d)
            if X[2]>0 and q['v']!='heli':
                n=nn[sg>0]
                if q['v'] in('police','katerp'):
                    with policaj(n): f=sh2(k,f,n,A(WOW,cl=.35),X,.28,rot=d*9*sg,S=ST(t,2.),**RIC)
                else: f=sh2(k,f,n,A(WOW,cl=.35),X,.38,rot=d*9*sg,S=ST(t,2.),post=(lambda c,X_,Y_,R:tsep(c,X_,Y_,R)),**RIC)
        C0=P2M(Q0)[:3,3];f=babah(k,f,(C0[0],C0[1]-1.,C0[2]+1.3),b,2.7,i)
        if d<2.2: f=kopot(k,f,lambda u:(lambda w:tuple(P2M(w)[:3,3]+np.array([0,0,1.])))(T.vr(i,min(u,b+2.39))),b,b+1.6,1.1,.09,(.18,.15,.2))
        if q['v'] in('katerp','kater'): f=vspl3(k,f,(C0[0],C0[1]-3,0),b+.75,1.6)
    return f
def vspl3(k,f,P,t0,q=1.):                                             # столб воды в мире
    if not 0<=k.t-t0<1.15: return f
    x,y,z,p=k.P(P);return k.za(f,lambda w:vsplesk(w,x,y,k.t,t0,q*p/170),z-1.,2.) if z>1 else f
def oruzhie(k,f,G,h,kto_=None):                                                 # у кого что в руках: OR=[(t0,t1,кто,вид)]
    t=k.t;og=T.ogn(t);i=cel_(k)
    for a,b,n,v in getattr(T,'OR',()):
        if not a<=t<b or kto_ is not None and n!=kto_: continue
        e=ss(t,a,a+.25)*(1-ss(t,b-.25,b))
        P,r=T.mesto(n,t);Q=T.vr(i,t) if i is not None else None;ce=tuple(P2M(Q)[:3,3]+np.array([0,0,1.1])) if Q is not None else (P[0]+2*s_(t),P[1]+20,1.4)
        fire=og and Q is not None and stre(t,ord(n[0])*.7,9) if v!='minigan' else og and Q is not None and int(t*30)%2==0
        C=(P[0],P[1]-r*.9+.0,P[2]-r*.12-(1-e)*.5);x,y,z,p=k.P(C);X=k.P(ce)
        if z<.7: continue
        zad=X[2]>z+3;sg=1 if (X[0]>x if X[2]>.6 else True) else -1;an=.22 if zad else max(-.4,min(.5,math.atan2(-(X[1]-y),abs(X[0]-x)))) if X[2]>.6 else .1
        f=k.za(f,lambda w:stvol(w,v,x+sg*.34*p,y,p*(.62 if v in('minigan','bazuka') else .95),an,sg,fire,t,ord(n[0]),ruka=.0016*p)[0],z-.45)
        if og and Q is not None and v!='bazuka': f=puli_m(k,f,ocher(t,(C[0]+sg*.6,C[1]+(.5 if zad else -.3),C[2]+.1),ce,ord(n[0])*.1,5.,4 if v=='minigan' else 2,.8),.03)
        if v=='minigan' and og: f=glow(f,x+sg*p*.7,y-.2*p,p*.8,(255,170,60),.3*(int(t*30)%2))
    return f
def rakety(k,f):
    t=k.t
    for t0,n,j in getattr(T,'RK',()):                                 # ракета из базуки во врага j
        b=T.VR[j]['b'];A_=T.mesto(n,t0)[0];ce=P2M(T.vr(j,b-.001))[:3,3]
        if t0<=t<b:
            u=(t-t0)/(b-t0);P=[mx(m,q_,u) for m,q_ in zip((A_[0],A_[1]+1.,A_[2]+.3),(ce[0],ce[1]-1.,ce[2]+1.2))];x,y,z,p=k.P(P)
            if z>.8: X=k.P(tuple(ce));f=dym(f,x,y,t,t0,6,.5*p/120+.2);f=k.za(f,lambda w:spr(vspyh(w,x,y,0,.5*p,t),'raketa',x,y,p*.9,270 if X[0]<x else 90),z)
        f=dymm(k,f,(A_[0],A_[1]-.6,A_[2]+.3),t0,8,.9,(.9,.88,.92),.8)
    return f
def pushka(k,f):                                                       # выстрелы нашего танка: VY=[(миг, точка цели в мире)]
    t=k.t;h=T.hero(t)
    for i,(a,C) in enumerate(getattr(T,'VY',())):
        d=t-a
        if not 0<=d<1.4: continue
        an=T.BASH(a) if hasattr(T,'BASH') else 0.;m=lambda L:(L*math.sin(an),.2-L*math.cos(an),1.76);D=lok_(m(4.9),T.hero(a));C=C() if callable(C) else C
        if d<.14: f=k.za(f,lambda w:glow(w,*k.P(D)[:2],k.P(D)[3]*2.4,(255,190,90),.9),k.P(D)[2]+9) if k.P(D)[2]>.7 else f;f=pal(k,f,D,C,2.6,i)
        f=dymm(k,f,D,a,14,2.2,(.88,.85,.88),1.3)
        if d<.26:
            u=d/.26;P=[mx(p,q,u) for p,q in zip(D,C)];x,y,z,p=k.P(P)
            if z>.8: f=glow(f,x,y,p*.8,(255,200,110),.8);f=puli_m(k,f,[(D,C,u)],.10)
    return f
def ekipazh(k,f,skip=()):
    t=k.t;h=T.hero(t);L={n:T.mesto(n,t) for n in T.EKIP if n not in skip and not(n in getattr(T,'NET',{}) and T.NET[n](t))};sx={n:k.P(P)[0] for n,(P,r) in L.items()};G={n:lico(k,n,sx[n],sx) for n in L}
    for n in sorted(L,key=lambda n:-k.P(L[n][0])[2]):
        P,r=L[n];d=T.duck(n,t);po=getattr(T,'POST',{}).get(n);bs=bezsh(n) if getattr(T,'BEZSH',{}).get(n,lambda t:False)(t) else nichego();bs.__enter__();f=sh2(k,f,n,G[n],P,r,rot=h[5]+.05*s_(k.t*4+len(n)*2+ord(n[0])),S=ST(k.t,1.5),capj=.08*strah(k),post=po,z=dict(jip=.15,avto=.15,skor=.25,kater=.3).get(T.geroj,1.),**(RIC if n in('au','in') else RIM));bs.__exit__()
        f=oruzhie(k,f,None,h,n)
        if d>.5 and n!='us': f=ruk(k,f,[((P[0]+sg*r*.6,P[1]-.1,P[2]+r*.8),sg*.5,-sg,.0013) for sg in(-1,1)],.45)
    return f
RUL_=dict(jip=(.40,-.72,1.40),avto=(.40,-.62,1.06),skor=(.52,-1.75,1.42),limo=(.50,-1.72,1.12),kater=(.45,-.82,1.18),tank=None,kat=None,plane=(0,-.95,1.40))
def dopshary(k,f,blizhe=None):                                        # остальные шары: врач, Германия, прохожие
    zh=k.P(T.hero(k.t)[:3])[2]
    for j,e in enumerate(getattr(T,'EX',())):
        P=e['P'](k.t)
        if P is None: continue
        z=k.P(P)[2]
        if blizhe is not None and (z<zh)!=blizhe: continue
        n=e['n'];g=e['g'](k.t) if 'g' in e else lico(k,n);l=govorit(n,k.t);g=tk(g,l,k.t,.03,.36) if l and 'g' in e else g;ro=e['ro'](k.t) if 'ro' in e else .04*s_(k.t*3+j)
        kw=dict(rot=ro,S=ST(k.t,1.),post=e.get('post'));kw.update(RIC)
        if e.get('kop'):
            with policaj(n): f=sh2(k,f,n,g,P,e.get('r',.42),e.get('z',.5),**kw)
        elif e.get('bezsh') and e['bezsh'](k.t):
            with bezsh(n): f=sh2(k,f,n,g,P,e.get('r',.42),e.get('z',.5),**kw)
        else: f=sh2(k,f,n,g,P,e.get('r',.42),e.get('z',.5),**kw)
    return f
def rul2(k,f,h):
    c=RUL_.get(T.geroj)
    if c is None or ('us' not in T.EKIP and T.geroj!='plane') or T.duck('us',k.t)>.6 or T.geroj!='plane' and ('us' in getattr(T,'NET',{}) and T.NET['us'](k.t) or getattr(T,'BEZRUL',lambda t:False)(k.t)): return f
    return ruk(k,f,[(lok_((c[0]+sg*.18,c[1],c[2]),h),sg*.4,-sg,.0012) for sg in(-1,1)],.35)
def iskry_geroya(k,f):                                                # пули бьют по машине
    if not T.ogn(k.t) or cel_(k) is None: return f
    q=int(k.t*7);r=np.random.default_rng(q+5).uniform(-1,1,3);t0=q/7.;h=T.hero(t0);return isk(k,f,lok_((r[0]*.9,r[1]*2.,.5+.4*abs(r[2])),h),t0,8,.7)
def stoyat(k,f):                                                      # искры и дым от сбитого на дороге
    for i,q in enumerate(T.ST):
        if q['sm']=='net' or not 0<=k.t-q['t']<1.2: continue
        P=T.st(i,q['t']-.001);C=(P[0],P[1],.8);f=isk(k,f,C,q['t'],40,1.1);f=dymm(k,f,C,q['t'],8,1.2,(.8,.76,.8),.9)
        if q.get('vzr'): f=babah(k,f,(P[0],P[1],1.3),q['t'],2.6,i)
    return f
def risuj(do=None,posle=None,vverh=None):
    def frame(n):
        k=Kadr(n);t=k.t;f=k.img;h=T.hero(t)
        if do: f=do(k,f)
        f=vragi(k,f,False);f=stoyat(k,f)
        for i,(a,P,R) in enumerate(T.VZ): f=babah(k,f,P,a,R,i)
        zad=k.K[0][1]>h[1]+1.5                                        # камера сзади
        f=dopshary(k,f,False);f=ekipazh(k,f);f=rul2(k,f,h) if not zad else f;f=oruzhie(k,f,None,h,'-');f=rakety(k,f);f=pushka(k,f);f=iskry_geroya(k,f)
        f=vragi(k,f,True);f=dopshary(k,f,True)
        if posle: f=posle(k,f)
        d0,d1=T.DEN;l0,l1=T.LIV;u=t/T.KON;z=[q for q in T.ZV if q[0]<=t][-1]
        f=fin(f,k.f,z[1],(T.DENF(t) if hasattr(T,'DENF') else d0+(d1-d0)*u+int(t*30)%7),l0+(l1-l0)*u,new=z[0] if z[0]>0 else -9)
        return vverh(k,f) if vverh else f
    return frame
