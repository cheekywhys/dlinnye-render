# b1.py — проба боя, минута. b1.py s лист t… | r от до папка | k файл t
from boj import *
C=[0,9.4,18.4,26.0,36.0,52.2,62.0]
AT.clear();AT.update({127:.35,26:2.3,129:7.55,7:9.7,29:14.5,3:16.5,67:19.5,47:26.9,48:28.9,78:39.7,132:52.9,57:58.4})
STO=np.array(cv2.imread(GD+'bg/stoit.jpg')[...,::-1]) if os.path.exists(GD+'bg/stoit.jpg') else np.zeros((1080,1920,3),np.uint8)
STO=cv2.resize(STO,(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
WOW=A(SCARE,U=.29,D=.27,cl=.26,mw=.24);ZLO=dict(SUS,U=.13,D=.16,bt=.20,mw=.2)
YC=XX*0+YY
def niz(y): return np.clip((YC-y)/2+.5,0,1)
def ekF(f,t,x,y,p,us,br,au=None,inn=None,an=0.,hop=0.,mid=None,sp=1.,noz=0):    # суперкар спереди с экипажем; mid(f) рисует то, что держит задний ряд
    P=lambda X,Z:(x+X*p*math.cos(an)+Z*p*math.sin(an),y-Z*p*math.cos(an)+X*p*math.sin(an));j=lambda s:.012*p*s_(t*23+s)*sp
    mz=1-((XX<x-1.0*p)&(YC>y-1.42*p)&(YC<y-.99*p)).astype(np.float32) if noz else 1
    f=ten(f,x,y,p*1.75,.8);f=spr(f,'super',x,y,p,0,0,0,an,clip=mz if noz else None)
    if inn: X,Y=P(.98,1.42);f=B(f,'in',inn,t,X,Y+.30*p+j(2)-hop*.35*p,.30*p,rot=an-.05*s_(t*4.4),S=ST(t+.7,1.4),**RIC)
    if au: X,Y=P(-.02,1.98);f=B(f,'au',au,t,X,Y+.36*p+j(1)-hop*.3*p,.36*p,rot=an+.05*s_(t*4+1),S=ST(t,1.4),**RIC)
    if mid: f=mid(f,P)
    X,Y=P(.50,1.32)
    if br: f=B(f,'br',br,t,X,Y+.38*p+j(3)-hop*.3*p,.38*p,rot=an+.08+.06*s_(t*13)*sp,S=ST(t+.3,1.),capj=hop*.4,**RIM)
    X,Y=P(-.55,1.34)
    if us: f=B(f,'us',us,t,X,Y+.42*p+j(4)-hop*.2*p,.42*p,rot=an-.06+.03*s_(t*3.3),S=ST(t,1.),capj=hop*.25,**RIM)
    f=spr(f,'super',x,y,p,0,0,0,an,clip=niz(y-1.10*p)*mz)
    if us: f=ruki(f,[(*P(-.55+sg*.26,1.13+.05*sg*s_(t*2.6)),.0013*p,sg*.4,-sg) for sg in(-1,1)])
    for sg in(-1,1): f=glow(f,*P(sg*.80,.74),p*.13,(255,240,205),.35)
    return f
def ekB(f,t,x,y,p,us,br,au,inn,an=0.,fl=1,gun=None,hop=0.,upa=0.,**k):   # сбоку. gun(f,P) — оружие Австралии
    P=lambda X,Z:(x+fl*X*p*math.cos(an)+Z*p*math.sin(an),y-Z*p*math.cos(an)+fl*X*p*math.sin(an));j=lambda s:.012*p*s_(t*23+s)
    f=ten(f,x,y,p*2.5,.8);f=spr(f,'super',x,y,p,90,0,0,an,fl)
    X,Y=P(-1.74,1.56)
    if au: f=B(f,'au',au,t,X,Y+.38*p+j(1),.38*p,rot=an+.05*s_(t*4+1)+upa,h=hop*.4*p,S=ST(t,1.3),**RIC)
    for n,g,q,X_,r in[q_ for q_ in(('in',inn,.7,-1.02,.29),('br',br,.3,-.48,.33),('us',us,0,.08,.36)) if q_[1]]: X,Y=P(X_,1.28);f=B(f,n,g,t,X,Y+r*p+j(X_)-hop*.25*p,r*p,rot=an+(.06*s_(t*11) if n=='br' else -.04),S=ST(t+q,1.1),**RIM)
    m=niz(y-.97*p);m=np.where((XX-x)*fl<-1.32*p,0,m) if not an else m
    f=spr(f,'super',x,y,p,90,0,0,an,fl,clip=m);return gun(f,P) if gun else f
def kopy(f,t,L,fire=1,tg=None):                                       # полиция сзади: (x,y,ppm,ракурс,фаза)
    for x,y,p,a,ph in sorted(L,key=lambda q:q[1]):
        f=polF(f,t,x,y,p,a,ph)
        if fire:
            for sg in(-1,1):
                X,Y=x+sg*.92*p,y-1.02*p;n=('fr','it','jp','gb')[int(ph*3+(sg>0))%4]
                with policaj(n): f=B(f,n,ZLO,t+ph,X,Y+.24*p,.24*p,S=ST(t,1.),**RIC) if p>120 else f
                if stre(t,ph*2+sg): f=vspyh(f,X+sg*.05*p,Y+.02*p,1.45,p*.34,t,int(ph*9)+sg);f=tras(f,och(t,X,Y,960+(x-960)*1.7+sg*300,1120,ph+sg*.3,4.,1,240),max(3,p*.03))
    return f
def kapot(f):
    def kap(c):
        c.move_to(180,1090);c.curve_to(330,900,620,850,960,850);c.curve_to(1300,850,1590,900,1740,1090);c.close_path();fs(c,lin(0,850,0,1080,[(0,'#ff5a50'),(.35,'#e8182a'),(1,'#7a0418')]),9)
        for sg in(-1,1): c.move_to(960+sg*150,862);c.curve_to(960+sg*200,920,960+sg*250,1000,960+sg*290,1090);c.set_source_rgba(.35,0,.06,.6);c.set_line_width(9);c.stroke()
        c.move_to(560,905);c.curve_to(700,868,850,862,900,862);c.set_source_rgba(1,.85,.85,.55);c.set_line_width(12);c.stroke()
    return ov(f,kap)
def salon_(f,t,wi=0.,st=None):                                       # вид из-за руля: дворники, приборка, руки
    st=.3*s_(t*1.7+.6) if st is None else st
    def salon(c):                                                    # дворники, приборка, руль, руки, стойки
        for x0,l in((560,560),(1120,560)): a=mx(-.12,-2.65,wi);c.move_to(x0+280,985);X,Y=x0+280+math.cos(a)*l,985+math.sin(a)*l*.9;c.line_to(X,Y);c.set_line_cap(1);c.set_source_rgb(.05,.04,.08);c.set_line_width(20);c.stroke()
        c.move_to(0,1090);c.line_to(0,980);c.curve_to(400,930,1500,930,1920,980);c.line_to(1920,1090);c.close_path();fs(c,lin(0,940,0,1080,[(0,'#3a3054'),(1,'#100c1c')]),9)
        for sg in(-1,1): poly(c,[(960+sg*960,0),(960+sg*760,0),(960+sg*930,980),(960+sg*960,980)]);fs(c,'#17122a',8)
        c.rectangle(0,0,1920,34);fs(c,'#17122a',6)
    f=ov(f,salon)
    f=ov(f,lambda c:(c.save(),c.translate(620,1130),c.rotate(st),c.scale(1,.72),c.arc(0,0,250,0,7),c.set_source_rgb(.05,.04,.08),c.set_line_width(52),c.stroke(),c.arc(0,0,250,0,7),c.set_source_rgb(.23,.19,.34),c.set_line_width(26),c.stroke(),c.restore()))
    a=st;f=ruki(f,[(620+math.cos(a+q)*250,1130+math.sin(a+q)*180,.95,a+.3*sg,sg) for q,sg in((-2.45,-1),(-.70,1))])
    return f
def zerk(f,t,gi,gb):                                                 # лица Индии и Бразилии в зеркале
    def zer(f):
        x,y,w,h=960,150,390,122;g=f.copy();g[y-h:y+h,x-w:x+w]=g[y-h:y+h,x-w:x+w]*0+np.array([52,34,76.]);g=B(g,'in',gi,t,x-185,y+138,138,S=ST(t,1.),**RIC);g=B(g,'br',gb,t,x+180,y+142,138,rot=.08*s_(t*13),S=ST(t+.3,1.),**RIM)
        m=np.zeros((H,W),np.float32);cv2.rectangle(m,(x-w+26,y-h+26),(x+w-26,y+h-26),1,-1);cv2.circle(m,(x,y),1,1,-1);m=np.clip(cv2.GaussianBlur(m,(0,0),1)*1.,0,1)[...,None];f=f*(1-m)+g*m
        return ov(f,lambda c:(rr(c,x-w+22,y-h+22,2*w-44,2*h-44,26),c.set_source_rgb(.05,.04,.08),c.set_line_width(16),c.stroke(),c.move_to(x,y-h+20),c.line_to(x,20),c.set_line_width(20),c.stroke()))
    return zer(f)
# ---------- 1. погоня, граната
def s1(t):
    bo=5.95;kr=7.15;dx,dy=sh(t,1.);q=ss(t,0,1.);p=mx(470,365,q)+14*s_(t);tx,ty=tryas(t,(bo,46),(kr,60),(1.35,16));x=mx(980,940,q)+45*s_(t*1.3);y=1015+(p-365)*.9
    f=zf(UL(t+.2),1.07,960+dx*2-tx,520+dy*2-ty,.8*s_(t*1.1));v=1 if t<bo else 0
    L=[(560+60*s_(t*1.3),640+20*s_(t*1.1),105,15,0.),(1370+60*s_(t*.9+1),655+22*s_(t*1.4),112,345,.3)]
    if t<bo: L+=[(330+60*s_(t*1.1+2),800+20*s_(t*1.6),185,15,.55),(1545+50*s_(t*1.2+3),790+25*s_(t*1.3),190,345,.8)]
    else: L=[(a+(b-a)*0,b,c,d,e) for a,b,c,d,e in L]
    f=kopy(f,t,L,1)
    if t>=bo:                                                       # машины подброшены
        u=t-bo;w=min(1,u/(kr-bo))
        X=1545+130*w;Y=640-900*u+745*u*u;p_=mx(190,300,w)
        if t<kr: f=spr(f,'police',X,min(Y,800),p_,20,int(u*430/24)%14*24+24)
        else: f=ten(f,1690,985,420,.8);f=spr(f,'police',1690+300*(t-kr),760+20*s_(t*30)*math.exp(-(t-kr)*4)+240*(t-kr),300,20,168,an=.1*(t-kr)*3)
        u2=u*1.15;f=spr(f,'police',330-260*u2,650-620*u2+520*u2*u2,mx(185,210,min(1,u2)),20,int(u2*500/24)%14*24+24) if u2<1.7 else f
        f=vzryv(f,1500,800,t,bo,330);f=vzryv(f,360,810,t,bo+.10,300,sd=2)
    if t>=kr: f=vzryv(f,1640,900,t,kr,250,sd=1);f=iskry(f,1500,960,t,kr,70)
    us=blink(tk(A(HA,yaw=.1+.3*s_(t*.9),px=.3*s_(t*.9)),26,t,.02,.36),t,.4)
    if t>7.3: us=tk(A(HA,yaw=.5,px=.8,py=-.2),129,t,.02,.34)
    if bo<t<bo+.7 or kr<t<kr+.35: us=A(SCARE,cl=.2,mw=.2)
    br=tk(A(WOW,yaw=.25*s_(t*5),px=.5*s_(t*7)),127,t,.05,.42) if t<2.2 else A(WOW,cl=.20+.18*abs(s_(t*9)),yaw=.25*s_(t*3),px=.4*s_(t*3))
    th=5.25;inn=A(CALM,yaw=.2,px=.2,py=.3) if t<4.2 else A(HA,yaw=-.2,px=-.5) if t<th else A(HA,yaw=.4,px=.6) if t<bo else A(HA,cl=.2)
    def mid(f,P):
        X,Y=P(1.02,1.42);X2,Y2=P(1.30,1.50)
        if 4.0<t<th:                                                  # достал гранату, выдернул чеку
            Y2-=ss(t,4.0,4.4)*.32*p;pu=ss(t,4.65,4.85);f=spr(f,'granata',X2,Y2,p*1.0,90,an=.3+.5*ss(t,4.9,th));f=ruki(f,[(X2+10,Y2+.16*p,.0014*p,.2,1),(X2-.05*p-.35*p*pu,Y2-.22*p-.1*p*pu,.0012*p,0,-1)])
            if t>4.7: f=ov(f,lambda c:(c.arc(X2-.05*p-.42*p*pu,Y2-.24*p-.1*p*pu,.05*p,0,7),c.set_source_rgb(.95,.9,.8),c.set_line_width(5),c.stroke()))
        return f
    f=ekF(f,t,x+dx,y+dy,p,us,br,A(HA if t>bo else SMI,yaw=-.25,px=-.4,cl=.08+.1*abs(s_(t*7)) if t<4 else .1),inn,an=-.03+.03*s_(t*1.3)+tx*.0009,hop=abs(s_((t-bo)*9))*math.exp(-(t-bo)*4) if t>bo else abs(s_(t*3.1))**8*.25,mid=mid,noz=t>4.02)
    if t>4.02:
        u=t-4.02;f=iskry(f,x-1.17*p,y-1.15*p,t,4.02,40,.8)
        if u<1.2: X,Y=x-1.17*p-420*u,y-1.15*p-520*u+1500*u*u;f=ov(f,lambda c:(c.translate(X,Y),c.rotate(-u*11),rr(c,-44,-26,88,52,18),fs(c,'#e8182a',7),rr(c,-32,-16,64,32,8),fs(c,'#cfe8ff',3)))
    if th<=t<bo: u=(t-th)/(bo-th);f=spr(f,'granata',mx(1360,1530,u),mx(420,760,u)-330*u*(1-u)*2.4,mx(330,120,u),90,int(u*12)%6*60)
    if t>4.9: X,Y=1300,300
    if t>=kr: f=ov(f,lambda c:[(c.save(),c.translate(1500+BR_[i][0]*700*(t-kr)*2,880+BR_[i][1]*500*(t-kr)*2-300*(t-kr)+1500*(t-kr)**2),c.rotate(i+t*9),poly(c,[(-18,-10),(16,-14),(8,16)]),fs(c,'#cfe8ff',3),c.restore()) for i in range(18)]) if t<kr+.8 else f
    return linii(f,t,960,500,30,.2)
# ---------- 2. базука сбоку
def s2(t):
    fi=12.05;ht=12.42;h2=13.55;x=1405+25*s_(t*1.1);y=930;p=200;tx,ty=tryas(t,(fi,14),(ht,48),(h2,40));z=mx(1.0,1.12,ss(t,14.2,14.6))-.12*ss(t,16.1,16.5)
    f=BOK(t);f=np.roll(f,int(ty),0) if abs(ty)>1 else f;y+=ty;x+=tx
    Lp=-160+480*ss(t,9.4,10.6)+25*s_(t*2.2)
    if t<ht: f=polF(f,t,Lp,y+5,180,90,.2);
    if t<ht:
        with policaj('it'): f=B(f,'it',ZLO,t,Lp-10,y-180*1.45+56,56,S=ST(t,1.),**RIC)
        f=vspyh(f,Lp+95,y-180*1.42,-.05,70,t,3) if stre(t,.4) else f;f=tras(f,och(t,Lp+110,y-256,2000,y-320,.2,3.4,2,130),6)
    else:
        u=t-ht;Y=y-170-820*u+640*u*u
        if Y<y-90 or u<.6: f=spr(f,'police',Lp-260*u,Y,180,90,(360-int(u*470/24)%14*24-24)%360 or 24)
        f=vzryv(f,Lp+130,y-110,t,ht,330)
    if t>=12.7:                                                      # вторая влетает в воронку
        X2=-500+820*ss(t,12.7,h2)
        if t<h2: f=polF(f,t,X2,y+5,180,90,.7)
        else:
            u=t-h2;f=spr(f,'police',X2-520*u,y-190-560*u+560*u*u,180,90,(int(u*500/24)%14*24+24)) if u<1.5 else f;f=vzryv(f,X2+80,y-120,t,h2,340,sd=3)
    if t>15.4:                                                       # Германия выезжает из дыма
        X3=mx(-420,340,ss(t,15.5,16.4))+14*s_(t*2);f=polF(f,t,X3,y+10,190,90,.1);g=tk(A(SUS,yaw=.35,px=.5),3,t,0,.26);f=B(f,'de',g,t,X3-6,y+10-190*1.36+74,74,S=ST(t,.4),post=gari,**RIC)
        f=spr(f,'police',X3,y+10+2.6*s_(t*31+.1),190,90,0,mig(t,.1),clip=niz(y+10-190*1.02)*(np.abs(XX-X3)<150))
        [f:=dym(f,X3-560+i*50,y-150,t,15.6+i*.45,7,.8,(.25,.2,.28)) for i in range(5)]
    aim=ss(t,11.4,11.8);au=tk(A(HA if t<fi else SMI,yaw=-.35,px=-.6),7,t,.02,.34);au=tk(au,29,t,.02,.32) if t>14 else au
    if fi-.35<t<fi+.05: au=dict(au,U=.05,lid=1.)
    def gun(f,P):
        if t<11.0: return f
        e=ss(t,11.0,11.35);X,Y=P(-1.95+.16*math.exp(-(t-fi)*7)*(t>fi),1.36-(1-e)*.7)
        if t>14.2: e=1;Y+=ss(t,14.2,14.5)*30
        f,_=stvol(f,'bazuka',X,Y,p*.92,-.03,-1,fi<=t<fi+.1,t,ruka=.36);return dym(f,X+150,Y,t,fi,12,1.1,(.95,.9,.95))
    face=(A(HA,yaw=.3,px=.6),A(WOW,yaw=-.3,px=-.7,cl=.2+.14*abs(s_(t*8))),A(CALM,yaw=-.2,px=-.6)) if t<ht or t>14 else (A(SCARE,yaw=-.3,px=-.7),A(WOW,yaw=-.4,px=-.9),A(HA,yaw=-.3,px=-.7))
    f=ekB(f,t,x,y,p,face[0],face[1],au,face[2],an=.006*s_(t*9),gun=gun,hop=max(0,s_((t-ht)*7))*math.exp(-(t-ht)*3) if t>ht else 0)
    if fi<=t<ht: u=(t-fi)/(ht-fi);X=mx(x-3.0*p,Lp+170,u);Y=y-mx(1.52*p,140,u);f=dym(f,X+90,Y,t,fi,8,.6);f=vspyh(f,X+70,Y,0,120,t);f=spr(f,'raketa',X,Y,210,270)
    return zf(f,z,960,540) if 0 else f
# ---------- 3. вид от водителя: прохожие
PRO=[(18.75,'fr',-.55,-1),(19.55,'jp',.45,1),(20.35,'ca',-.1,-1),(20.95,'eg',.62,1),(21.45,'nz',-.7,-1),(24.1,'gb',.35,1),(24.6,'fr',-.35,-1),(25.1,'it',.6,1)]
SP_=21.95
def s3(t):
    ts=[(a,20) for a,*_ in PRO if a<=t]+[(SP_,40)];tx,ty=tryas(t,*ts);f=zf(UL(50-t*1.25),1.10,960-tx-60*s_(t*1.7),540-ty,1.5*s_(t*1.7))
    for a,n,X0,sg in sorted(PRO,key=lambda q:-q[0]):
        d=a-t
        if 0<d<1.7:                                                   # бежит навстречу, увеличивается
            k=1/(d*3.2+1);x=960+X0*760*k;y=470+430*k;r=165*k;f=ten(f,x,y,r);f=B(f,n,A(WOW,cl=.3,yaw=.2*s_(t*9)),t,x+20*k*s_(t*15),y,r,h=abs(s_(t*14+X0))*.35*r,rot=.15*s_(t*15),S=ST(t,1.5),hands=[(.8,-.9+.2*s_(t*20),0,.5,1),(-.8,-.9-.2*s_(t*20),0,.5,-1)],**RIM)
        elif -.75<d<=0:                                               # отлетает
            u=-d;x=960+X0*760+sg*1500*u;y=900-1500*u+1000*u*u;f=trup(f,n,t,x,y,165+110*u,rot=sg*u*13);f=bryzgi(f,960+X0*760,760,t,a,1.);f=zvezdy(f,960+X0*760+sg*900*u,600-500*u,120,t)
    f=kapot(f)
    for a,*_ in PRO: f=iskry(f,960+_[1]*700,820,t,a,26,.7)
    if SP_<=t<23.55:                                                  # шлёпнулся на стекло
        u=t-SP_;q=math.exp(-u*9);w=ss(t,23.05,23.5);x=960-1500*w;y=560+36*ss(t,22.2,23.1)-60*w;R=300
        f=trup(f,'it',t,x,y+R*(1-.12*q),R,rot=.12*s_(u*3)+w*-1.4,sq=.10+.22*q);f=ruki(f,[(x-R*1.12,y-90,1.5,-.4,-1),(x+R*1.12,y-70,1.5,.4,1)]) if w<.02 else f
        if w<.02: f=ov(f,lambda c:[(c.move_to(960+math.cos(a)*330,560+math.sin(a)*310),[c.line_to(960+math.cos(a+.05*(-1)**i)*(330+i*70*(.6+.4*s_(a*7))),560+math.sin(a+.05*(-1)**i)*(310+i*60)) for i in range(1,5)],c.set_source_rgba(1,1,1,.75),c.set_line_width(4),c.stroke()) for a in np.linspace(.3,6.4,11)])
    f=bryzgi(f,960,560,t,SP_,1.5,30)
    wi=ss(t,22.85,23.45)-ss(t,23.5,24.0)
    f=salon_(f,t,wi)
    return zerk(f,t,tk(A(WOW,yaw=-.1,px=-.2),67,t,.03,.36),A(WOW,cl=.22+.16*abs(s_(t*9)),yaw=.1))
# ---------- 4. вертолёт
def s4(t):
    fi=31.75;ht=32.15;gr=33.75;x=1290+40*s_(t*1.2);y=950;p=208;tx,ty=tryas(t,(ht,40),(gr,70),(fi,12));f=BOK(t);f=np.roll(f,int(ty),0) if abs(ty)>1 else f;x+=tx;y+=ty
    HX=mx(-420,430,ss(t,26.1,27.0))+50*s_(t*1.5);HY=mx(120,300,ss(t,26.1,27.0))+22*s_(t*2.3)
    if t<ht:
        def luch(c): poly(c,[(HX+130,HY+90),(x-330,y-30),(x+330,y+10)]);c.set_source_rgba(1,.97,.8,.20);c.fill()
        f=ov(f,luch);f=spr(f,'heli',HX,HY,118,90,20,0);f=glow(f,HX-20,HY+95,46,(255,50,50) if mig(t) else (60,90,255),1.);f=B(f,'gb',ZLO,t,HX+118*1.55,HY+30,40,S=ST(t,.6),**RIC) if 0 else f
        if stre(t,1,14) and 26.9<t<31.5:
            f=vspyh(f,HX+118*1.9,HY+118*1.05,.55,100,t,5);f=tras(f,och(t,HX+118*2,HY+118*1.1,x-150+60*s_(t*3),y-120,.1,4.5,3,170),7)
        if 26.9<t<31.6: k=int(t*9)/9;f=iskry(f,x-300+430*(.5+.5*s_(k*31)),y-60+50*s_(k*17),t,k,16,.55);f=dym(f,x-520+900*(.5+.5*s_(k*13)),y+30,t,k,5,.4,(.8,.7,.85))
    else:                                                          # падает, кружась
        u=(t-ht)/(gr-ht);X=mx(HX,1720,min(1,u)**1.3);Y=mx(HY,820,min(1,u)**2)-160*math.sin(min(1,u)*math.pi)
        for i in range(12): q=ht+i*.13;w=(q-ht)/(gr-ht);f=dym(f,mx(HX,1720,w**1.3)-250*(t-q),mx(HY,820,w*w)-160*math.sin(w*math.pi),t,q,6,1.3,(.22,.18,.26)) if q<min(t,gr) else f
        if t<gr: f=spr(f,'heli',X,Y,mx(118,150,u),(10+20*(int((t-ht)*26)%18)),an=.35*s_(t*8));f=vspyh(f,X-30,Y-40,-1.8,150,t,2);f=glow(f,X,Y,120,(255,120,40),.6)
        f=vzryv(f,HX+40,HY,t,ht,230,0)
    ho=max(0,s_((t-29.0)*6))*math.exp(-(t-29.0)*1.6) if t>29 else 0
    us=tk(A(HA,yaw=.2,px=.3),48,t,.02,.36);us=A(SCARE,yaw=.2,cl=.2) if 32.2<t<33.4 else us
    br=tk(A(WOW,yaw=-.2,px=-.6,py=-.6),47,t,.05,.42)
    aim=ss(t,31.0,31.5);au=A(HA,yaw=-.2,px=-.7,py=-.6) if t<gr else A(GRIN,mw=.36,yaw=.2)
    if fi-.4<t<fi: au=dict(au,U=.05,lid=1.)
    ug=math.atan2(y-1.5*p-HY,(x-1.95*p)-HX)
    def gun(f,P):
        if t<30.7 : return f
        e=ss(t,30.7,31.05);X,Y=P(-1.92,1.46-(1-e)*.7);f,_=stvol(f,'bazuka',X,Y,p*.92,mx(0,ug,aim)-(.5*ss(t,32.6,33)),-1,fi<=t<fi+.1,t,ruka=.36);return dym(f,X+130,Y+70,t,fi,12,1.1)
    k=ss(t,28.9,29.1)-ss(t,31.2,31.5)                                  # Бразилия вцепилась в США
    f=ekB(f,t,x+60*s_(t*3.1)*(t<31),y,p,us,A(WOW,yaw=.5,px=.6,cl=.12) if k>.5 else br,au,A(WOW if t<ht else HA,yaw=-.2,px=-.6,py=-.5),an=.01*s_(t*7),gun=gun,hop=ho)
    if t<31 and k>.5: f=ruki(f,[(x+60*s_(t*3.1)+q*p,y-z*p,.36,.3,1) for q,z in((-.20,1.40),(-.10,1.12))])
    if fi<=t<ht: u=(t-fi)/(ht-fi);X=mx(x-2.9*p,HX+60,u);Y=mx(y-1.75*p,HY+20,u);A_=math.atan2(HY-y+1.75*p,HX-x+2.9*p);f=dym(f,X+60,Y+50,t,fi,9,.7);f=vspyh(f,X-math.cos(A_)*70,Y-math.sin(A_)*70,A_+math.pi,120,t);f=spr(f,'raketa',X,Y,210,90,an=A_)
    if t>=gr: f=vzryv(f,1720-1500*max(0,t-gr-.25)*(t>gr+.25),860,t,gr,470,sd=2)
    return f
def luzha(f,x,y,w):
    if w<4: return f
    return ov(f,lambda c:[(c.save(),c.translate(x+dx*w,y+dy*w*.2),c.scale(1,.24),c.new_path(),c.arc(0,0,w*q+e,0,7),c.restore(),c.set_source_rgb(*hx(cl)),c.fill()) for e,cl in((5,'#4a0510'),(0,'#d8142a')) for dx,dy,q in((0,0,.8),(.7,.4,.45),(-.7,-.2,.5),(.2,-.8,.5))])
def trup_(f,n,t,X,Y,r,rot):
    if n in('jp','it','fr','gb'):
        with policaj(n): return trup(f,n,t,X,Y,r,rot=rot,post=gari)
    return trup(f,n,t,X,Y,r,rot=rot,post=gari)
# ---------- 5. перестрелка и очередь
EK=[('us',560,985,116),('br',330,965,104),('au',800,1010,110),('in',115,1000,98)];KO=[('fr',1400,985,102),('it',1605,965,100),('jp',1180,1010,102),('gb',1810,1005,98)]
OCH=['us','br','in','au','jp','it','fr','gb'];PO=lambda i:(330+i*165,985);GB=49.3
def s5(t):
    tx,ty=tryas(t,(37.3,30),(38.7,30),(GB,80));z=1.04;f=zf(STO,z,960-tx,540-ty)
    f=polF(f,t,1500,790,200,270,.1);f=ten(f,430,790,480,.7);f=spr(f,'jeep',430,790,185,90)
    stop=40.3;sho=t<stop;ln=lambda i:ss(t,43.7+i*.14,44.7+i*.14)
    if t>=37.3: f=vzryv(f,1240,640,t,37.3,230,sd=1)
    if t>=38.7: f=vzryv(f,780,650,t,38.7,230,sd=2)
    D={}
    def one(f,n,x,y,r,side,i):
        k=ln(OCH.index(n));X,Y=PO(OCH.index(n));dead=side<0 and n=='gb'
        jx=26*s_(t*2.1+i*1.7)*(1 if sho else 0);duck=max(0,s_(t*3.3+i*2.1))*(1 if sho else 0);x=mx(x+jx,X,k);y=mx(y,Y,k);r=mx(r,104,k);h=abs(s_((t-43.7)*9+i))*.3*r if 0<k<1 else 0
        g=A(ZLO if side<0 else HA if n in('us','au') else WOW if n=='br' else CALM,yaw=.45*side,px=.6*side)
        if not sho: g=A(SUS if t<43.7 else CALM,yaw=mx(.1 if x<960 else -.1,.35,ss(t,43.7,44.5)),px=.6 if x<960 else -.6);g=blink(g,t,i*.13)
        if t>45: g=blink(A(CALM,yaw=.35,px=.6),t,i*.13)
        if t>=GB: return f
        f=ten(f,x,y,r);hz=[]
        gr_=(t-45.5)/.42-OCH.index(n)
        if 0<=gr_<1.15: g=A(SMI,yaw=.35 if gr_>.4 else -.1,px=.7 if gr_>.4 else 0,py=.4)
        if n=='gb' and gr_>=.9: g=A(CALM,yaw=.35,px=.7,py=.2)
        if n=='fr' and 38.05<=t<43.7:
            u=ss(t,38.05,38.45);f=luzha(f,x+20,y+4,100*ss(t,38.4,39.6))
            with policaj(n): f=trup(f,n,t,x+60*u,y,r,rot=1.35*u,h=90*math.sin(math.pi*u))
            return bryzgi(f,x,y-r,t,38.05,1.2,30)
        cx=policaj(n) if side<0 else None
        if cx: cx.__enter__()
        f=B(f,n,g,t+i,x,y,r,h=h,sq=.22*duck,rot=.05*s_(t*5+i),S=ST(t+i,1.),**(RIC if side<0 else RIM))
        if cx: cx.__exit__()
        if t<43.9:
            low=ss(t,stop,stop+.4);fire=sho and stre(t,i*1.9,10) and duck<.6
            f,q=stvol(f,{'us':'minigan','br':'pistol','au':'avtomat','in':'pistol'}.get(n,('avtomat','pistol')[i%2]),x+side*r*.72,y-r*(.62-.2*duck)+low*r*.25,r*(1.6 if n!='us' else 1.7)*(1.25 if i%2 and n!='us' and side<0 or n in('br','in') else 1),-.7*low+.05*s_(t*9+i),side,fire,t,i,.0042*r)
            if fire: f=tras(f,och(t+i*.1,*q,960+side*900,820,i*.37,4.2,1,150),6)
        return f
    for n,x,y,r,s,i in sorted([(*q,1,i) for i,q in enumerate(EK)]+[(*q,-1,i+4) for i,q in enumerate(KO)],key=lambda q:q[2]): f=one(f,n,x,y,r,s,i)
    if sho:
        for i in range(5): k=int(t*7+i*.4)/7;f=iskry(f,960+850*s_(k*(13+i)),760+90*s_(k*(7+i)),t,k-i*.05,12,.6)
    # Германия спокойно идёт сквозь пули
    gx=mx(960,960,0);gy=mx(812,1010,ss(t,38.9,42.5));gr=mx(74,150,ss(t,38.9,42.5));G=PO(8);w=ss(t,44.2,45.2)
    if t>38.8:
        x,y,r=mx(gx,G[0]+30,w),mx(gy,G[1],w),mx(gr,125,w);g=blink(tk(A(SUS,U=.15,D=.17,bt=0,yaw=.05),78,t,0,.26),t,.2)
        if 45.2<t<48.9: g=blink(A(CALM,yaw=-.35,px=-.6),t)
        if 48.9<=t<GB: g=A(CALM,yaw=0,py=.8,px=-.1,U=.24,D=.22)
        if t<GB+.0:
            f=ten(f,x,y,r);f=B(f,'de',g,t,x,y,r,h=abs(s_(t*7))*.06*r*(t<42.4 or 0<w<1),rot=.03*s_(t*7),S=ST(t,.4),**RIC)
            if t>48.85: f=spr(f,'granata',x-10,y-r*.42,300,90);f=ruki(f,[(x-78,y-r*.3,.62,-.2,-1),(x+58,y-r*.3,.62,.2,1)])
    if 45.4<t<48.9:                                                  # граната идёт по очереди
        q=(t-45.5)/.42;i=int(max(0,min(7.99,q)));u=max(0,q)-i;X=PO(i)[0]+20+(165*ss(u,.55,1) if q>0 else 0);Y=985-62-46*math.sin(math.pi*ss(u,.55,1));f=spr(f,'granata',X,Y,300,90,an=.15*s_(t*9));f=ruki(f,[(X-44,Y+18,.5,-.1,-1)] if u<.7 else [(X+40,Y+16,.5,.1,1)])
    if t>=GB:                                                        # все лежат
        u=t-GB
        for i,n in enumerate(OCH):
            a=ss(u,0,.55+.05*i);X=PO(i)[0]+BR_[i][0]*140*a;Y=PO(i)[1]+BR_[i][1]*34-900*a*(1-a)*(.6+.3*abs(BR_[i][2]));f=ten(f,X,PO(i)[1]+BR_[i][1]*34,95);f=trup_(f,n,t,X,Y,98,BR_[i][2]*1.5+(1-a)*9*(1 if i%2 else -1));f=dym(f,X,Y-110,t,GB+1.1+i*.12,3,.3,(.35,.3,.38))
        x,y=G[0]+30,G[1];g=blink(A(CALM,U=.24,D=.22),t*2.2,.2) if t<51.2 else blink(A(SUS,yaw=-.3,px=-.7),t);f=ten(f,x,y,125);f=B(f,'de',g,t,x,y,125,S=ST(t,.3),post=lambda c,X,Y,R:gari(c,X,Y,R,1.1),**RIC)
        f=vzryv(f,x-60,y-60,t,GB,560,sd=1);f=FL(f,max(0,1-u/.18)*.9)
    if t<43.6:                                                       # камера гуляет по перестрелке
        zz=1.34-.30*ss(t,42.6,43.6);cx=mx(520,1400,ss(t,36.7,37.3));cx=mx(cx,1500,ss(t,37.8,38.0));cx=mx(cx,960,ss(t,38.7,39.3));f=nz_(f,zz,cx,860)
    return f
# ---------- 6. угнанный танк
def s6(t):
    if t<57.0:                                                       # сбоку давит полицию
        x=mx(-700,1000,ss(t,52.2,54.6))+90*(t-54.6)*(t>54.6);tx,ty=tryas(t,(53.45,40),(54.15,40),(55.2,60));f=zf(STO,1.04,960-tx,540-ty);y=1000;p=205
        for X,a,k in((800,53.45,0),(1510,54.15,1)):
            s=ss(t,a-.12,a+.12);f=ten(f,X,y-40,320,.7)
            if s<.5: f=polF(f,t,X,y-40,140,270,k*.3)
            else: im,cx,cy,pp=SP('police',270,0,0);q=cv2.resize(im,None,fx=140/pp*1.12,fy=140/pp*.34,interpolation=cv2.INTER_AREA);f=lay(f,q*255*np.array([1/1,1,1,1]),X,y-40-q.shape[0]/2) if 0 else sq_(f,q,X,y-40)
            f=iskry(f,X,y-120,t,a,60);f=dym(f,X,y-90,t,a,10,1.1,(.5,.45,.55))
        up=sum(math.sin(math.pi*min(1,max(0,(t-a+.15)/.8))) for a in(53.45,54.15));pi=0
        sh_=55.2;rc=math.exp(-(t-sh_)*6)*(t>=sh_);X=x-40*rc;Y=y+6-46*up+3*s_(t*40);f=ten(f,X,y+4,720,.8)
        def on_(X_,Z,k=1): return X+X_*p,Y-Z*p
        for n,g,X_,Z,r in(('in',A(HA,yaw=.3,px=.6),-2.75,1.55,84),('br',A(WOW,yaw=.3,px=.5,cl=.2+.15*abs(s_(t*9))),-1.85,1.72,94)): f=B(f,n,g,t,*on_(X_,Z),r,h=abs(s_(t*9+X_))*12,S=ST(t,1.3),**RIC)
        f=B(f,'us',tk(A(HA,yaw=.35,px=.6),132,t,.03,.4),t,*on_(-.22,2.52),108,rot=.05*s_(t*7),S=ST(t,1.2),**RIM);f=B(f,'au',A(GRIN,mw=.36,yaw=.2),t,*on_(-1.15,2.38),100,h=abs(s_(t*8))*14,S=ST(t+.4,1.3),**RIC)
        f=spr(f,'tank',X,Y,p,90,0,0,-.05*up*(1 if s_(t*4)>0 else -1)*.6)
        if t>=sh_: gx,gy=on_(3.95,1.72);f=vspyh(f,gx,gy,-.02,300*max(.01,1-(t-sh_)/.25),t) if t<sh_+.25 else f;f=dym(f,gx+60,gy,t,sh_,14,1.3,(.9,.85,.95));f=vzryv(f,1880,760,t,sh_+.12,420,sd=3)
        return f
    tx,ty=tryas(t,(60.2,60));q=ss(t,57.0,59.6);p=mx(120,250,q)
    f=zf(UL(.3),1.05,960-tx,560-ty);x,y=960+14*s_(t*30)*(t<59.6),mx(700,1000,q)+3*s_(t*41);f=ten(f,x,y,p*2.0,.85)
    f=B(f,'us',A(HA,yaw=0,cl=.12+.1*abs(s_(t*8))),t,x-.62*p,y-2.30*p,.50*p,S=ST(t,1.2),**RIM);f=B(f,'br',tk(A(SHY,U=.25,D=.22),57,t,0,.3),t,x+1.02*p,y-1.95*p,.46*p,S=ST(t,1.2),**RIM)
    f=spr(f,'tank',x,y,p,0)
    if t>=60.2:
        u=t-60.2;f=vspyh(f,x,y-1.7*p,1.5,500,t) if u<.12 else f;f=FL(f,max(0,1-u/.25));f=vzryv(f,960,620,t,60.2,760,0,sd=1) if u<.5 else f
        if u>.3: g=f.mean(2,keepdims=True)*np.array([.62,.60,.66]);k=ss(u,.3,.5);f=f*(1-k)+g*k;f=wasted(f,ss(u,.35,.55))
    return f
def nz_(f,z,cx,cy): return zf(f,z,min(W-960/z,max(960/z,cx)),min(H-540/z,max(540/z,cy))) if z>1.003 else f
def sq_(f,q,x,y):
    h,w=q.shape[:2];x0,y0=int(x-w/2),int(y-h);a,b=max(0,-x0),min(w,W-x0)
    if b>a: r=f[y0:y0+h,x0+a:x0+b];r*=1-q[:,a:b,3:];r+=q[:,a:b,:3]*255
    return f
def wasted(f,k):
    f[430:650]*=1-.6*k
    def fn(c): c.translate(960,540);c.scale(1+.25*(1-k),1+.25*(1-k));c.push_group();nadpis(c,'WASTED',0,66,190,(.93,.10,.16),(.05,.0,.02),.10);c.pop_group_to_source();c.paint_with_alpha(k)
    return ov(f,fn)
CAM={0:[(0,1,960,540),(2.2,1,960,540),(2.6,1.42,840,640),(4.0,1.46,840,640),(4.3,1.6,1260,480),(5.25,1.62,1270,480),(5.6,1,960,540),(7.4,1,960,540),(7.75,1.5,960,600),(9.4,1.56,960,600)],
 1:[(9.4,1.75,1080,740),(11.3,1.75,1080,740),(11.75,1,960,540),(14.25,1,960,540),(14.6,1.75,1080,740),(15.9,1.75,1080,740),(16.35,1.8,420,800),(18.4,1.9,420,800)],
 3:[(26,1,960,540),(26.6,1.05,960,560),(26.95,1.62,1230,720),(28.5,1.62,1230,720),(28.85,1.72,1290,730),(30.4,1.75,1290,730),(30.8,1,960,540),(36,1,960,540)],
 4:[(45.2,1,960,540),(45.6,1.55,620,800),(48.4,1.55,1258,800),(48.75,1.6,1320,800),(49.05,1.95,1430,820),(49.29,2.0,1430,820),(49.3,1,960,540),(50.7,1,960,540),(51.2,1.6,1320,800),(52.2,1.65,1320,800)],
 5:[(52.2,1,960,540),(54.5,1,960,540),(54.8,1.12,960,600),(55.1,1,960,540),(57,1,960,540)]}
def kam(f,i,t):
    K=CAM.get(i)
    if not K or t<K[0][0] or t>K[-1][0]: return f
    a=max(k for k in K if k[0]<=t);n=[k for k in K if k[0]>t]
    if not n: return f if a[1]<=1 else nz_(f,*a[1:])
    n=n[0];u=ss(t,a[0],n[0]);return nz_(f,*[mx(a[j],n[j],u) for j in(1,2,3)])
ZV=[(0,2),(6.0,3),(16.2,4)]
K_=lambda t,q:float(np.interp(t,*zip(*q)))                                   # счётчики по общему времени монтажа: куски b1 перемежаются с gm2
def hud_(f,t):
    if t>60.2: return f
    a,n=[q for q in ZV if q[0]<=t][-1];return tablo(f,t,n,a if a else -9,int(K_(t,[(0,500000),(18.4,567000),(18.401,641000),(26,669000),(26.001,724000),(36,760000),(62,850000)])),K_(t,[(0,121000),(18.4,520000),(18.401,960000),(26,1120000),(26.001,1450000),(36,1660000),(62,1900000)]),0,1.)
SC=[s1,s2,s3,s4,s5,s6]
def frame(t):
    i=max(k for k in range(6) if t>=C[k]);f=kam(SC[i](t),i,t);f=hud_(bloom(np.clip(f,0,400),.38,185),t);return np.clip(f,0,255).astype(np.uint8)
if len(ARZ)>1 and ARZ[0].endswith('b1.py'):
    cv2.setNumThreads(1)
    if ARZ[1]=='s':
        T_=[float(q) for q in ARZ[3:]];o=[cv2.resize(frame(t),(640,360),interpolation=cv2.INTER_AREA) for t in T_]
        o+= [np.zeros((360,640,3),np.uint8)]*(-len(o)%3);Image.fromarray(np.vstack([np.hstack(o[i:i+3]) for i in range(0,len(o),3)])).save(ARZ[2],quality=88)
    elif ARZ[1]=='k': Image.fromarray(frame(float(ARZ[3]))).save(ARZ[2],quality=92)
    else:
        os.makedirs(ARZ[4],exist_ok=True)
        for n in range(int(ARZ[2]),int(ARZ[3])): cv2.imwrite('%s/%04d.jpg'%(ARZ[4],n),frame(n/30)[...,::-1],[1,95])
