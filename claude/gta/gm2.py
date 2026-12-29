# gm2.py — миссия 2, новые куски погони: штраф себе, красный свет, автобус, пончик, мост. Куски b1.py вставляются между ними в плане съёмки
from obsh import *
C=[0,3.9,10.2,14.3,20.3,23.6,35.4,38.9,46.7]
AT.clear();AT.update({4:.35,205:4.9,206:6.75,212:10.75,213:13.25,210:24.8,211:28.2,207:35.75,208:37.2,209:40.7})
def KRI(t): return A(WOW,cl=.20+.18*abs(s_(t*9)),yaw=.25*s_(t*3),px=.4*s_(t*3))
def ekK(f,t,x,y,p,L,sq=0.,up=0.,an=0.,sy=1.):                          # сбоку с приседанием: L — лица us,br,au,inn
    P=lambda X,Z:(x+X*p*math.cos(an)+Z*sy*p*math.sin(an),y-Z*sy*p*math.cos(an)+X*p*math.sin(an))
    f=ten(f,x,y,p*2.5,.8);f=spr(f,'super',x,y,p,90,0,0,an,sy=sy)
    for n,g,X_,Z,r in(('au',L[2],-1.74,1.18,.38),('in',L[3],-1.02,.99,.29),('br',L[1],-.48,.95,.33),('us',L[0],.08,.92,.36)):
        X,Y=P(X_,Z);S=dict(ST(t+r*3,1.1));S['up']=S.get('up',0)+up;f=B(f,n,g,t,X,Y+2*s_(t*23+X_),r*p,sq=sq,rot=an+.03*s_(t*9+X_),S=S,capj=up*1.1,**(RIC if n in('au','in') else RIM))
    m=niz(y-.97*p*sy);m=np.where((XX-x)<-1.32*p,0,m) if not an else m
    return spr(f,'super',x,y,p,90,0,0,an,clip=m,sy=sy)
def s1(t):                                                           # Германия выписывает штраф сам себе под пулями
    f=BOK(t+15);y=905;p=330;X=930+14*s_(t*2);f=polF(f,t,X,y+80,p,90,.1);yy=y+80;u=np.clip((t-.6)/2.4,0,1)
    g=tk(A(SUS,yaw=.12,px=.35,py=.55 if .7<t<2.9 else 0),4,t,0,.26);g=blink(g,t,.3);f=B(f,'de',g,t,X-10,yy-p*1.36+128,128,S=ST(t,.4),post=gari,**RIC);f=spr(f,'police',X,yy+2.6*s_(t*31+.1),p,90,0,mig(t,.1),clip=niz(yy-p*1.02)*(np.abs(XX-X+10)<240))
    if t<3.15: a=.06*s_(t*3);f=ov(f,on(T(X+250,yy-p*1.10,.95,a),shtraf,u));f=ruki(f,[(X+250+40*s_(t*22)*(u<1),yy-p*1.20-10+u*150,.62,-.3,1)])
    else: v=(t-3.15);f=ov(f,on(T(X+250-1900*v,yy-p*1.1-380*v+500*v*v,.95,-v*7),shtraf,1.))
    for i in range(4):                                                # пули свистят мимо
        if stre(t,i*2,5): f=tras(f,[(2000,260+i*150,-200,330+i*130,(t*3.1+i*.27)%1)],8)
        k=math.floor(t*4+i*.3)/4;f=iskry(f,X-420+260*i,yy-p*(.6+.3*(i%2)),t,k,12,.6)
    return linii(f,t,2600,500,26,.2)
def svetofor(f,x,y,k,t,og=1):                                          # горящий светофор на перетяжке
    def fn(c):
        c.move_to(-60,y-60*k);c.curve_to(x-300,y-30*k,x-60,y-10*k,x,y);c.curve_to(x+60,y-10*k,x+500,y-40*k,W+60,y-70*k);c.set_source_rgb(.05,.04,.08);c.set_line_width(9*k);c.stroke()
        c.translate(x,y);c.scale(k,k);c.rotate(.12*s_(t*6));rr(c,-52,0,104,270,20);fs(c,'#1b1a2a',9)
        for i,cl in enumerate(('#ff2030','#5a4a10','#0c4a24')): c.new_path();c.arc(0,48+i*86,34,0,7);fs(c,cl,6)
    f=ov(f,fn);f=glow(f,x,y+48*k,90*k,(255,30,40),1.1)
    if og:
        for i in range(7): a=t*9+i*1.7;f=ov(f,lambda c:puh(c,[(x+(i-3)*17*k+9*s_(a),y+(40-28*abs(s_(a*.7+i))+j*36)*k,(30-j*3)*k*(.8+.3*s_(a+j))) for j in range(3)],('#c4200f','#ff5a12','#ffa61e','#ffe35a')[i%4],4*(i<2)))
        f=glow(f,x,y-20*k,170*k,(255,130,40),.9)
    return f
def s2(t):                                                           # «это был красный!»
    hit=4.35;d=t-hit;tx,ty=tryas(t,(hit,26));dx,dy=sh(t,.9);f=zf(UL(t+8),1.07,960+dx*2-tx,520+dy*2-ty,.7*s_(t*1.2))
    f=kopy(f,t,[(330+40*s_(t*1.5),700,125,15,.3),(1610+40*s_(t*1.2),715,130,345,.7)],1)
    if t<hit: k=mx(3.2,2.2,(t-3.9)/.45);f=svetofor(f,960,-60,k,t,0)
    else: k=max(.12,1.9/(1+d*2.3));f=svetofor(f,mx(960,1010,min(1,d)),mx(-40,330,1-math.exp(-d*1.6)),k,t)
    f=vzryv(f,985,190,t,hit,230,0)
    us=tk(A(HA if t<8.8 else SUS,yaw=.35 if t>6.5 else .1,px=.7 if t>6.5 else .2),206,t,.03,.40);inn=tk(A(SUS if t>4.7 else WOW,U=.2,D=.2,yaw=-.35,px=-.8),205,t,.03,.36)
    f=ekF(f,t,930+dx,1015+dy,350,us,A(CALM,yaw=mx(-.5,.5,ss(t,6.5,6.8)),px=mx(-.9,.9,ss(t,6.5,6.8)),U=.27,D=.25),A(SMI,yaw=.2),inn,an=.02*s_(t*1.7));return linii(f,t,960,500,30,.2)
def s3(t):                                                           # автобус поперёк
    f=zf(UL(50-t*1.25),1.10,960-14*s_(t*9),540,1.*s_(t*1.7));d=max(.05,14.55-t);k=1/(d*.95+.45);yb=470+300*k;p=150*k;x=mx(1700,1000,ss(t,10.3,14.3))
    f=ten(f,x,yb,p*5.4);f=spr(f,'bus',x,yb,p,270,an=.012*s_(t*20));f=glow(f,x-5.3*p,yb-.9*p,p*.9,(255,235,190),.8) if t>11 else f
    f=kapot(f);f=salon_(f,t,0,st=.5*s_(t*14)*ss(t,12.4,12.7));u=ss(t,13.0,13.15);gi=A(WOW,cl=.1) if t<13.1 else A(WOW,cl=.2)
    f=zerk(f,t,gi,tk(KRI(t) if t>12.9 else A(WOW,yaw=.1,py=.2),212,t,.06,.46));f=ov(f,lambda c:0) if 0 else f
    if t>13.05:                                                       # Австралия заглядывает сверху
        q=ss(t,13.05,13.2);g=tk(A(CALM,yaw=0,py=.2),213,t,.02,.34);f=B(f,'au',g,t,1560,mx(-60,470,q),210,rot=math.pi+.06*s_(t*5) if 0 else .10*s_(t*4),S=ST(t,1.),**RIC)
    return linii(f,t,960,480,40,.3)
def s4(t):                                                           # под автобусом; шапки; полиция — нет
    k0,k1=14.55,15.35;f=BOK(t);tx,ty=tryas(t,(k0,30),(k1+.15,30),(16.6,46),(17.15,40));f=np.roll(f,int(ty),0) if abs(ty)>1 else f;y=945+ty;x=1060+tx
    q=ss(t,14.3,14.5)*(1-ss(t,15.4,15.6));pr=1+.10*math.exp(-(t-15.55)*6)*s_((t-15.55)*26)*(t>15.55);sy=mx(1,.46,q)*pr;up=2.6*ss(t,14.75,14.95)*(1-ss(t,16.0,16.45)**2)
    bx=mx(2300,1500,(t-14.3)/.25) if t<k0 else mx(1500,330,(t-k0)/(k1-k0)) if t<k1 else 330-10*0;bh=265*math.sin(math.pi*min(1,max(0,(t-k0)/(k1-k0))));bp=232;ban=-.20*math.sin(2*math.pi*min(1,max(0,(t-k0)/(k1-k0))))
    if t>k1: bx=330-(t-k1)*70
    def bus_(f): f=ten(f,bx,y,bp*1.25);return spr(f,'bus',bx,y-bh,bp,0,an=ban)
    L=(A(SCARE,cl=.02,mw=.14,U=.28) if q>.3 else A(HA,yaw=.1),KRI(t) if t<16.6 else A(CALM,U=.27,D=.25,cl=.02),A(SMI,py=-.5 if up>.2 else 0),A(WOW) if t<16.4 else A(CALM,U=.26,D=.24))
    f=ekK(f,t,x,y,196,L,sq=.52*q,up=up,sy=sy);f=bus_(f)
    f=iskry(f,x-100,y-240,t,k0+.1,60);f=iskry(f,x+100,y-200,t,k0+.35,60);f=dym(f,330,y-10,t,k1,14,1.3)
    for i,(a,sd) in enumerate(((16.6,1),(17.15,2))):                       # полиция влетает в автобус
        X=mx(-900,-20,(t-a+.55)/.55)
        if a-.55<t<a: f=polF(f,t,X,y+4,185,90,.3+i)
        elif a<=t<a+1.5: u=t-a;f=spr(f,'police',60-240*u,y-200-760*u+700*u*u,185,90,(int(u*460/24)%14*24+24));f=vzryv(f,170,y-150,t,a,340+40*i,sd=sd)
    if t>17.2: [f:=dym(f,240,y-300,t,17.3+i*.3,7,1.,(.2,.17,.24)) for i in range(8)]
    return linii(f,t,2600,500,22,.18)
def s5(t):                                                           # сквозь пончиковую
    bo=20.62;tx,ty=tryas(t,(bo,56),(21.5,24),(22.35,60));f=FT('pon') if t<bo else FT('pon_d');f=zf(f,1.04,960-tx,540-ty)
    if t>=bo:
        q=ss(t,bo+.02,21.9);p=mx(80,350,q**1.5);x=mx(960,1290,q**1.4);yb=mx(790,1015,q**1.4);h=190*math.sin(math.pi*min(1,(t-bo)/.9))*(t<bo+.9)
        f=vzryv(f,960,700,t,bo,420,sd=4)
        w=t-20.95                                                     # пончик срывается с крыши и катится
        if w<0: f=spr(f,'ponch',960+5*s_(t*60),452,30.3,0) if 0 else f
        dy_=452 if w<0 else min(1005,452+1100*w*w) if t<22.2 else 1005
        X_=960-600*ss(t,21.0,22.35);P_=mx(61,205,ss(t,20.95,22.35));bn=abs(s_((t-21.66)*5.5))*120*math.exp(-(t-21.66)*1.6) if t>21.66 else 0
        f=ten(f,X_,1008,P_*1.7) if t>21.4 else f;f=krut(f,'ponch',X_,dy_-bn,P_,0,-(t-20.95)*4.2 if w>0 else 0,2.04)
        f=ekF(f,t,x,yb-h,p,A(HA,yaw=-.1),KRI(t),A(GRIN,mw=.36),A(WOW,yaw=-.3,px=-.7),an=.05*math.sin(q*3),hop=h/190)
        r=np.random.default_rng(4);Q=r.uniform(-1,1,(46,5));d=t-bo
        def skl(c):
            for i,e in enumerate(Q):
                X=960+e[0]*1300*d*(1.1-.3*d);Y=640+(e[1]-.7)*820*d+900*d*d
                if Y>H+60: continue
                c.save();c.translate(X,Y);c.rotate(e[2]*3+d*9*e[3])
                if i%3: s=20+34*abs(e[4])*(1+d);poly(c,[(-s,-s*.5),(s*.9,-s*.2),(s*.1,s)]);fs(c,'#d6f0ff',3)
                else: c.scale(.55+d*.5,.55+d*.5);ponchik(c,0,0,64,0,1,i%4)
                c.restore()
        f=ov(f,skl) if d<1.9 else f
        f=dym(f,X_,1000,t,21.66,14,1.4);f=dym(f,X_,1000,t,22.35,12,1.2)
    else: X=0;f=glow(f,960,640,mx(60,500,ss(t,20.3,bo)),(255,240,190),mx(.2,1.4,ss(t,20.3,bo)))
    return f
def donut(f,t,x,y,p,g,a,sz=0.,sl=0.):                                   # пончик катится, Германия ровно стоит в дырке
    f=ten(f,x,y,p*1.8);R=2.04*p;f=krut(f,'ponch',x,y,p,0,a,2.04);cy=y-R;rr_=.60*p
    f=ov(f,lambda c:(c.arc(x,cy,.62*p,0,7),c.set_source_rgb(.10,.05,.14),c.fill()));f=B(f,'de',g,t,x,cy+rr_*1.02,rr_*.92,S=ST(t,.3),**RIC);return f
def s6(t):                                                           # гигантский пончик гонится, внутри Германия
    q=ss(t,23.6,30.8);dx,dy=sh(t,.8);tx,ty=tryas(t,(31.0,44),(33.6,36),(24.3,16));f=zf(UL(t+1),1.07,960+dx*2-tx,520+dy*2-ty,.7*s_(t*1.2))
    x=560+26*s_(t*1.2);px_=mx(1420,1400,q)+60*s_(t*1.1);b=abs(s_(t*3.4))*46;pp=mx(108,168,q)*(1 if t<31 else 1);yp=mx(735,860,q)
    if t<30.4: f=kopy(f,t,[(1080+30*s_(t*1.7),655,100,0,.2),(1750+20*s_(t*1.3),680,108,345,.6)],1)
    e=ss(t,31.6,33.3)                                                 # ест
    if t>=30.4:                                                       # давит полицейскую
        X=mx(1080,1380,ss(t,30.4,31.0));s=ss(t,30.95,31.08);f=polF(f,t,X,700,110,0,.2) if s<.5 else f
        if s>=.5 and t<32: f=spr(f,'police',X,705+260*(t-31.02),125,0,0,0,sy=.28)
        f=vzryv(f,1400,760,t,31.0,240,sd=3)
    g=tk(A(SUS,yaw=0,px=-.3),210,t,0,.26)
    if e>0 and t<33.6: g=A(CALM,lid=.35+.3*s_(t*20),cl=.10+.10*abs(s_(t*16)),mw=.2,yaw=.35*s_(t*2.6),px=.6*s_(t*2.6))
    if t<33.6:
        f0=f.copy();f=donut(f,t,px_,yp-b,pp,g,-t*4.2 if 1 else 0)
        if e>0:                                                       # откусы по кругу
            m_=np.zeros((H,W),np.float32)
            for i in range(9):
                q=min(1,max(0,e*10-i));a_=i*2.4-t*4.2
                if q>0: [cv2.circle(m_,(int(px_+math.cos(a_+w_)*pp*(1.75+.25*(o_%2))),int(yp-b-2.04*pp+math.sin(a_+w_)*pp*(1.75+.25*(o_%2)))),int(pp*.50*q),1,-1,cv2.LINE_AA) for o_,w_ in enumerate((-.22,.0,.22))]
            cv2.circle(m_,(int(px_),int(yp-b-2.04*pp)),int(pp*.64),0,-1);m_=m_[...,None];f=f*(1-m_)+f0*m_
            f=iskry(f,px_,yp-2*pp,t,math.floor(t*6)/6,20,.8,((1,.4,.6),(.95,.7,.35),(1,.9,.5)))
    else:                                                            # доел — остался один шар в крошках
        u=t-33.6;Y=yp-2.04*pp+.6*pp+ (420*u*u if u<.6 else 160);Y=min(Y,yp+30);k_=max(0,u-.62)
        f=iskry(f,px_,yp-300,t,33.6,120,1.6,((1,.4,.6),(.95,.7,.35),(1,.9,.5)));f=ov(f,lambda c:[(c.save(),c.translate(px_+BR_[i][0]*900*u,yp-320+BR_[i][1]*500*u+900*u*u),c.rotate(u*9+i),c.scale(1,1),rr(c,-34,-22,68,44,16),fs(c,('#ff4a8a','#d99a4a')[i%2],5),c.restore()) for i in range(26)]) if u<1 else f
        xx=px_+260*k_;yy=Y-120*k_;r=pp*.55/(1+k_*1.2);f=ten(f,xx,yy,r) if u>.6 else f;f=B(f,'de',A(CALM,yaw=-.1,px=-.4,lid=.2,cl=0),t,xx,yy,r,S=ST(t,.4),rot=-t*7 if u>.62 else 0,**RIC)
    us=tk(A(CALM if t>27.6 else HA,U=.27,D=.25,yaw=.45 if t>25 else .1,px=.8 if t>25 else 0,by=-.38),211,t,.03,.42)
    inn=A(WOW,yaw=.45,px=.9,cl=.12) if t<33.5 else A(HA,yaw=.4,px=.8);br=KRI(t) if t<33.6 else A(HA,yaw=.35,px=.7)
    f=ekF(f,t,x+dx,1015+dy+ty,325,us,br,A(HA,yaw=.4,px=.8),inn,an=.03*s_(t*1.3),hop=abs(s_(t*3.4))**6*.3);return linii(f,t,960,500,30,.2)
def s7(t):                                                           # «мост поднят!» — «мы тоже!»
    dx,dy=sh(t,1.1);f=zf(UL(t+4),1.07,960+dx*2,520+dy*2,.8*s_(t*1.4));f=kopy(f,t,[(420+30*s_(t*1.7),690,130,15,.2),(960+30*s_(t*1.1),650,105,0,.9),(1540+30*s_(t*1.3),700,135,345,.6)],1)
    q=ss(t,38.2,38.8);inn=tk(A(WOW,yaw=-.2,px=-.3),207,t,.05,.44);us=tk(A(HA,U=.26),208,t,.04,.44)
    return linii(ekF(f,t,960+dx,1015+dy-q*q*260,360*(1+.25*q),us,KRI(t),A(HA,py=-.3),inn,an=.02*s_(t*2)-.03*q,hop=.4*abs(s_(t*7))*ss(t,37.2,37.4)+q),t,960,500,50,mx(.25,.5,q))
def s8(t):                                                           # прыжок через разведённый мост
    a,b=39.35,45.2;la=b;tx,ty=tryas(t,(la,60),(46.0,24));sun_=FT('most2');u=(t-a)/(b-a);z=1.0;f=zf(sun_,1.05,960-tx,540-ty)
    f=glow(f,960,420,520,(255,150,120),.35)
    def pos(u): return mx(560,1350,u),430-215*math.sin(math.pi*min(1,max(0,u)))**.9
    # полиция прыгает следом и падает в воду
    for i,(t0,x1,sd) in enumerate(((41.0,800,1),(42.1,930,2),(43.2,1060,3))):
        d=t-t0
        if d<0: q=(d+.8)/.8;f=spr(f,'police',mx(300,560,q),mx(590,440,q),62,90,an=-.48,m=mig(t,i)) if q>0 else f
        else:
            X=560+(x1-560)*min(1.2,d/.95);Y=440-420*d+760*d*d
            if Y<850: f=spr(f,'police',X,Y,62,90,(int(d*260/24)%14*24+24))
            f=vsplesk(f,x1+20,850,t,t0+1.05,1.,1.25,i)
    if t<a: q=(t-38.9)/(a-38.9);X,Y=mx(330,560,q),mx(575,430,q);an=-.48
    elif t<b: X,Y=pos(u);an=mx(-.48,.42,u)
    else: q=t-b;X,Y=1350+430*q,430+215*min(1,q*1.6);an=.47*(1-ss(t,b+.35,b+.7))
    fly=a<t<b;hb=ss(t,a,a+.5)*(1-ss(t,b-.5,b));P_=92
    sx=lambda X_,Z:(X+X_*P_*math.cos(an)+Z*P_*math.sin(an),Y-Z*P_*math.cos(an)+X_*P_*math.sin(an))
    f=spr(f,'super',X,Y,P_,90,an=an)
    for n,g,X_,Z,r,hh in(('au',A(HA,mw=.36,cl=.1),-1.74,1.18,.38,.55),('in',A(WOW),-1.02,.99,.29,.8),('br',tk(KRI(t),209,t,.05,.46),-.48,.95,.33,1.25),('us',A(HA,cl=.12),.08,.92,.36,.5)):
        x_,y_=sx(X_,Z+hh*hb*(1+.08*s_(t*7+X_)));S=dict(ST(t,1.6));S['up']=.5*hb;f=B(f,n,g,t,x_,y_,r*P_,rot=an*.4+.25*s_(t*4+X_*3)*hb,S=S,capj=.6*hb,**(RIC if n in('au','in') else RIM))
    m=niz(sx(0,.97)[1]) if abs(an)<.05 else 1;f=spr(f,'super',X,Y,P_,90,an=an,clip=((XX-X)*math.sin(-an)+(YC-Y)*math.cos(an)>-.97*P_).astype(np.float32)*((XX-X)*math.cos(an)+(YC-Y)*math.sin(an)>-1.32*P_))
    f=kupyury(f,t,a+.2,X-80,Y-60,24,.5,300,4.,5);f=iskry(f,X,Y,t,b,90);f=dym(f,1360,440,t,b,14,1.2)
    if fly: f=linii(f,t,X+500,Y,16,.14)
    z=mx(1.25,2.3,ss(t,39.9,40.6)*(1-ss(t,42.4,43.1)))*mx(1,1/1.25,ss(t,42.4,43.1)*(1-ss(t,45.2,45.6)));return nz_(f,z,mx(X,960,ss(t,42.4,43.1)*(1-ss(t,45.2,45.6))),mx(Y-95,540,ss(t,42.4,43.1)*(1-ss(t,45.2,45.6))))
CAM={0:[(0,1.15,900,600),(2.9,1.15,900,600),(3.3,1.,960,540),(3.9,1.,960,540)],1:[(3.9,1.,960,540),(4.6,1.,960,540),(4.85,1.5,1150,640),(6.4,1.5,1150,640),(6.75,1.35,860,680),(9.4,1.38,860,680),(10.2,1.,960,540)],
 3:[(14.3,1.,960,540),(15.2,1.,960,540),(15.5,1.45,1000,700),(16.35,1.45,1000,700),(16.55,1.,960,540),(20.3,1.,960,540)],
 5:[(23.6,1.,960,540),(24.6,1.,960,540),(24.95,1.7,1400,470),(27.6,1.7,1400,470),(27.95,1.45,660,680),(30.4,1.45,660,680),(30.7,1.,960,540),(31.7,1.,960,540),(32.1,1.5,1300,560),(33.3,1.5,1300,560),(33.6,1.,960,540),(35.4,1.,960,540)],
 6:[(35.4,1.45,1290,520),(36.9,1.45,1290,520),(37.15,1.3,800,620),(38.3,1.25,860,640),(38.8,1.,960,540)]}
ZV=[(-9,4)]
frame=mission('gm2',[s1,s2,s3,s4,s5,s6,s7,s8],C,CAM,ZV,lambda t:int(np.interp(t,[0,20.3,20.301,35.4,35.401,46.7],[567000,641000,669000,724000,760000,800000])),lambda t:float(np.interp(t,[0,20.3,20.301,35.4,35.401,46.7],[520000,960000,1120000,1450000,1660000,1900000])))
