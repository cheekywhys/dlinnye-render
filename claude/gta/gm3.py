# gm3.py — миссия 3: тупик, двор банды, перестрелка по кругу, бочки, угнанный джип
from obsh import *
C=[0,6.9,24.9,46.4,61.0]
AT.clear();AT.update({14:1.35,15:4.15,214:9.7,215:12.2,216:14.0,217:16.5,218:18.15,219:20.7,220:22.7,221:25.3,222:28.0,223:33.4,224:41.6,225:47.6,226:57.2})
TUP=[np.array(cv2.resize(cv2.imread(GD+'bg/%s/000.jpg'%n),(W,H))[...,::-1]).astype(np.float32) for n in('tupik','tupik2')]
def dyrka(f,x,y,r,n=9,sd=1):                                             # дыра в стене по форме Австралии в шляпе
    rn=np.random.default_rng(sd);J_=rn.uniform(-.05,.05,60)
    def fn(c):
        for e,cl in((1.10,'#5a2a30'),(1.,'#2a1040')):
            c.new_path()
            for i in range(60): a=i*6.2832/60;q=r*e*(1+J_[i]);c.line_to(x+q*math.cos(a),y+q*math.sin(a))
            c.close_path();c.set_source_rgb(*hx(cl));c.fill();c.new_path();q=r*e;poly(c,[(x-1.42*q,y-.62*q),(x-.6*q,y-.92*q),(x-.62*q,y-1.5*q),(x-.2*q,y-1.66*q),(x+.1*q,y-1.58*q),(x+.5*q,y-1.62*q),(x+.62*q,y-.92*q),(x+1.42*q,y-.60*q),(x+.9*q,y-.45*q),(x-.9*q,y-.45*q)]);c.set_source_rgb(*hx(cl));c.fill()
        for i in range(14):
            a=i*.449;c.move_to(x+r*1.08*math.cos(a),y+r*1.08*math.sin(a));X,Y=x+r*1.08*math.cos(a),y+r*1.08*math.sin(a)
            for k in range(3): X+=math.cos(a+J_[i*3+k]*14)*r*.22;Y+=math.sin(a+J_[i*3+k]*14)*r*.22;c.line_to(X,Y)
            c.set_source_rgb(*hx('#1a0810'));c.set_line_width(5);c.stroke()
    return ov(f,fn)
def tel_(c,t):                                                        # телефон: звонит мама
    telefon(c);rr(c,-132,-262,264,524,26);c.set_source(lin(0,-262,0,262,[(0,'#3affb0'),(1,'#0a9a6a')]));c.fill();c.arc(0,-90,82,0,7);fs(c,'#fff2e0',8);c.move_to(0,-60);c.curve_to(-70,-130,-40,-160,0,-126);c.curve_to(40,-160,70,-130,0,-60);c.set_source_rgb(*hx('#ff3a5a'));c.fill();nadpis(c,'MOM',0,96,104,(1,1,1),(.02,.25,.16),.12);c.arc(0,186,40,0,7);fs(c,'#ffffff',6)
def s1(t):                                                           # тупик
    bo=3.55;b2=6.35;mg=s_(t*21);tx,ty=tryas(t,(.9,20),(bo,50),(b2,60));f=TUP[1]*1.02;f=f+(np.array([58,8,14],np.float32) if mg>0 else np.array([8,18,66],np.float32))*.6*abs(mg);f=zf(f,1.12,960-tx,500-ty)
    if t>=bo: f=dyrka(f,1290,590,118)
    q=ss(t,0,.9);p=mx(560,335,q);y=mx(1400,1005,q);x=mx(700,520,q);back=ss(t,5.55,b2)
    if back: p=mx(335,120,back);y=mx(1005,748,back);x=mx(520,1290,back**1.4)
    if bo<t: g=tk(A(HA,yaw=0),15,t,.03,.36);r=108;f=B(f,'au',g,t,1290,590+r*.98+(0 if t<5.4 else 300*(t-5.4)),r,S=ST(t,.6),**RIC) if t<5.7 else f
    au=A(SMI,yaw=.1) if t<2.7 else None
    if 2.7<=t<bo: u=(t-2.7)/(bo-2.7);r=mx(134,108,u);f=B(f,'au',A(HA,yaw=.4*s_(u*9)),t,mx(520,1290,u),mx(560,590+106,u)-190*math.sin(math.pi*u),r,rot=-u*6.28,S=ST(t,2.),**RIC)
    lk=ss(t,1.05,1.3)*(1-ss(t,2.5,2.7));us=tk(A(SUS if t<3.6 else HA,yaw=.5*lk,px=.9*lk,py=-.3*lk,U=.24,D=.22),14,t,.02,.32)
    br=A(WOW,yaw=.4*s_(t*6),px=.8*s_(t*6),cl=.06+.08*abs(s_(t*9))) if t<5.5 else KRI(t);inn=A(CALM,yaw=-.3+.5*(t>3.6),px=-.6+1.2*(t>3.6),U=.25,D=.23)
    f=ekF(f,t,x+(6*s_(t*60) if t>5.5 else 0),y,p,us,br,au,inn,an=.06*s_(t*9)*(1-q),hop=.5*max(0,s_((t-bo)*9))*math.exp(-(t-bo)*4) if t>bo else 0,sp=.3)
    f=kirpichi(f,t,bo,1290,590,46,1.,2);f=dym(f,1290,660,t,bo,16,1.6,(.75,.62,.62));f=dym(f,560,980,t,.55,10,1.3)
    if t>5.5: f=zemlya(f,x,y,t,.2,5)
    f=kirpichi(f,t,b2,1290,600,70,1.3,3);f=dym(f,1290,640,t,b2,22,2.4,(.75,.62,.62))
    if t>b2: f=FL(f,(t-b2)/.55*.9) if t<C[1] else f
    return f
# --------- двор: места бойцов
MES=dict(mx=(270,985,138,1),za=(560,800,84,1),tr=(1330,960,118,-1),pl=(1660,1010,132,-1))
GUN_=dict(mx='avtomat',za='pistol',tr='pistol',pl='avtomat')
BOC=[(1130,775,96,37.05),(1010,735,84,37.45),(700,742,88,37.85),(610,768,94,38.2)]          # бочки: x, y, масштаб, когда рванёт
def dvor(t,b): return FT('dvor2' if b else 'dvor')
def bochki(f,t,front=0):
    for x,y,p,t0 in BOC:
        if t<t0: f=ten(f,x,y,p*.5);f=spr(f,'bochka',x,y,p,20)
    return f
def boec(f,n,g,t,an,ogon=0,dead=None,ph=0,x=None,h=0.):                      # бандит с пушкой: an — угол ствола, dead — когда упал
    X,Y,r,sg=MES[n];X=x if x is not None else X
    if dead is not None and t>=dead:
        u=ss(t,dead,dead+.4);f=luzha(f,X-sg*50,Y+4,r*.9*ss(t,dead+.35,dead+1.6));f=trup(f,n,t,X-sg*90*u,Y,r,rot=-sg*1.35*u,h=110*math.sin(math.pi*u),post=GA[n],**RIC);return bryzgi(f,X,Y-r,t,dead,1.3,30)
    f=ten(f,X,Y,r);f=B(f,n,g,t+ph,X,Y,r,rot=.03*s_(t*5+ph),sq=.05*abs(s_(t*3+ph)),h=h,S=ST(t+ph,.8),post=GA[n],**RIC)
    k=GUN_[n];back=abs(((an if sg>0 else math.pi-an)+math.pi)%(2*math.pi)-math.pi)
    fl=1 if math.cos(an)>=0 else -1;a=an if fl>0 else math.pi-an;a=(a+math.pi)%(2*math.pi)-math.pi
    f,q=stvol(f,k,X+fl*r*.62,Y-r*.62,r*(1.45 if k=='avtomat' else 1.75),a,fl,ogon,t,ph,.0044*r);return (tras(f,[(q[0],q[1],q[0]+1500*math.cos(an),q[1]-1500*math.sin(an),u) for *_,u in och(t,0,0,1,1,ph,3.6,1)],7) if ogon else f)
def cel(n,m):                                                        # угол от бойца n на цель m
    P=dict({k:(v[0],v[1]-v[2]) for k,v in MES.items()},car=(945,700));a,b=P[n],P[m];return math.atan2(-(b[1]-a[1]),b[0]-a[0])
def mashina(f,t,us,br,au,inn,hop=0.,y=905,x=945,p=196,sp=0.,mid=None): return ekF(f,t,x,y,p,us,br,au,inn,sp=sp,hop=hop,mid=mid)
def s2(t):                                                           # «не тот район, амиго»
    bo=7.55;st=8.75;tx,ty=tryas(t,(bo,64),(st,18));f=zf(dvor(t,t>=bo),1.03,960-tx,540-ty)
    f=ten(f,300,772,330,.7);f=spr(f,'jeep',300,772,118,30);f=ten(f,1560,742,280,.7);f=spr(f,'jeep',1560,742,100,330)
    f=bochki(f,t);q=ss(t,bo,st)
    f=vzryv(f,960,640,t,bo,360,0,sd=2)
    lk=lambda a,b:mx(a,b,ss(t,st+.1,st+.35))
    look=dict(us=0.,br=.3*s_(t*4),inn=0.)
    sp214,sp216,sp217,sp218=[AT[k]<=t<AT[k]+DL[k]+.15 for k in(214,216,217,218)]
    d_=-.5 if t<13.8 else .5 if t<17.9 else -.35 if t<20.6 else 0
    cam_=dict(yaw=d_,px=d_*1.7)
    us=tk(A(HA if 12.0<t<13.7 else CALM,U=.26,D=.24,**cam_),215,t,.03,.36);inn=A(CALM,U=.26,D=.24,**cam_)
    if t>20.5: inn=tk(A(SUS,U=.25,D=.22,lid=.0,yaw=.0,px=.6*s_(t*3)),219,t,.02,.20) if t<21.6 else tk(A(CALM,U=.29,D=.27,yaw=0,py=.55 if t<22.6 else 0),220,t,.02,.34)
    br=A(WOW,cl=.03,mw=.14,yaw=.35*s_(t*2.4),px=.8*s_(t*2.4))
    if t>=bo:
        p=mx(70,196,q);y=mx(730,905,q);h=60*math.sin(math.pi*q)*(t<st)
        for n in('za',): f=boec(f,n,tk(blink(A(CALM,lid=.35,yaw=.3,px=.5) if t<17.9 else A(CALM,lid=.3,yaw=.1),t,.3),218,t,0,.3),t,cel('za','car') if t<18 else cel('za','tr'),ph=2)
        def mid(f,P):
            if t>21.45:                                              # телефон звонит
                X,Y=P(1.42,1.62-.5*(1-ss(t,22.2,22.5)));zv=1 if t<22.6 else 0;f=glow(f,X,Y,120,(120,255,190),.35);f=ov(f,on(T(X+zv*7*s_(t*90),Y,.20,.12),tel_,t));f=ruki(f,[(X,Y+36,.24,0,1)])
                if zv: f=ov(f,lambda c:[(c.arc(X,Y,50+((t*2.2+i/2)%1)*120,-2.4,-.7),c.set_source_rgba(.5,1,.75,1-(t*2.2+i/2)%1),c.set_line_width(7),c.stroke()) for i in range(2)])
            return f
        f=mashina(f,t,us,br,A(SMI,**cam_),inn,y=y-h,p=p,sp=1-q,mid=mid,hop=max(0,s_((t-st)*9))*math.exp(-(t-st)*4) if t>st else .3)
        f=kirpichi(f,t,bo,960,640,70,1.2,5);f=dym(f,960,760,t,bo,18,2.,(.78,.62,.66));f=dym(f,945,900,t,st-.1,12,1.2)
    else: f=boec(f,'za',A(CALM,lid=.45),t,-.6,ph=2)
    pan=ss(t,bo+.25,bo+.55)
    tgt=lambda n,L:mx(-.7 if MES[n][3]>0 else math.pi+.7,(lambda v:v if v>-1e9 else v)(cel(n,L)%(2*math.pi) if MES[n][3]<0 else cel(n,L)),pan)
    a_m=tgt('mx','car') if t<15 else mx(cel('mx','car'),cel('mx','pl'),ss(t,15,15.25)) if t<17 else mx(cel('mx','pl'),cel('mx','tr'),ss(t,17.,17.2))
    a_p=tgt('pl','car') if t<14.1 else mx(cel('pl','car')%6.2832,cel('pl','mx')%6.2832,ss(t,14.1,14.35))
    a_t=tgt('tr','car') if t<16.5 else mx(cel('tr','car')%6.2832,-cel('tr','pl')*0+6.2832+cel('tr','pl') if cel('tr','pl')<0 and 0 else math.pi*2-.12+0*1,ss(t,16.5,16.75))
    if t<16.5: a_t=a_t
    gm=tk(A(SMI if t<14.5 else ZLO,yaw=.35,px=.6),214,t,.02,.34);f=boec(f,'mx',blink(gm,t),t,a_m,ph=0)
    f=boec(f,'tr',blink(tk(A(SUS if t<18 else ZLO,yaw=-.35 if t<16.5 else .35,px=-.6 if t<16.5 else .6),217,t,.02,.38),t,.5),t,a_t if t<16.5 else mx(a_t%6.2832,6.2832-.10,1.),ph=1)
    f=boec(f,'pl',blink(tk(A(ZLO,yaw=-.35,px=-.6),216,t,.02,.38),t,.7),t,a_p,ph=3)
    return f
def s3(t):                                                           # все стреляют во всех
    E_=[(q,26) for q in(24.95,29.9,31.6)]+[(b[3],52) for b in BOC]+[(40.75,70)];tx,ty=tryas(t,*E_);f=zf(dvor(t,1),1.03,960-tx,540-ty)
    dz,dt,dp,dm=31.0,26.9,32.2,None
    jx=(38.2,40.75);u=(t-jx[0])/(jx[1]-jx[0])                              # джип взлетает и падает в бассейн
    if t<jx[0]: f=ten(f,300,772,330,.7);f=spr(f,'jeep',300,772,118,30);f=ten(f,1560,742,280,.7);f=spr(f,'jeep',1560,742,100,330)
    if t>=jx[0]: rv=6*s_(t*70)*ss(t,45.7,45.9);f=ten(f,1560,742,280,.7);f=spr(f,'jeep',1560+rv,742,100,330);f=zemlya(f,1500,745,t,.6,6) if t>45.8 else f
    f=bochki(f,t)
    if 0<=u<1: X=mx(300,1640,u);Y=mx(700,770,u)-620*math.sin(math.pi*u)**.85;f=spr(f,'jeep',X,Y,mx(118,135,u),20,int(u*2.6*360/24)%14*24+24);f=vspyh(f,X-60,Y+20,2.5,120,t,2);[f:=dym(f,mx(300,1640,w),mx(700,770,w)-620*math.sin(math.pi*w)**.85,t,mx(*jx,w),6,1.,(.22,.18,.26)) for w in[i/12 for i in range(13)] if w<u]
    elif u>=1: f=spr(f,'jeep',1650,835+40*min(1,t-jx[1])+6*s_(t*2),130,20,24,clip=1-niz(800+4*s_(t*3)));f=vsplesk(f,1640,810,t,jx[1],2.1,1.7,3);f=vsplesk(f,1500,800,t,jx[1]+.1,1.3,1.5,4)
    fire=t<39.6
    f=boec(f,'za',A(ZLO if t<39 else WOW,yaw=.3,px=.6),t,cel('za','tr') if t<27.2 else cel('za','car'),ogon=fire and stre(t,1.1,9) and t<dz,dead=dz,ph=2)
    # герои в машине
    d223=33.3;au=A(HA,yaw=-.35 if t<27 else .4,px=.7*s_(t*2)) if t<33.2 else tk(A(GRIN,mw=.3,yaw=.4 if t>35 else 0,px=.7 if t>35 else 0),223,t,.02,.36)
    if 36.55<t<37.0: au=A(SMI,yaw=.35,px=.6,lid=.6)
    inn=tk(A(SMI if t>27.5 else SCARE,yaw=.35,px=.5,lid=.25 if t>27.5 else 0),222,t,.02,.32);br=tk(KRI(t),221,t,.05,.46);us=A(HA,yaw=.5*s_(t*1.9),px=.9*s_(t*1.9)) if t<37 else A(SCARE)
    if t>41.3: us,br,au=A(HA,yaw=.4,px=.8),A(HA,yaw=.4,px=.8),A(GRIN,mw=.36,yaw=.4)
    if t>41.3: inn=A(SMI,yaw=.35,px=.5,lid=.2,cl=.06*abs(s_(t*7)))
    def mid(f,P):
        X,Y=P(1.42,1.62);f=ov(f,on(T(X,Y,.20,.12),tel_,t));return ruki(f,[(X,Y+36,.24,0,1)])
    if t>44.7: us=br=au=inn=None
    f=mashina(f,t,us,br,au,inn,mid=mid if t<44.7 else None,hop=.12*abs(s_(t*11)) if fire else 0,sp=.2)
    if fire:                                                         # пули чиркают по машине
        for i in range(3): k=math.floor(t*6+i*.33)/6;f=iskry(f,945+260*s_(k*13+i*2),800+70*s_(k*17+i),t,k,12,.5)
    # оружие героев поверх капота
    if t<37.2:
        f,q=stvol(f,'pistol',700,690,150,.12,-1,stre(t,.3,7),t,1,.40);f=tras(f,[(q[0],q[1],-200,620,k) for *_,k in och(t,0,0,1,1,.2,4,1)],6) if stre(t,.3,7) else f
        if t>30: aim=.10*0-.18;on_=t<33.3 and stre(t,1.2,10) or 36.9<t<37.2;f,q=stvol(f,'minigan' if 0 else 'avtomat',1065,462,135,-.35 if t<36.5 else -1.35*0-.62,1,on_,t,2,.40);f=tras(f,[(q[0],q[1],(1900,1130)[t>36.5],(820,740)[t>36.5],k) for *_,k in och(t,0,0,1,1,.6,4,1)],7) if on_ else f
    f=boec(f,'mx',A(ZLO,yaw=.35,px=.6) if t<38.2 else tk(A(WOW,U=.31,D=.28,yaw=.35,px=.8,py=-.2),224,t,.08,.50),t,mx(cel('mx','tr'),cel('mx','pl'),ss(t,27,27.2)) if t<38.2 else -.9,ogon=fire and t<38 and stre(t,0,11),ph=0)
    f=boec(f,'tr',A(ZLO,yaw=.35,px=.6),t,6.2832-.10,ogon=stre(t,2.,8),dead=dt,ph=1)
    f=boec(f,'pl',A(ZLO,yaw=-.35,px=-.6),t,cel('pl','mx')%6.2832,ogon=stre(t,3.,10) and t<dp,dead=dp,ph=3)
    if t>41.0: u2=np.clip((t-41.)/3.4,0,1);f=ov(f,lambda c:(c.new_path(),c.arc(330,985-138*1.2+130*u2,14*(1-.3*u2),0,7),fs(c,'#8fe0ff',5))) if t<44.4 else f
    for i,(x,y,p,t0) in enumerate(BOC): f=vzryv(f,x,y-60,t,t0,330+25*i,sd=i)
    f=kirpichi(f,t,37.45,1010,640,24,1.,8)
    if t>44.7:                                                        # прыгают из машины в джип
        for i,(n,x0,y0,r_,x1,g) in enumerate((('au',941,560,70,1500,A(HA)),('us',837,680,82,1530,A(HA)),('br',1043,680,74,1590,KRI(t)),('in',1137,650,59,1625,A(SMI)))):
            w=np.clip((t-44.7-i*.12)/.75,0,1);f=B(f,n,g,t,mx(x0,x1,w),mx(y0,610,w)+r_*.9*(1-w)+30*w-300*math.sin(math.pi*w),mx(r_,40,w),rot=w*6.28,S=ST(t,1.8),**(RIC if n in('au','in') else RIM))
    return f
def ekJ(f,t,x,y,p,us,br,au,inn,gan,og):                                   # угнанный джип спереди: Бразилия на пулемёте; gan — поворот ствола
    j=lambda s:.012*p*s_(t*23+s);f=ten(f,x,y,p*1.4,.8);q=lambda f,n,g,X,Z,r,k,R:B(f,n,g,t+k,x+X*p,y-Z*p+r*p+j(k*9),r*p,rot=(.10*s_(t*17) if n=='br' else .03*s_(t*5+k)),S=ST(t+k,1.3),capj=.12*abs(s_(t*14)) if n=='br' else 0,**R)
    f=q(f,'br',br,.12,2.78,.42,.2,RIM);f=q(f,'au',au,-1.34,1.72,.37,.4,RIC);f=spr(f,'jeep',x,y,p,0)
    f=q(f,'us',us,-.40,1.66,.37,0.,RIM);f=q(f,'in',inn,.44,1.62,.33,.7,RIC);return spr(f,'jeep',x,y,p,0,clip=niz(y-1.36*p))
def s4(t):                                                           # угнали второй джип, пулемёт не выключается
    dx,dy=sh(t,1.1);K=[48.6,50.0,51.3,52.6,54.0,55.6];tx,ty=tryas(t,*[(k,40) for k in K]);f=zf(UL(t+2),1.07,960+dx*2-tx,520+dy*2-ty,.8*s_(t*1.3));g_=1.1*s_((t-46.4)*2.3);fire=47.0<t<56.4
    L=[]
    for i,k in enumerate(K):                                          # полиция догоняет — и сразу взрывается
        X=(420,1560,300,1660,700,1400)[i];u=(t-k+1.5)/1.5
        if 0<u<1: L.append((X+30*s_(t*2+i),mx(560,690,u),mx(60,130,u),15 if X<960 else 345,i*.17))
    f=kopy(f,t,L,1)
    for i,k in enumerate(K):
        X=(420,1560,300,1660,700,1400)[i];sg=-1 if X<960 else 1
        if t>=k: u=t-k;f=spr(f,'police',X+sg*420*u,560-860*u+720*u*u,130*(1+.7*u),20,int(u*430/24+i)%14*24+24) if u<1.6 else f;f=vzryv(f,X,660,t,k,290,sd=i)
    if 52.8<t<56:                                                    # заодно падает вертолёт
        u=(t-52.8)/2.6;f=spr(f,'heli',mx(1500,900,u),mx(120,330,u**2)+30*s_(t*4),mx(50,85,u),(10+20*(int((t-52.8)*24)%18)),an=.3*s_(t*7)) if u<1 else f;f=vzryv(f,900,400,t,55.4,300,0,sd=1);[f:=dym(f,mx(1500,900,w),mx(120,330,w*w),t,52.8+2.6*w,5,.8,(.22,.18,.26)) for w in[i/10 for i in range(11)] if w<u]
    f=zemlya(f,700,1010,t,.3,3);x=960+34*s_(t*1.3)+dx;y=1020+dy;p=272
    br=tk(KRI(t),225,t,.08,.5) if t<56.5 else A(CALM,U=.27,D=.25,cl=.02,lid=.1)
    inn=tk(A(SMI if t>56.6 else WOW,yaw=-.2 if t>56.6 else .2),226,t,.02,.34)
    f=ekJ(f,t,x,y,p,A(HA,yaw=.2*s_(t*2)) if t<56.6 else A(CALM,yaw=.35,px=.7),br,A(GRIN,mw=.36,cl=.06+.10*abs(s_(t*8)),yaw=.2),inn,g_,fire)
    gx,gy=x+.12*p,y-2.50*p;a=1.571-g_
    f,q=stvol(f,'minigan',gx+math.cos(a)*30,gy-abs(math.sin(a))*0-10,p*.66,(.25+.5*abs(s_(t*2.3))) if g_>0 else (.25+.5*abs(s_(t*2.3))),1 if g_>0 else -1,fire and s_(t*70)>-.6,t,3,.46)
    if fire: sg=1 if g_>0 else -1;f=tras(f,[(q[0],q[1],q[0]+sg*1300,q[1]-500*s_(t*5+i)-200,k) for i,(*_,k) in enumerate(och(t,0,0,1,1,.1,5,3))],8);f=ov(f,lambda c:[(c.save(),c.translate(gx-60*sg-(((t*3+i/7)%1)*260)*sg*(.6+.1*i),gy+40-190*((t*3+i/7)%1)+520*((t*3+i/7)%1)**2),c.rotate(t*20+i),rr(c,-13,-5,26,10,4),fs(c,'#ffcf3a',3),c.restore()) for i in range(7)])
    if t>56.4: f=dym(f,q[0],q[1],t,56.4,14,1.,(.9,.88,.95))
    if t>56.9: X,Y=x+1.02*p,y-1.62*p;f=ov(f,on(T(X,Y,.25,.12),tel_,t));f=ruki(f,[(X,Y+50,.34,0,1)])
    return linii(f,t,960,480,34,.22)
CAM={0:[(0,1.,960,540),(1.0,1.,960,540),(1.3,1.35,720,620),(2.4,1.35,720,620),(2.8,1.0,960,540),(3.8,1.0,960,540),(4.05,1.8,1270,560),(5.3,1.85,1270,560),(5.6,1.,960,540),(6.9,1.,960,540)],
 1:[(6.9,1.,960,540),(9.0,1.,960,540),(9.5,1.75,420,820),(11.9,1.8,420,820),(12.15,1.9,900,680),(13.8,1.9,900,680),(14.0,1.75,1560,860),(16.2,1.75,1560,860),(16.4,1.8,1330,820),(17.8,1.8,1330,820),(17.95,2.2,600,720),(20.3,2.2,600,720),(20.55,1.35,960,660),(20.7,1.9,1060,690),(22.4,2.3,1140,640),(24.3,2.3,1140,640),(24.7,1.,960,540),(24.9,1.,960,540)],
 2:[(24.9,1.,960,540),(25.2,1.0,960,560),(26.6,1.45,1000,740),(27.0,1.3,1300,780),(27.7,1.3,1300,780),(28.0,2.0,1080,660),(30.4,2.0,1080,660),(30.7,1.4,640,740),(31.8,1.4,640,740),(32.0,1.4,1500,820),(33.0,1.4,1500,820),(33.3,1.9,960,600),(36.4,2.0,960,600),(36.7,1.,960,540),(41.1,1.,960,540),(41.4,1.9,330,840),(43.2,2.0,330,840),(43.6,1.5,940,700),(44.3,1.5,940,700),(44.7,1.,960,540),(46.4,1.,960,540)],
 3:[(46.4,1.,960,540),(47.3,1.,960,540),(47.6,1.5,990,380),(49.2,1.5,990,380),(49.6,1.,960,540),(56.5,1.,960,540),(57.0,1.6,1080,560),(58.6,1.6,1080,560),(59.4,1.0,960,540)]}
frame=mission('gm3',[s1,s2,s3,s4],C,CAM,[(0,4)],lambda t:800000+t*900+(180000*ss(t,41,43)),lambda t:1900000+t*24000)
