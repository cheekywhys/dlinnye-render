# gm1.py — миссия 1: ограбление банка. Бразилия вместо троса
from obsh import *
C=[0,5.0,11.0,20.2,27.2,32.6,40.0]
AT.clear();AT.update({201:5.5,202:7.7,10:13.2,11:21.0,12:24.1,203:28.0,204:30.0})
KRI=lambda t:A(WOW,cl=.20+.18*abs(s_(t*9)),yaw=.25*s_(t*3),px=.4*s_(t*3))
def bra(f,t,x,y,r,g,rot=0.,h=0.,post=None):                            # Бразилия волочится, держит трос двумя перчатками
    f=ten(f,x,y,r*.95,.6);f=B(f,'br',g,t,x,y,r,rot=rot,h=h,S=ST(t,1.6),capj=.10+.10*abs(s_(t*8)),post=post,**RIM);return f
def s1(t):                                                           # стена банка → машина на зрителя
    bo=.12;tx,ty=tryas(t,(bo,70),(1.75,34),(2.45,46));f=FT('bank') if t<bo else FT('bank_d');f=zf(f,1.05,960-tx,540-ty) if t>=bo else zf(f,1.05,960,540)
    q=ss(t,.30,1.75);p=mx(70,340,q**1.7);x=mx(960,650,q**1.5)+14*s_(t*1.6)*(t>1.7);yb=mx(800,1012,q**1.4);h=230*math.sin(math.pi*min(1,max(0,(t-.35)/1.38)))*(t<1.75);z0=2.35
    sf=lambda f:f
    f=vzryv(f,960,640,t,bo,560,0,sd=1);f=vzryv(f,700,760,t,bo+.16,260,sd=3);f=vzryv(f,1240,740,t,bo+.24,280,sd=2);f=vzryv(f,1600,800,t,2.42,240,sd=4)
    # сейф вылетает следом и сносит колонну
    if t>1.95:
        u=ss(t,1.95,2.75);sx=mx(960,1650,u);sy=mx(790,930,u)-260*math.sin(math.pi*min(1,(t-1.95)/.8))*(t<2.75);sp_=mx(60,185,u)
        f=ten(f,sx,mx(790,930,u),sp_*.95);f=spr(f,'sejf',sx,sy if t<2.75 else sy+0,sp_,20,P30((t-1.95)*450)) if t<2.75 else spr(f,'sejf',sx+6*s_(t*31),930,sp_,20)
        if t<2.75: pass
    if t>1.5:                                                          # Бразилия на тросе между машиной и сейфом
        u=ss(t,1.5,2.6);bx=mx(960,1300,u);by=mx(760,985,u)-300*math.sin(math.pi*min(1,(t-1.5)/1.0))*(t<2.5);r=mx(30,112,u)
        if t>1.95: f=trub(f,tros(bx,by-r,mx(960,1650,ss(t,1.95,2.75)),mx(720,800,ss(t,1.95,2.75)),20,t),6)
        f=trub(f,tros(x+p*.4,yb-p*.7,bx,by-r,30,t),7);f=bra(f,t,bx,by,r,KRI(t),rot=(t-1.5)*9 if t<2.5 else .12*s_(t*9))
    if t>.3: f=ekF(f,t,x,yb-h,p,A(HA,yaw=.1*s_(t*2)),None,A(GRIN,mw=.36,yaw=-.2),A(HA,yaw=.2) if t<3.6 else A(WOW,yaw=.4,px=.7),an=-.05*math.sin(q*3)+.02*s_(t*1.7),hop=(h/230)+max(0,s_((t-1.75)*8))*math.exp(-(t-1.75)*3)*(t>1.75))
    f=FL(f,max(0,1-(t-bo)/.16)*.8) if t>=bo else f
    f=kupyury(f,t,bo,960,560,30,1.25,900,1.9,2);f=kupyury(f,t,1.75,960,900,12,1.,700,1.9,4);f=iskry(f,x-300,1000,t,1.75,60);f=iskry(f,x+300,1000,t,1.75,60);return iskry(f,1650,920,t,2.75,50)
def poezd(f,t,x,y,p,us,au,inn,br,sw=0.,noz=0,sejf=1,an=0.,bk=1.):          # спереди: машина, за ней Бразилия на тросе, за ним сейф. sw — занос
    sx=1330+430*sw;sy=700+40*abs(sw);sp_=128+16*abs(sw);bx=mx(x+.5*p,sx,.52);by=842+20*s_(t*3);r=88
    if sejf: f=ten(f,sx,sy,sp_*.95);f=spr(f,'sejf',sx,sy+4*s_(t*37),sp_,(20,0,340)[int(1+round(-sw*1.2)) if abs(sw)<1 else 1],an=.05*s_(t*13));f=iskry(f,sx-50,sy,t,math.floor(t*6)/6,16,.5);f=trub(f,tros(bx,by-r*1.1,sx,sy-sp_*.95,10,t),5)
    if br: f=trub(f,tros(x+.35*p,y-.75*p,bx,by-r*1.1,16,t),6);f=bra(f,t,bx,by,r,br,rot=.22*s_(t*8),h=abs(s_(t*7))*26*bk);f=iskry(f,bx,by,t,math.floor(t*5)/5,10,.4);f=ruki(f,[(bx-r*.95,by-r*1.35,.34,-.5,-1),(bx+r*.95,by-r*1.35,.34,.5,1)])
    return ekF(f,t,x,y,p,us,None,au,inn,an=an,noz=noz)
def s2(t):                                                           # «Почему верёвка — это я?»
    h1=10.2;tx,ty=tryas(t,(h1,46));dx,dy=sh(t,.8);sw=.55*s_((t-5)*1.5)-1.5*ss(t,9.7,h1)+1.5*ss(t,h1,10.9);x=640+26*s_(t*1.2)
    f=zf(UL(t+3),1.07,960+dx*2-tx,520+dy*2-ty,.7*s_(t*1.2))
    L=[(420+30*s_(t*1.7),705,120,15,.2),(1700+30*s_(t*1.3),690,112,345,.6)] if t<h1 else [(1700+30*s_(t*1.3),690,112,345,.6)]
    f=kopy(f,t,L,t>8.6)
    if t>=h1: u=t-h1;f=spr(f,'police',420-500*u,600-760*u+620*u*u,130+60*u,20,int(u*430/24)%14*24+24);f=vzryv(f,430,700,t,h1,300,sd=2)
    us=tk(A(HA,yaw=.35 if t>7.4 else .05,px=.7 if t>7.4 else 0),202,t,.02,.36);us=blink(us,t,.3)
    br=tk(KRI(t) if t<5.4 else A(WOW,yaw=-.2,px=-.5),201,t,.05,.44) if t<7.6 else A(WOW,yaw=-.35,px=-.8,cl=.05+.05*s_(t*3),mw=.14) if t<9.6 else KRI(t)
    return linii(poezd(f,t,x+dx,1015+dy+ty,330,us,A(HA,yaw=.5,px=.8),A(HA if t>10.2 else CALM,yaw=.2,px=.5),br,sw,an=.03*s_(t*1.4)),t,960,500,30,.2)
FON=[12.9,15.4,17.9]
def s3(t):                                                           # сбоку: «видишь, никто не знает, что мы здесь»
    tx,ty=tryas(t,*[(q,30) for q in FON]);f=BOK(t);f=np.roll(f,int(ty),0) if abs(ty)>1 else f;x=1420+20*s_(t*1.2)+tx;y=935+ty;p=182;sx=250+50*s_(t*1.7);bx=700+36*s_(t*2.3);r=72
    for i,(k,a0) in enumerate((('fonar',FON[0]),('larek',FON[1]),('fonar',FON[2]))):   # предметы набегают справа и сносятся сейфом
        d=t-a0;pp=150 if k=='fonar' else 178
        if -.5<d<0: X=sx+110-1500*d*1.0;f=ten(f,X,y-50,60) if X<W+200 else f;f=spr(f,k,X,y-50,pp,90) if X<W+300 else f
        elif 0<=d<1.4: f=spr(f,k,sx-120-420*d,y-190-880*d+900*d*d,pp*(1+.25*d),90,(P30(d*330+30)%180 or 30) if k=='fonar' else ((int(d*430/40)%8+1)*40));f=iskry(f,sx+90,y-120,t,a0,50);f=dym(f,sx+60,y-60,t,a0,9,1.)
    f=ten(f,sx,y+4,190);f=spr(f,'sejf',sx,y+4-abs(s_(t*9))*10,172,90,an=.05*s_(t*11));f=iskry(f,sx-130,y,t,math.floor(t*7)/7,18,.6);f=zemlya(f,sx-150,y-6,t,1.)
    f=trub(f,tros(bx-10,y-r*1.5,sx+130,y-150,16,t),7);f=trub(f,tros(x-2.3*p,y-.85*p,bx+10,y-r*1.5,20,t),7)
    ea=t>16.35                                                       # хот-дог влетел в рот
    br=KRI(t) if not ea else A(CALM,yaw=.2,px=.2,U=.26,D=.24,cl=.02,mw=.16,mc=.02)
    def rot_(c,X,Y,R): sosiska(c,X+R*.12,Y-R*.62,R/78,.1) if ea else None
    f=bra(f,t,bx,y,r,br,rot=.25*s_(t*6),h=abs(s_(t*7))*30,post=rot_);f=ruki(f,[(bx-r,y-r*1.5,.27,-.5,-1),(bx+r,y-r*1.5,.27,.5,1)])
    d=t-FON[1]
    if 0<d<.95:
        def hd(c):
            for i in range(6): e=BR_[i];sosiska(c,mx(sx,bx+e[0]*420,d/.95),y-120-900*d*(.8+.3*e[1])+960*d*d,.9,d*9+i)
        f=ov(f,hd)
    us=blink(tk(A(HA,yaw=.1,px=-.2),10,t,.02,.32),t,.3);inn=A(SUS,yaw=-.45,px=-.9) if t>14 else A(CALM,yaw=-.2,px=-.4)
    f=ekB(f,t,x,y,p,us,None,A(GRIN,mw=.34,yaw=-.3,px=-.6),inn,an=.006*s_(t*9));return linii(f,t,2600,500,18,.15)
def s4(t):                                                           # Германия едет рядом и здоровается с Бразилией
    f=BOK(t);y=960;p=205;X=mx(-700,640,ss(t,20.2,21.0))+16*s_(t*1.6);bx=1420+26*s_(t*2.1);r=128
    f=polF(f,t,X,y-60,p,90,.1);say11=say(11,t);g=tk(A(SUS,yaw=.4 if t>20.9 else .1,px=.7),11,t,0,.26);g=blink(g,t,.2)
    f=B(f,'de',g,t,X+24,y-60-p*1.36+82,82,S=ST(t,.4),**RIC);f=spr(f,'police',X,y-60+2.6*s_(t*31+.1),p,90,0,mig(t,.1),clip=niz(y-60-p*1.02)*(np.abs(XX-X-24)<150))
    if t<24.1: u=ss(t,20.7,21.0)*(1-ss(t,23.8,24.05));f=ov(f,on(T(X+150,y-60-p*1.32+(1-u)*260,.62,-.08+.03*s_(t*9)),rupor)) if u>.02 else f
    if say11: f=ov(f,lambda c:[(c.arc(X+250,y-60-p*1.36,60+((t*3+i/3)%1)*230,-.42,.42),c.set_source_rgba(1,1,1,.6*(1-(t*3+i/3)%1)),c.set_line_width(9),c.stroke()) for i in range(3)])
    f=trub(f,tros(W+60,y-230,bx+r,y-r*1.3,14,t),9);f=trub(f,tros(bx-r,y-r*1.3,X+400,y+70,20,t),9) if 0 else f
    br=KRI(t) if t<21.2 else A(SCARE,yaw=-.5,px=-.95,cl=.02,mw=.14) if t<24.0 else tk(A(WOW,yaw=.35 if t>24.6 else -.1,px=.5),12,t,.05,.44)
    if t>25.6: br=KRI(t)
    f=zemlya(f,bx-60,y,t,.9);f=bra(f,t,bx,y,r,br,rot=.14*s_(t*7),h=abs(s_(t*6))*28);f=ruki(f,[(bx+r*.98,y-r*1.45,.5,.6,1),(bx+r*.78,y-r*1.75,.5,.4,1)])
    if t>25.3:                                                        # колонна сносит Германию: билборд пончиков
        d=t-26.0
        if d<0: XX_=X+200-1500*d;f=spr(f,'fonar',XX_,y-60,190,90)
        else: f=vzryv(f,X+260,y-180,t,26.0,300,sd=2)
    return linii(f,t,2600,500,20,.18)
def s5(t):                                                           # трос лопнул: Бразилия в кабину, сейф обгоняет
    tr=27.75;la=28.9 if 0 else 28.55;x=1080+20*s_(t*1.2);y=935;p=190;tx,ty=tryas(t,(tr,14),(la,18),(32.3,20));f=BOK(t);f=np.roll(f,int(ty),0) if abs(ty)>1 else f;y+=ty
    v=ss(t,29.2,32.7);sx=mx(150,2300,v**1.15);ho=abs(s_((t-29.2)*4.1))*(200 if t>29.2 else 0);sy=y-40+90*ss(t,29.0,29.6)
    def sejf_(f): f=ten(f,sx,sy,190*(1-.4*ho/200));return spr(f,'sejf',sx,sy-ho-(180 if t>29.2 else 0),180 if t<29.2 else 180,90,P30(-(t-29.2)*330)) if t>29.2 else spr(f,'sejf',sx,sy,180,90,an=.05*s_(t*11))
    if t<29.6: f=sejf_(f)
    if t<tr: f=trub(f,tros(x-2.3*p,y-.85*p,560,y-120,14,t),7);f=trub(f,tros(560,y-120,sx+130,y-150,14,t),7);f=bra(f,t,560,y,74,KRI(t),rot=.2*s_(t*8),h=20*abs(s_(t*8)))
    elif t<la:                                                      # рогатка
        u=(t-tr)/(la-tr);bx=mx(560,x-.48*p,u);by=y-.93*p*u-520*math.sin(math.pi*u);f=B(f,'br',KRI(t),t,bx,by,72,rot=u*12,S=ST(t,2.),**RIM);f=trub(f,tros(sx+130,y-150,sx+300-60*u,y-60,30,t),7)
    hb=max(0,s_((t-la)*8))*math.exp(-(t-la)*4) if t>la else 0
    br=None if t<la else A(HA,yaw=.1) if t<29.6 else A(WOW,yaw=mx(-.4,.45,ss(t,30.4,31.6)),px=mx(-.9,.9,ss(t,30.4,31.6)),py=-.3,cl=.12)
    lk=mx(-.45,.4,ss(t,30.4,31.6));inn=tk(A(WOW,yaw=lk,px=lk*2,py=-.2,cl=.1),203,t,.04,.40);au=tk(A(SMI if t>29.8 else HA,yaw=lk,px=lk*2,py=-.2),204,t,.02,.34)
    f=ekB(f,t,x,y,p,A(HA if t<29.6 else SCARE,yaw=lk,px=lk*2),br,au,inn,an=.006*s_(t*9),hop=hb)
    if t>=29.6: f=sejf_(f);f=dym(f,sx,sy,t,math.floor((t-29.2)*1.305*1.)/1.305+29.2,8,.9)
    if tr<=t: f=iskry(f,560,y-120,t,tr,40)
    return linii(f,t,2600,500,18,.15)
def s6(t):                                                           # сейф впереди сносит заслон полиции, деньги дождём
    hit=36.0;tx,ty=tryas(t,(hit,60),(36.35,50),(37.3,30),(38.2,26));f=zf(UL(50-t*1.25),1.10,960-tx-30*s_(t*1.7),540-ty,1.*s_(t*1.7))
    d=max(.02,hit-t);k=1/(d*1.5+1);zy=470+330*k
    if t<hit:                                                        # три машины поперёк, менты палят
        for sg,a in((0,270),(-1,90),(1,270)): X=960+sg*560*k;f=ten(f,X,zy,330*k,.7);f=spr(f,'police',X,zy,96*k*1.35,a,0,mig(t,sg));f=glow(f,X,zy-230*k,60*k,(255,50,60) if mig(t,sg)==0 else (60,90,255),1.)
        for i,X_ in enumerate((-800,-330,260,760)):
            n=('fr','it','jp','gb')[i];X=960+X_*k;Y=zy+30*k;r=78*k
            with policaj(n): f=B(f,n,ZLO if t<34.6 else A(SCARE,U=.26,D=.24),t+i,X,Y,r,h=0 if t<34.9 else abs(s_(t*11+i))*20,S=ST(t,1.),**RIC)
            if t<34.9 and stre(t,i*2): f=vspyh(f,X,Y-r*.8,1.57,70*k,t,i);f=tras(f,och(t,X,Y-r*.8,960+X_*1.6,1300,i*.3,3.2,1,160),5)
        u=ss(t,32.6,hit);ks=mx(2.1,1.,u);sx=mx(1250,960,u);sy=mx(1030,zy,u);hh=abs(s_((t-32.6)*4.6))*170*ks*.6;f=ten(f,sx,sy,150*ks*.8);f=spr(f,'sejf',sx,sy-hh-70*ks,mx(190,120,u),20,P30(-(t-32.6)*400))
    else:
        u=t-hit
        for i,(sg,vy,R0) in enumerate(((-1,1.,1),(1,1.15,1.1),(0,1.5,1.3))):
            X=960+sg*(300+900*u)+(-140 if sg==0 else 0);Y=640-1100*vy*u+780*u*u;f=spr(f,'police',X,Y,140*(1+1.1*u)*R0,20,int(u*430/24+i*4)%14*24+24) if u<1.7 else f
        for i,n in enumerate(('fr','it','jp','gb')):
            e=BR_[i];
            if u<1.5:
                with policaj(n): f=trup(f,n,t,960+(i-1.5)*(260+700*u),700-900*u*(1+.2*e[1])+900*u*u,90*(1+1.2*u),rot=u*(9+i)*(1 if i%2 else -1),post=gari)
        f=vzryv(f,960,650,t,hit,560,sd=1);f=vzryv(f,560,690,t,hit+.18,330,sd=3);f=vzryv(f,1380,690,t,hit+.30,350,sd=2);f=FL(f,max(0,1-u/.14)*.8)
        f=kupyury(f,t,hit+.05,960,560,36,1.7,620,3.4,7);f=kupyury(f,t,hit+.7,960,300,18,1.8,420,3.4,8)
        for i,(a,X1) in enumerate(((36.5,700),(36.95,1250),(37.7,960))):        # мешки летят в кабину
            q=(t-a)/.62
            if 0<q<1: f=meshki(f,[(mx(960,X1,q),mx(430,1010,q)-340*math.sin(math.pi*q),mx(.12,1.15,q),q*5)])
    f=kapot(f);[f:=meshki(f,[(X1,915+5*s_(t*23+X1),.80,.15*(-1)**i)]) for i,(a,X1) in enumerate(((37.12,560),(37.57,1390),(38.32,980))) if t>a]
    wi=0;f=salon_(f,t,0,st=.18*s_(t*2.))
    gi=A(WOW,yaw=-.1,px=-.1) if t<36.4 else A(HA,cl=.10+.10*abs(s_(t*8)));gb=KRI(t) if t<36.4 else A(HA,cl=.14+.12*abs(s_(t*7)))
    return zerk(f,t,gi,gb)
CAM={0:[(0,1.0,960,560),(.6,1.0,960,560),(3.0,1.0,960,540),(3.3,1.0,960,540),(3.8,1.6,1330,800),(5.0,1.65,1330,800)],1:[(5.0,1.6,1200,760),(7.45,1.6,1200,760),(7.75,1.35,760,640),(9.4,1.35,760,640),(9.8,1.,960,540),(11,1.,960,540)],
 2:[(11,1.0,960,540),(12.9,1.0,960,540),(13.2,1.5,1420,700),(15.0,1.5,1420,700),(15.3,1.,960,540),(16.2,1.,960,540),(16.6,1.9,720,820),(17.5,1.9,720,820),(17.8,1.,960,540),(20.2,1.,960,540)],
 3:[(20.2,1.15,900,640),(21.2,1.15,900,640),(23.9,1.18,960,640),(24.05,1.7,1400,740),(25.4,1.7,1400,740),(25.8,1.,960,540),(27.2,1.,960,540)],
 4:[(27.2,1.,960,540),(28.6,1.,960,540),(29.4,1.25,900,640),(30.6,1.22,960,640),(32.0,1.1,1000,600),(33.2,1.1,1000,600)]}
ZV=[(0,0),(1.0,1),(10.2,2)]
def den(t): return 0 if t<.12 else mx(0,240000,ss(t,.12,1.2)) if t<36.5 else 240000+260000*ss(t,36.5,39.2)
frame=mission('gm1',[s1,s2,s3,s4,s5,s6],C,CAM,ZV,den,lambda t:1+int(max(0,t-1.5)**2.6*9))
