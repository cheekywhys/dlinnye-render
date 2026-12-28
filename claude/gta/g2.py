# g2.py — выход из тупика, автомойка, WASTED, больница
from gl3 import *
R=plan([('tup',[.35,14,.25,1.0,.25,15,1.7]),('m1',[.45,16,.25]),('m2',[.2,17,.55]),('m3',[.15,18,.2,19,.5]),('v1',[1.0,20,.25,21,.45]),('de1',[.45,22,.35]),('v2',[.1,23,.15]),('de2',[.1,24,.3]),('v3',[.1,25,1.9]),
 ('u1',[.3,26,.15,27,.1,28,.05]),('kr',[1.7]),('au',[.2,29,.45]),('was',[2.6]),('b1',[.7,30,.3]),('b2',[.1,31,.25,32,.35]),('b3',[.3,33,.5]),('b4',[.15,34,.2]),('b5',[.35,35,.55]),('b6',[.1,36,2.0]),('b7',[.55,37,1.0])])
S_={n:(a,b) for n,a,b in R};UD=AT[15]-1.25                               # удар в стену
KIRP=np.random.default_rng(6).uniform(0,1,(40,6))
def tup(t,a,b):
    u=t-a;fl=ss(t,UD-.34,UD);out=ss(t,end(15)+.25,b);dx,dy=udar(t,UD,26,5);f=TUP[1]*.86+0;f=zf(f,1.08,960+dx,520+dy);X,Y=960+dx,415+dy
    if t>=UD:                                                        # пролом: шар в шляпе
        r=78;f=ov(f,lambda c:(c.new_path(),c.arc(X,Y,r+16,0,7),c.set_source_rgb(.10,.03,.05),c.fill(),c.rectangle(X-r*.62,Y-r*1.85,r*1.24,r),c.fill(),c.rectangle(X-r*1.35,Y-r*1.15,r*2.7,r*.36),c.fill(),c.arc(X,Y,r,0,7),c.set_source(lin(0,Y-140,0,Y+80,[(0,'#5a1f8a'),(.6,'#ff4f9a'),(1,'#ffb35a')])),c.fill(),c.rectangle(X-r*.52,Y-r*1.72,r*1.04,r),c.fill(),c.rectangle(X-r*1.22,Y-r*1.05,r*2.44,r*.22),c.fill()));
        f=gl(f,lambda c:(c.arc(X,Y,r,0,7),c.set_source_rgb(1,.5,.7),c.fill()),50,.8)
        if t<end(15)+.35: f=B(f,'au',tk(A(SMI,U=.20,mw=.28),15,t,.05,.42),t,X,Y+70,62,rim=(255,170,120))
    if UD-.34<t<UD: q=(t-UD+.34)/.34;f=B(f,'au',A(CALM,by=-.2,bt=.2,U=.12),t,mx(640,X,q),mx(640,Y+70,q)-130*s_(math.pi*q),mx(118,64,q),rot=-7*q,**RIC)
    k=mx(.78,.20,out**1.4);T_=T(mx(960,X,out),mx(1010,Y+115,out)-60*s_(math.pi*out),k,.05*s_(t*30)*out);us=tk(A(WORRY,U=.23,yaw=-.45 if t<UD else .1,px=-.8 if t<UD else .2),14,t,.03,.36)
    if t>UD+.05: us=A(WIDE,cl=.16) if t<end(15) else A(HA)
    if t<UD-.34 or t>end(15)+.35: au=A(SMI,yaw=-.2)
    else: au=None
    if au is None: T0=T(-3000,0,.1);
    f=krew_bez(f,t,T_,us,A(SCARE,yaw=.2,px=.4,cl=.3) if t>UD else A(WORRY,px=.6*s_(t*4)),au,A(WORRY,yaw=-.2),out)
    d=t-UD
    if d>0:
        def bl(c):
            for q in KIRP:
                z=1/max(.15,1-(.4+1.2*q[0])*d);x=X+(q[1]-.5)*700*d*z;y=Y+((q[2]-.6)*620*d+900*d*d)*z
                if z<6 and y<H+80: c.save();c.translate(x,y);c.rotate(q[3]*6+d*9*(q[4]-.5));c.rectangle(-22*z,-10*z,44*z,20*z);fs(c,('#a8443a','#7c2c2c','#c4604a')[int(q[5]*3)],4*z**.5);c.restore()
        f=ov(f,bl);f=dym(f,X,Y+60,t,UD,14,1.7,(.85,.70,.72),1.3);f=FL(f,max(0,1-d/.10)*.6)
    f=dym(f,X,Y+100,t,b-.5,10,1.4);z=ss(t,UD+.1,UD+.5)*(1-ss(t,end(15)+.1,end(15)+.45));return migalka(cam(f,1+.55*z,960,mx(540,430,z)),t,.10)
def krew_bez(f,t,T_,us,br,au,inn,out):                                # экипаж, Австралии может не быть
    if au is None:
        s0=g1.B
        g1.B=lambda f_,n,*a,**k:f_ if n=='au' else s0(f_,n,*a,**k)
        f=krew(f,t,T_,us,br,A(SMI),inn,fon=1,low=.001,sp=.4);g1.B=s0;return f
    return krew(f,t,T_,us,br,au,inn,fon=1,low=.001,sp=.4)
def fon_m(t,z=1.12,y=560): u=(t*.35)%1;return zf(M('moyka',1.15),z+.10*s_(t*.5),960+8*nz(t,1),y)
def pokr(f,t,k=1.):                                                  # щётки спереди и летящая пена
    f=ov(f,lambda c:(shch(c,-70+330*max(0,s_(t*1.15))*k,250,t),shch(c,W+70-330*max(0,s_(t*1.15+1.6))*k,250,t+3,('#38b8ff','#a8e4ff'))));R_=np.random.default_rng(9).uniform(0,1,(34,5))
    def br(c):
        for q in R_: z=(t*(.5+.6*q[0])+q[1])%1;x=960+(q[2]-.5)*2300*(.3+z);y=300+(q[3]-.4)*1200*(.3+z);r=(10+34*q[4])*(.4+z);pena(c,[(x,y,r)],t,.95)
    return puzyri(ov(f,br),t,18)
def ekip_pena(f,t,T_,us,br,au,inn,k=1.,**kw):
    po=dict(us=lambda c,a_,b_,r:boroda(c,a_,b_,r,t),br=lambda c,a_,b_,r:boroda(c,a_,b_,r,t,0,1,2));f=krew(f,t,T_,us,br,au,inn,post=po if k else None,sp=.35,**kw)
    if k:
        P=[]
        for i in range(26): x,y=T_.p(-590+i*47,-250+40*s_(i*1.7)+(-90 if 3<i<22 else 0));P.append((x,y,(34+16*s_(i*2.3))*T_.k*1.25))
        f=ov(f,lambda c:pena(c,P,t));P2=[(*T_.p(x,y),r*T_.k*1.2) for x,y,r in((-400,-640,70),(-440,-590,50),(-360,-610,55),(420,-700,66),(470,-650,48),(380,-660,50))];f=ov(f,lambda c:pena(c,P2,t))
    return f
def m1(t,a,b):
    CV['car']=0;u=t-a;f=fon_m(t);T_=T(960+14*s_(t*2),1045+4*s_(t*9),mx(.62,.86,ss(u,0,.8)),.02*s_(t*2.3));us=tk(A(HA,yaw=.12*s_(t),px=.2),16,t,.03,.38);f=krew(f,t,T_,us,A(WORRY,px=s_(t*2),py=-.4),A(GRIN,yaw=-.2,py=-.5),A(CALM,yaw=-.3,py=-.3),sp=.35);return pokr(f,t,.55)
def m2(t,a,b):                                                      # большая кнопка
    f=razmyt(fon_m(t,1.5),5);T0=end(17)-.30;on_=t>T0
    def pan(c):
        rr(c,820,170,880,720,40);fs(c,lin(820,170,1700,890,[(0,'#4a5080'),(1,'#171a30')]),14)
        for i,(tx,cl) in enumerate((('BASIC','#5a6488'),('NORMAL','#5a6488'),('PREMIUM','#ff3f9e'))):
            y=230+i*215;p=10 if i==2 and on_ else 0;rr(c,890,y+16,740,166,30);fs(c,'#0b0a18',0);rr(c,890,y+p,740,166,30);fs(c,lin(0,y,0,y+166,[(0,'#ff9ad0' if i==2 else '#8a94b8'),(.4,cl),(1,'#a0145a' if i==2 else '#38405c')]),10);nadpis(c,tx,1230,y+118+p,96);[cvetok(c,x_,y+84+p,40,t) for x_ in(955,1566)] if i==2 else None
    f=ov(f,pan);
    if on_: f=gl(f,lambda c:(rr(c,890,670,740,166,30),c.set_source_rgb(1,.3,.7),c.fill()),60,.7+.3*s_(t*16))
    f=B(f,'in',tk(A(GRIN,yaw=.35,px=.5,U=.23,mw=.30),17,t,.04,.40),t,480,1010,280,rot=.03*s_(t*5),S=ST(t,1.),**RIC);b_=np.zeros((H,W,4),np.float32);q=ss(t,T0-.25,T0)*(1-.35*ss(t,T0+.05,T0+.25));b_=put(b_,KU,mx(700,1010,q),mx(900,790,q),1.15,-.5);f=comp(f,b_,.45,10);return ov(puzyri(f,t,16),lambda c:shch(c,mx(W+300,W-120,ss(t,T0,b)),230,t,('#38b8ff','#a8e4ff')))
def m3(t,a,b):
    f=fon_m(t);z=1.10+.06*ss(t,a,b);foc=ss(t,end(18),end(18)+.25);T_=T(mx(820,1150,foc),1230,z,.015*s_(t*3));br=tk(A(SCARE,lid=0,U=.05,D=.03,by=-.30,bt=-.2,cl=.3,mw=.26,yaw=.1*s_(t*9)),18,t,.05,.46)
    if t>end(18): br=A(SCARE,U=.06,D=.03,cl=.10+.1*abs(s_(t*12)),mw=.16)
    au=tk(A(LAUGH,yaw=.05,mw=.28),19,t,.03,.36);f=ekip_pena(f,t,T_,A(HA,yaw=-.1),br,au,A(GRIN,yaw=-.3),bag_=0,au_c=foc);return pokr(f,t,.35)
def vy(t,z=1.05,cx=960,cy=540): return zf(M('vyezd',1.2),z,cx,cy)
def v1(t,a,b):
    CV['car']=1.;u=t-a;q=ss(u,.0,.85);f=vy(t,mx(1.0,1.10,ss(u,0,3)));k=mx(.30,.86,q);T_=T(960+10*s_(t*1.7),mx(735,1045,q)-14*math.exp(-max(0,u-.85)*5)*s_(max(0,u-.85)*20),k,0);lo=ss(u,.95,1.15)
    br=tk(A(WIDE,U=.27,D=.22,py=.55,px=-.1,cl=.10,mw=.18),20,t,.06,.44);us=tk(A(CALM,U=.18,by=-.24,bt=.06,yaw=.32*ss(t,AT[21]-.2,AT[21]),px=.6*ss(t,AT[21]-.2,AT[21]),mw=.22),21,t,.03,.36)
    if t<AT[20]: us=A(HA)
    if t>AT[20]: us=A(us,py=0) if t>AT[21]-.2 else A(WIDE,py=.6,cl=.04,mw=.12)
    f=krew(f,t,T_,us,br,A(GRIN,py=.4,mw=.3),A(GRIN,yaw=-.3,by=-.45),sp=.3);f=g1.ov(f,on(T_,cvety,t));f=ov(f,lambda c:pena(c,[(*T_.p(x,y),r*k) for x,y,r in((-590,-60,60),(-540,-40,44),(600,-50,56),(-430,-660,40))],t))
    if .85<u<2.2: f=blesk(f,T_,t,a+.85)
    return puzyri(f,t,22)
def blesk(f,T_,t,t0):
    def fn(c):
        for i,(x,y) in enumerate(((-420,-330),(300,-240),(-120,-190),(520,-120),(40,-420))):
            q=(t-t0-i*.16)/.5
            if 0<q<1:
                X,Y=T_.p(x,y);r=70*s_(math.pi*q);c.save();c.translate(X,Y);c.rotate(q*1.2)
                for a_ in range(4): c.save();c.rotate(a_*1.571);c.move_to(0,-r);c.line_to(r*.14,-r*.14);c.line_to(0,0);c.line_to(-r*.14,-r*.14);c.close_path();c.set_source_rgb(1,1,1);c.fill();c.restore()
                c.restore()
    return gl(ov(f,fn),fn,18,1.)
def germ(f,t,x,y,r,g,n,**k): return B(f,'de',blink(tk(g,n,t,.02,.30),t,.3),t,x,y,r,rot=.018*s_(t*3),S=ST(t,.3),rim=(255,120,170),rk=.7,**k)
DEG=A(CALM,U=.155,D=.15,by=-.25,bt=.05,mc=-.06,mw=.18)
def fon_de(t,a): f=razmyt(zf(UL(0.,ph=22),1.2,960,470),3);CV['cop']=0;return cop(cop(f,t,420,850,.8,wob=0),t+.2,1540,850,.8,wob=0)
def de1(t,a,b):
    u=t-a;f=fon_de(t,a);y=mx(1500,1005,1-(1-min(1,u/.30))**3);f=germ(f,t,960,y,300,A(DEG,py=.3*(t<AT[22]+DL[22]*.45)),22);w=.12*s_(t*7);f=ov(f,on(T(1335,y-250,1.5,w),polot,t));b_=np.zeros((H,W,4),np.float32);b_=put(b_,KU,1335,y-268,1.1,w);b_=put(b_,KU,600,y-150,1.05,-.2);f=comp(f,b_,.4,8);return cam(f,mx(1,1.06,ss(u,0,2.5)),960,560)
def v2(t,a,b):
    CV['car']=1.;f=vy(t,1.12);T_=T(860,1230,1.12,0);br=tk(A(SCARE,U=.30,D=.28,yaw=.05,mw=.27),23,t,.07,.46);f=krew(f,t,T_,A(SCARE,cl=.14,mw=.17),br,A(WIDE,cl=.06),A(SCARE,cl=.2,yaw=-.2),sp=.3,hop=.5*abs(s_(t*12)));f=g1.ov(f,on(T_,cvety,t));return migalka(f,t,.08)
def de2(t,a,b):
    f=fon_de(t,a);f=germ(f,t,960,1010,300,A(DEG,by=-.22,bt=.10,mc=-.10),24);f=ov(f,on(T(1370,640,1.25,-.08+.03*s_(t*4)),lambda c:(rr(c,-150,-110,300,220,18),fs(c,'#fffdf0',9),nadpis(c,'WASH',0,-22,72,(.25,.45,.9),(1,1,1),.05),nadpis(c,'$12',0,78,96,(.9,.12,.25),(1,1,1),.05))));b_=np.zeros((H,W,4),np.float32);b_=put(b_,KU,1300,800,1.1,.2);f=comp(f,b_,.4,8);return f
def v3(t,a,b):                                                      # задний ход; полиция следом — и тоже розовая
    CV['car']=1.;f=vy(t,1.05);g0=end(25)-.25;q=ss(t,g0,g0+.65);k=mx(.86,.28,q);T_=T(960+30*s_(t*9)*q,mx(1045,735,q),k,.02*s_(t*25)*q)
    if q<1: f=krew(f,t,T_,tk(A(SCARE,yaw=-.3,px=-.5,mw=.24),25,t,.06,.46),A(SCARE),A(LAUGH),A(SCARE,yaw=-.3),sp=.3,st=.6*s_(t*9));f=g1.ov(f,on(T_,cvety,t))
    f=dym(f,*T_.p(0,0),t,g0,12,1.6)
    for i,(x,dl) in enumerate(((900,.55),(1040,.95))):                 # въехали тёмные
        e=ss(t,g0+dl-.5,g0+dl)
        if 0<e<1: CV['cop']=0;f=cop(f,t+i,mx([200,1720][i],x,e),mx(1130,735,e),mx(1.3,.36,e))
    for i,x in enumerate((640,1290)):                                  # выехали розовые
        e=ss(t,g0+1.15+i*.18,g0+1.65+i*.18)
        if e>0: CV['cop']=1.;kk=mx(.34,1.0,e);X,Y=mx(960,x,e),mx(735,1010,e);f=cop(f,t+i*.3,X,Y,kk);CV['cop']=0;f=ov(f,on(T(X,Y,kk),lambda c:[cvetok(c,p,q_,r) for p,q_,r in((-184,-150,20),(186,-150,20),(-150,-240,16),(150,-240,16),(0,-90,17))]))
    CV['cop']=0;return puzyri(f,t,24)
# ---------- глава 3
UG_=None
def u1(t,a,b):
    CV['car']=1.;dx,dy=sh(t,.8);T_=T(960+dx+30*s_(t*1.3),1062+dy,.90,-.03+.03*s_(t*1.3));f=zf(UL(t+.2),1.08,960+dx*2,520+dy*2);CV['cop']=1.;f=cop(f,t,560,660,.32);f=cop(f,t+.3,1380,670,.34);CV['cop']=0
    us=tk(tk(A(HA,yaw=.1*s_(t*2),mw=.32),26,t,.03,.42),28,t,.06,.42);z=AT[28]+DL[28]*.45;inn=tk(A(SCARE if t>AT[27]-.1 else GRIN,yaw=-.2),27,t,.05,.46)
    if t>z: us=A(SCARE,U=.31,D=.29,cl=.48,mw=.28);
    hp=1.2*s_(math.pi*min(1,(t-z)/.4)) if t>z else 0;st=udar(t,z,40,5) if t>z else(0,0);T_.y+=st[1];T_.an+=.0009*st[0]
    vy_=max(0,t-z)
    s0=g1.B
    if t>z:                                                         # США вылетает в камеру
        def B2(f_,n,g_,t_,x,y,r,**k):
            if n!='us': return s0(f_,n,g_,t_,x,y,r,**k)
            return f_
        g1.B=B2
    f=krew(f,t,T_,us,A(SCARE,cl=.44) if t>AT[27] else A(WORRY),A(GRIN) if t<z else A(WIDE,py=-.6,cl=.08),inn,hop=hp*.6);g1.B=s0;f=g1.ov(f,on(T_,cvety,t))
    if AT[27]-.1<t<z:                                               # лежачий полицейский приезжает из-под камеры
        q=ss(t,z-.45,z);
        if q>0: K=mx(3.2,1.05,q);Y=mx(1500,1075,q);f=ov(f,on(T(960,Y,K),lambda c:[(c.rectangle(-700+i*100,-46,100,60),fs(c,'#ffc21a' if i%2 else '#17131f',7)) for i in range(14)]))
    if t>z:
        q=vy_/.75;x,y=T_.p(-206,-392);r=186*.9*(1+2.1*q*q);f=B(f,'us',us,t,x+260*q,y-520*q+240*q*q+r-167,r,rot=2.2*q,S=ST(t,3.),capj=.35*min(1,q*2),**RIM);f=iskry(f,*T_.p(0,-20),t,z,60)
    return linii(f,t,960,500,30,.22)
def kr(t,a,b):                                                      # полёт над городом
    q=(t-a)/(b-a);f=zf(M('krysha',1.1),mx(1.25,1.05,q),mx(860,1060,q),mx(500,600,q),mx(-4,4,q));x=mx(-160,1500,q);y=760-620*math.sin(math.pi*min(1,q*.86+.10));r=mx(235,46,q**.7)
    def sl(c):
        for i in range(9): u=max(0,q-.012*i*1.6);X=mx(-160,1500,u);Y=760-620*math.sin(math.pi*min(1,u*.86+.10));c.arc(X,Y+math.sin(i)*8,mx(150,26,u**.7)*(1-i*.07),0,7);c.set_source_rgba(1,1,1,.10);c.fill()
    f=ov(f,sl);f=B(f,'us',A(SCARE,U=.31,D=.29,cl=.50,mw=.28),t,x,y+r,r,rot=9*q,S=ST(t,3.),capj=.15,**RIM);return linii(f,t,960,540,26,.20)
def au(t,a,b):                                                      # судьи: 9.8
    CV['car']=1.;f=zf(UL(0.,ph=30),1.12,960,480);T_=T(960,1290,1.18,0);T_.y+=0;s0=g1.B;g1.B=lambda f_,n,*p,**k:f_ if n=='us' else s0(f_,n,*p,**k)
    g=tk(A(SMI,py=-.55,px=.5,U=.21,mw=.24),29,t,.03,.34);f=krew(f,t,T_,HA,A(WIDE,py=-.6,px=.4,cl=.18,mw=.18),g,A(WIDE,py=-.6,px=.4,cl=.10,mw=.16),sp=.0,au_c=1.,raz=70,ind=(70,190,.92),low=.001);g1.B=s0;f=g1.ov(f,on(T_,cvety,t))
    q=ss(t,AT[29]-.1,AT[29]+.12)
    for i,(x,y,tx) in enumerate(((560,330,'9.8'),(1500,470,'9.5'))):
        e=ss(t,AT[29]+i*.35,AT[29]+.2+i*.35)
        if e>0: Y=mx(y+700,y,e);f=ov(f,on(T(x,Y,1.,-.06+.12*i),lambda c:(rr(c,-12,80,24,330,8),fs(c,'#e8dcc8',7),rr(c,-120,-95,240,190,22),fs(c,'#ffffff',10),nadpis(c,tx,0,52,140,(.92,.12,.28),(1,1,1),.04))));b_=np.zeros((H,W,4),np.float32);b_=put(b_,KU,x,Y+190,.95,0);f=comp(f,b_,.4,8)
    return f
def was(t,a,b):                                                     # серый кадр
    u=t-a;f=zf(M('krysha',1.1),1.05+.05*min(1,u/.5)+.03*u,1060,600);X,Y=1500,640
    if u<.35: q=u/.35;f=B(f,'us',A(SCARE),t,mx(1400,X,q),mx(300,Y,q),40,rot=8*q)
    f=dym(f,X,Y,t,a+.35,14,1.2,(.95,.9,.85),1.4);dx,dy=udar(t,a+.35,22,5);f=zf(f,1.02,960+dx,540+dy);k=ss(u,.40,.75);g=f.mean(2,keepdims=True)*np.array([.86,.86,.92],np.float32)*.62;f=f*(1-k)+g*k
    if u>.6:
        q=ss(u,.6,.85);s=mx(420,250,q)*(1+.012*max(0,u-.85));f=ov(f,lambda c:(c.rectangle(0,430,W,250),c.set_source_rgba(0,0,0,.42*q),c.fill(),nadpis(c,'WASTED',960,645,s,(.86,.10,.12),(.03,.01,.02),.10)))
    return f
def fonb(z=1.05,cx=960,cy=560,n=12): 
    f=M('bolnica',1.45,.92,1.10);f=ov(f,lambda c:tablo_n(c,1269,489,n));return zf(f,z,cx,cy)
RB=dict(rim=(190,250,250),rk=.6,tn=(.98,1.,1.0))
def shB(f,x,y,r): return shad(f,[(x,y,r,r*.16,.45)])
def b1(t,a,b):
    u=t-a;f=fonb(mx(1.0,1.08,ss(u,0,4)),900);f=shB(shB(f,620,985,215),1300,985,215);us=A(DIZ if u<1.6 else WIDE,yaw=.3,px=.6);kt=ss(t,AT[30]+DL[30]*.40,AT[30]+DL[30]*.52)
    f=B(f,'us',us,t,620,985,215,rot=-.04+.05*s_(t*2.6),S=ST(t,.5),post=lambda c,x,y,r:(halat(c,x,y,r),plastyr(c,x,y,r)),**RB)
    g=tk(A(GRIN,yaw=-.28,px=-.5,U=.21,mw=.26) if t<AT[30]+DL[30]*.42 else A(WORRY,yaw=-.28,px=-.5,mw=.22),30,t,.03,.36);f=B(f,'ca',g,t,1300,985-10*abs(s_(t*5)),215,rot=.03*s_(t*4),S=ST(t,.5),**RB)
    if kt>0: f=ov(f,on(T(1010,520,1.2,.03*s_(t*3)),schet,mx(60,mx(60,520,ss(t,end(30)-.6,b)),kt),t));b_=np.zeros((H,W,4),np.float32);b_=put(b_,KU,1070,530,.85,-.3);f=comp(f,b_,.35,8)
    return f
DIZ=globals().get('DIZZY',CALM)
def b2(t,a,b):
    u=t-a;who=ss(t,AT[32]-.12,AT[32]+.08);f=razmyt(fonb(1.5,mx(820,1130,who),620),3);x0=mx(0,-1000,who)
    if who<1:
        us=tk(A(SCARE,U=.29,D=.26,py=.35,mw=.26,yaw=.15),31,t,.06,.46);f=B(f,'us',us,t,820+x0,1060,335,rot=.03*s_(t*16),S=ST(t,.6),post=lambda c,x,y,r:(halat(c,x,y,r),plastyr(c,x,y,r)),capj=.10*abs(s_(t*7)),**RB);f=ov(f,on(T(1420+x0,250,1.5,.05*s_(t*9)),schet,900,t));f=ov(f,lambda c:nadpis(c,'$500,000',1420+x0,700+12*s_(t*9),128,(.92,.1,.2),(1,1,1),.12));b_=np.zeros((H,W,4),np.float32);b_=put(b_,KU,1270+x0,330,1.2,-.3);f=comp(f,b_,.4,8)
    if who>0: g=tk(A(GRIN,U=.20,by=-.44,mw=.26,yaw=-.12),32,t,.02,.32);f=B(f,'ca',g,t,1960+x0,1050,335,rot=.03*s_(t*4),S=ST(t,.5),**RB)
    return f
def b3(t,a,b):                                                      # Бразилия прощается с деньгами
    u=t-a;f=fonb(1.35,600,650);go=ss(t,end(33)-.2,b);f=shB(f,900,1000,270);cr=A(WORRY,U=.17,D=.05,by=-.40,bt=-.25,mw=.24,mc=-.14,yaw=.1);br=tk(cr,33,t,.03,.36);f=B(f,'br',br,t,900,1000,270,rot=.05*s_(t*9),S=ST(t,.5),**RB)
    def slez(c):
        for sg in(-1,1):
            for i in range(7): q=(t*1.5+i/7+sg*.1)%1;x=900+sg*(120+210*q);y=700-120*s_(math.pi*q)+300*q*q;c.new_path();c.arc(x,y,25*(1-q*.45),0,7);c.set_source_rgba(.35,.75,1,.95);c.fill_preserve();c.set_source_rgb(.05,.2,.45);c.set_line_width(4);c.stroke()
    f=ov(f,slez);X,Y=mx(900,1500,go),mx(905,620,go)-120*s_(math.pi*go)
    def pach(c):
        for i in range(5): c.save();c.translate(0,60-i*34);rr(c,-150,-26,300,52,8);fs(c,lin(-150,0,150,0,[(0,'#7fe08a'),(.5,'#d4ffc0'),(1,'#5cc276')]),7,'#0f3a20');c.rectangle(-26,-26,52,52);fs(c,'#ffe7a8',5);c.restore()
    f=ov(f,on(T(X,Y,1.05,.06*s_(t*6)),pach));b_=np.zeros((H,W,4),np.float32);b_=put(b_,KU,X-165,Y+10,1.0,.5);b_=put(b_,KU,X+165,Y+10,1.0,-.5,None,-1);f=comp(f,b_,.4,8)
    e=ss(u,.0,.4);f=B(f,'ca',A(GRIN,yaw=-.3,px=-.6,mw=.24),t,1680,1010,225,rot=-.05,S=ST(t,.4),**RB);return f
def ryad(f,t,x0,y,r,g,st=0.):                                         # банда рядком: Австралия, Индия, Бразилия, США
    for i,(n,dx) in enumerate((('au',-1.95),('in',-.65),('br',.65),('us',1.95))): h=st*26*max(0,s_(t*7+i*1.4));x=x0+dx*r;f=shB(f,x,y,r);f=B(f,n,g[n],t,x,y,r*(1.,.96,.98,1.04)[i],h=h,rot=.05*s_(t*7+i*1.4)*st+.02*s_(t*2+i),S=ST(t+i,.6),post=(lambda c,x,y,r:(halat(c,x,y,r),plastyr(c,x,y,r))) if n=='us' else None,**RB)
    return f
def b4(t,a,b):
    f=fonb(1.18,760,640);p=ss(t,AT[34]+DL[34]*.6,AT[34]+DL[34]*.72);g=dict(au=A(CALM,yaw=.2*p,px=.5*p),br=A(WORRY,px=.7*p,yaw=.2*p),us=A(HA if p<.5 else WIDE,yaw=.25*p,px=.8*p,cl=.08,mw=.18));g['in']=tk(A(SCARE,U=.27,D=.24,px=.8,yaw=.25,mw=.20),34,t,.02,.26);return cam(ryad(f,t,900,1000,205,g),1.03,900,600)
def stul(f,t,g,x,y,r,news=0):                                          # Германия на стуле с талоном
    def st_(c): rr(c,x-r*1.1,y-r*1.7,r*2.2,r*1.5,30);fs(c,lin(0,y-r*1.7,0,y,[(0,'#ff9a4a'),(1,'#c8501a')]),11);rr(c,x-r*1.2,y-14,r*2.4,56,24);fs(c,'#e8742a',11);[(rr(c,x+q*r-12,y+40,24,H-y,6),fs(c,'#9aa4b8',7)) for q in(-.95,.95)]
    f=ov(f,st_);f=B(f,'de',g,t,x,y+4,r,rot=.015*s_(t*2),S=ST(t,.3),**RB);X,Y=x+r*1.15,y-r*.85+4*s_(t*3);f=ov(f,on(T(X,Y,r/260,.08),lambda c:(rr(c,-95,-120,190,210,12),fs(c,'#fffdf0',9),nadpis(c,'47',0,45,130,(.1,.2,.55),(1,1,1),.04))));b_=np.zeros((H,W,4),np.float32);b_=put(b_,KU,X-20,Y+r*.32,r/290,.2);return comp(f,b_,.35,8)
def b5(t,a,b):
    u=t-a;f=fonb(1.42,1180,600);g=blink(tk(A(DEG,yaw=-.05,px=.2*s_(t*1.2),mc=.02),35,t,.02,.28),t,.4);f=stul(f,t,g,900,880,255);return ov(f,lambda c:tablo_n(c,1560,260,12,46) if 0 else None)
def b6(t,a,b):                                                      # крадутся мимо
    u=t-a;go=(t-a)/(b-a);n=12 if u<.3 else min(46,12+int((u-.3)/(b-a-.5)*35));f=fonb(1.0,960,560,n);w=A(WORRY,px=.9,yaw=.35);g=dict(au=A(CALM,px=.9,yaw=.35),br=A(w,mw=.12),us=tk(A(WIDE,yaw=.35,px=.9,cl=.05,mw=.18),36,t,.02,.24));g['in']=w;f=ryad(f,t,mx(480,2350,go**1.25),905,150,g,1.)
    f=stul(f,t,blink(A(DEG,px=.0,py=.5),t,.1),1560,930,165);return f
def b7(t,a,b):
    u=t-a;f=fonb(1.42,1180,600,47);jn=ss(t,AT[37]-.1,AT[37]+.1);gone=t>end(37)+.15;g=tk(A(GRIN,U=.23,mw=.32),37,t,.06,.46) if not gone else A(WIDE,yaw=-.35*s_((t-end(37))*5),px=-.8*s_((t-end(37))*5),cl=.05,mw=.14,U=.22)
    h=70*abs(s_((t-AT[37])*6))*jn if not gone else 0;f=stul(f,t,g,900,880-h,255)
    f=gl(f,lambda c:(rr(c,1000,360,300,130,20),c.set_source_rgb(1,.5,.1),c.fill()),50,.5*(1-ss(u,0,.5)));return f
F={k:globals()[k] for k in S_}
T2=R[-1][2]
def hudf(t):
    m=4931600;m-=12*(t>S_['v3'][0]+.2);k=ss(t,end(33)-.1,S_['b3'][1]);m-=500000*k;live=np.interp(t,[0,15,30,45,60,75,T2],[15300,24800,61200,118400,240900,410300,620000]);return 2,-9,m-(m%1),live
frame=kadr(R,F,hudf)
if __name__=='__main__':
    if len(ARZ)<3: print([(n,round(a,2),round(b,2)) for n,a,b in R])
    glav(frame,T2,0.)
