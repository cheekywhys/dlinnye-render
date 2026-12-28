# sc12.py — сцена 12 «Бомба»
from rez import *
rech(12,{116:4.2,117:18.3,118:21.4,119:28.9,120:31.6,121:35.2,122:40.5})
GOR_=S2.GOR;heli=S2.heli;nebo=S2.nebo;salon=S2.salon;S2.SAL=utka(S2.SAL,1500,722,.24);LS,LR=LI['salon'],LI['rass'];TB=10.0;L0=TB
DYG=300                                                              # город опущен, чтобы было видно небо
def gorod(t,z=1.,cx=960,cy=540,gl=0.,dim=1.,nb=None):
    f=nebo(t) if nb is None else nb;M=np.float32([[1,0,0],[0,1,DYG]]);g=cv2.warpAffine(GOR_,M,(W,H));a=g[...,3:]/255*np.clip((YY-188-DYG-10*np.sin(XX/210))/95,0,1)[...,None];c=g[...,:3]*dim
    if gl>0: d=np.exp(-((XX-960)/900)**2-((YY-880)/420)**2)[...,None];c=c+d*np.array([255,120,35])*gl*.8+np.array([70,26,10])*gl
    f=f*(1-a)+c*a;return cz(f,z,cx,cy) if z!=1 else f
def rak(c,x,y,k,a,t):                                                # ракета корпорации
    c.save();c.translate(x,y);c.rotate(a);c.scale(k,k)
    for q,cl in((1.,(1,.35,.06,.85)),(.6,(1,.85,.3,.95))): c.move_to(-34*q,96);c.curve_to(-30*q,170*q+60,-10,190*q+70+30*s_(t*50),0,(290+40*s_(t*60))*q);c.curve_to(10,190*q+70,30*q,170*q+60,34*q,96);c.close_path();c.set_source_rgba(*cl);c.fill()
    for sg in(-1,1): c.move_to(sg*40,20);c.line_to(sg*92,112);c.line_to(sg*40,92);c.close_path();c.set_source_rgb(.80,.12,.10);c.fill_preserve();c.set_source_rgb(.06,.06,.08);c.set_line_width(7);c.stroke()
    c.move_to(-42,96);c.line_to(-42,-60);c.curve_to(-40,-130,-14,-176,0,-190);c.curve_to(14,-176,40,-130,42,-60);c.line_to(42,96);c.close_path();g=cairo.LinearGradient(-42,0,42,0);g.add_color_stop_rgb(0,.95,.96,.98);g.add_color_stop_rgb(1,.52,.55,.62);c.set_source(g);c.fill_preserve();c.set_source_rgb(.06,.06,.08);c.set_line_width(8);c.stroke();c.arc(0,-20,27,0,7);c.set_source_rgb(.10,.62,.28);c.set_line_width(9);c.stroke();c.move_to(-11,-34);c.line_to(11,-6);c.move_to(11,-34);c.line_to(-11,-6);c.stroke();c.rectangle(-42,52,84,18);c.set_source_rgb(.95,.72,.08);c.fill();c.restore()
def z1(t):                                                          # уходят над городом
    u=t/3.0;f=gorod(t);x,y,k=mx(620,1420,u),mx(560,300,u)+8*s_(t*2.7),mx(.95,.42,u);f,_=heli(f,x,y,k,.07+.02*s_(t*2),t,1.2);sw=.12*s_(t*2.6)+.10;ax,ay=x-40*k,y+290*k
    f=over(f,lambda c:(c.move_to(ax,ay),c.line_to(ax-s_(sw)*330*k,ay+330*k*math.cos(sw)),c.set_source_rgb(.82,.70,.46),c.set_line_width(max(2,7*k)),c.stroke()))
    for n,s in(('ca',300),('us',200),('jp',100)): r=62*k;X,Y=ax-s_(sw)*s*k,ay+s*k;f=BA(f,n,A(AAA,cl=.1),t,X+(r*.7 if n!='us' else -r*.7),Y+r,max(9,r),LU_,sh=0)
    q=ss(t,1.6,3.0);return cz(f,mx(1.05,1.0,u),960,540)*ss(t,0,.12)
LU_=dict(rim=(150,170,220),rk=.8,tn=(.95,.97,1.05))
SPT=S2.SPT
def z2(t):                                                          # салон: «Не смотрите»
    u=t-3.0;f=soft(cz(salon(t),1.6,960,560),5);f=BA(f,'jp',A(SAD,lid=.8,yaw=.2),t,370,985,215,LS);f=BA(f,'ca',A(WORRY,lid=mx(0,1,ss(t,4.9,5.1)),yaw=-.2,px=-.5),t,1570,985,215,LS);f=BA(f,'us',tk(A(SAD,U=.21,D=.17,px=.4*(t<4.8),lid=mx(0,.95,ss(t,5.2,5.6))),116,t,.0,.22),t,960,1012,280,LS);return cz(f,mx(1.03,1.13,u/3),960,590,3*nz(t*1.3,1),3*nz(t*1.3,4))
def z3(t):                                                          # ракета падает на город
    u=(t-6.0)/4.0;q=u**1.7;f=gorod(t);x,y=mx(1500,968,q),mx(60,850,q);k=mx(1.15,.13,q);a=math.pi+math.atan2(1500-968,790)*.95*-1*-1;f=glow(f,x,y-60*k,260*k+20,(230,130,50),.7)
    def tl(c):
        for j in range(26): v=q*(1-j/26*.55)-j/26*.35;w=j/26;c.arc(mx(1500,968,v)+16*s_(j*2),mx(60,850,v),(8+70*w)*mx(1.1,.35,q),0,7);c.set_source_rgba(.80,.74,.78,.30*(1-w));c.fill()
    f=over(f,tl);f=over(f,lambda c:rak(c,x,y,k,a,t));return cz(f,mx(1.0,1.55,ss(u,.3,1.)),mx(960,968,u),mx(540,800,ss(u,.2,1.)))
def z4(t):                                                          # белая вспышка, три силуэта
    u=t-TB;f=np.zeros((H,W,3),np.float32)+np.array([255,253,246]);d=np.hypot(XX-960,(YY-560))/1150;e=ss(u,.5,2.2);f=f*(1-e*np.clip(d,0,1)[...,None]*np.array([.10,.28,.55]))
    q=ss(u,.35,.8)
    for n,x,r in(('jp',560,175),('us',960,200),('ca',1350,175)): b,x0,y0=LY(n,A(CALM,lid=1),t,x,980,r);f=PUT(f,(np.dstack([b[...,:3]*0,b[...,3]])*q,x0,y0),r=r,rk=0)
    return cz(f,1.0+.05*u,960,560)
# ---------- гриб: клубы с объёмом
def puf(sd,n=200):
    r=np.random.default_rng(sd);y,x=np.mgrid[0:n,0:n].astype(np.float32);x=(x-n/2)/(n/2);y=(y-n/2)/(n/2);h=np.zeros((n,n),np.float32)
    for i in range(16): a=r.uniform(0,6.28);d=r.uniform(0,.50);R=r.uniform(.26,.46);v=R*R-(x-d*math.cos(a))**2-(y-d*s_(a))**2;h=np.maximum(h,np.sqrt(np.maximum(v,0))+.30*(1-d))*(1)+0 if 0 else np.maximum(h,np.where(v>0,np.sqrt(np.maximum(v,0))+.35*(.55-d),0))
    al=np.clip(h*9,0,1);hb=cv2.GaussianBlur(h,(0,0),2.2);gx=cv2.Sobel(hb,cv2.CV_32F,1,0)*n/16;gy=cv2.Sobel(hb,cv2.CV_32F,0,1)*n/16;nl=np.sqrt(gx*gx+gy*gy+1);up=(gy*.75+gx*.35+.55)/nl;dn=(-gy)/nl;cr=np.clip(1-cv2.GaussianBlur(h,(0,0),9)+h-.72,0,1);return al*np.clip((1-np.hypot(x,y))*9,0,1),np.clip(up,0,1),np.clip(dn,0,1),cr
PU=[puf(i) for i in range(6)]
def club(f,i,x,y,R,heat,dk,al=1.,an=0.):                             # один клуб дыма
    k=2*R/200.;x0,y0=int(x-R),int(y-R);n=int(2*R)
    if n<4 or x0>=W or y0>=H or x0+n<=0 or y0+n<=0: return f
    a,up,dn,cr=PU[i%6];S=np.dstack([a,up,dn,cr]);S=cv2.warpAffine(S,cv2.getRotationMatrix2D((100,100),math.degrees(an),1.),(200,200)) if 0 else S;S=cv2.resize(S,(n,n),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_LINEAR);a0,b0=max(0,-x0),max(0,-y0);a1,b1=min(n,W-x0),min(n,H-y0);S=S[b0:b1,a0:a1]
    a=S[...,:1]*al;u=S[...,1:2];d=S[...,2:3];c=S[...,3:4];C=np.array([34,22,26],np.float32)*(1-u)+np.array([128,84,74],np.float32)*u;C=C*dk;h=np.clip(heat*(.35+1.1*d+1.0*c),0,1);C=C*(1-h)+h*(np.array([255,96,18],np.float32)*(1-h)+np.array([255,214,96],np.float32)*h);q=f[y0+b0:y0+b1,x0+a0:x0+a1];q*=1-a;q+=C*a;return f
_g=np.random.default_rng(31);TOR=[(_g.uniform(0,6.283),_g.uniform(0,6.283),_g.uniform(.8,1.25),int(_g.integers(0,6))) for _ in range(150)];STM=[(_g.uniform(0,1),_g.uniform(-1,1),_g.uniform(.7,1.2),int(_g.integers(0,6))) for _ in range(70)];SKI=[(_g.uniform(0,6.283),_g.uniform(.6,1),_g.uniform(.7,1.2),int(_g.integers(0,6))) for _ in range(70)]
def grib(f,x,gy,u,S=1.,cool=0.):                                      # u — секунды после взрыва
    gr=1-math.exp(-u*.42);hh=S*(120+620*gr);R=S*(70+300*gr);a=S*(60+125*gr);cy=gy-hh;f=glow(f,x,cy,R*1.5,(255,130,40),.85*(1-cool)*(1-.4*gr));f=glow(f,x,gy,300*S,(255,150,60),.9*(1-cool)*(1-.5*gr));L=[]
    for q,o,s,i in SKI: w=S*(120+620*(1-math.exp(-u*.5)))*o;L.append((-2+s_(q),x+math.cos(q)*w,gy+s_(q)*w*.16-20*S,S*(34+44*gr)*s,.55*(1-cool)*math.exp(-u*.18),.9,i))
    for q,o,s,i in STM: v=(q+u*.10)%1;w=S*(34+46*gr)*(1+.9*(1-v)**3+.5*v**4);L.append((-.2+o*.1,x+o*w,gy-hh*v*.96,S*(40+34*gr)*s,(.95-.4*v*0)*(1-cool)*(1-.35*gr),1.,i))
    for q,th,s,i in TOR: th2=th-u*.85;rr=R+a*math.cos(th2);z=s_(q);X=x+rr*math.cos(q);Y=cy-a*.95*s_(th2)+rr*z*.20-(a*.25*(1-abs(math.cos(q))));bt=max(0,-s_(th2));inn=max(0,-math.cos(th2));L.append((z+.35*s_(th2)*.5+.1,X,Y,S*(48+66*gr)*s,(.12+.80*bt+.25*inn)*(1-cool)*(1-.25*gr),.75+.40*max(0,s_(th2)),i))
    for q,o,s,i in STM[:34]: aa=q*6.283+i;rr=R*.80*abs(o);L.append((.35+.2*s_(aa),x+rr*math.cos(aa),cy-a*.92-(1-(rr/R)**2)*R*.34+rr*s_(aa)*.14,S*(56+64*gr)*s,.10*(1-cool),1.12,i))
    for z,X,Y,r,h,d,i in sorted(L,key=lambda v:v[0]): f=club(f,i,X,Y,r,h,d)
    return f
def zar(t,k=1.):                                                     # небо в огне взрыва
    v=np.clip(YY/560,0,1)[...,None];f=(np.array([38,16,34])*(1-v)+np.array([190,74,30])*v).astype(np.float32);d=np.hypot((XX-960)/1.25,YY-560);return f+np.exp(-(d/430)**2)[...,None]*np.array([150,84,30])*k
def z5(t):                                                          # гриб растёт в тишине
    u=t-12.0;f=gorod(t,gl=mx(1.5,.75,u/5.5),dim=.55,nb=zar(t,mx(1.4,.7,u/5.5)));f=grib(f,960,900,.35+u,.95);rq=ss(u,2.2,5.6)
    if rq>0:                                                        # ударная волна по улицам
        R=mx(150,2600,rq**1.5);f=over(f,lambda c:[(c.new_path(),c.rectangle(0,515,W,H),c.clip())]+[(c.save(),c.translate(960,900),c.scale(1,.24),c.arc(0,0,R*q,0,7),c.restore(),c.set_source_rgba(1,.86,.66,.55*a),c.set_line_width(w),c.stroke()) for q,a,w in((1,1,26),(.94,.5,44),(.86,.25,60))]);f=over(f,lambda c:[(c.arc(960+R*math.cos(a),900+R*.24*s_(a)-18,30+40*rq,0,7),c.set_source_rgba(.42,.28,.24,.45),c.fill()) for a in np.linspace(0,3.14,int(20+30*rq))])
    w=max(0,1-ss(u,0,1.1));f=f*(1-w)+np.array([255,250,238])*w;return cz(f,mx(1.16,1.0,ss(u,0,4.5)),960,mx(700,540,ss(u,0,4.5)),*(3*rq*np.array([s_(t*41),s_(t*53)])))
def z6(t):                                                          # волна догоняет вертолёт
    if t<18.0:
        u=t-17.5;f=zar(t,.8);f=grib(f,520,1160,6.,.62);f,_=heli(f,1180,470,.9,-.04,t,1.1);q=u/.5;return over(f,lambda c:[(c.arc(-300+1500*q-j*60,560,900,-.9,.9),c.set_source_rgba(1,.88,.7,.45-.12*j),c.set_line_width(40),c.stroke()) for j in range(3)])
    if t<19.4:
        u=t-18.0;a=.35*s_(u*5)*ss(u,0,.2);f=soft(cz(salon(t,1.1),1.6,960,560),4);M=cv2.getRotationMatrix2D((960,540),math.degrees(a),1.2)
        for n,x,r,p in(('us',480,200,0),('ca',1450,195,2)): f=BA(f,n,A(AAA,U=.30,cl=.36),t,x+70*s_(u*6+p),940-90*abs(s_(u*7+p)),r,LS,sh=0,rot=.5*s_(u*6+p),hands=[(-1.1,-.4,-.7,1.,1),(1.1,-.4,.7,1.,-1)])
        f=BA(f,'jp',tk(A(AAA,U=.27,by=-.40,bt=.08,cl=.1),117,t,.06,.46),t,960,1000,250,LS,rot=.12*s_(u*7),hands=[(-1.15,-.85,-.5,1.,1),(1.15,-.85,.5,1.,-1)]);f=cv2.warpAffine(f.astype(np.float32),M,(W,H),borderMode=cv2.BORDER_REFLECT);return cz(f,1.04,960,540,16*nz(t*4,1),16*nz(t*4,4))
    u=t-19.4;f=zar(t,.75);f=grib(f,460,1180,7.2+u,.62);q=ss(u,0,1.5);an=6.283*q*1.0;f,_=heli(f,mx(900,1150,q),mx(420,520,q)-130*s_(q*math.pi),.78,an,t,1.15);f=over(f,lambda c:[(c.arc((j*173+t*900)%2300-200,(j*97)%1000,14+(j%4)*9,0,7),c.set_source_rgba(.35,.24,.22,.5),c.fill()) for j in range(26)]);return cz(f,1.05,960,540,9*(1-q)*nz(t*4,1),9*(1-q)*nz(t*4,4))
def z7(t):                                                          # «Мы всё ещё летим!»
    u=t-21.1;f=soft(zar(t,.6),3);f=soft(grib(f,1500,1250,9.+u,.60),4)
    def cab(c):
        c.set_fill_rule(1);c.rectangle(-10,-10,1940,1100);c.move_to(150,880);c.line_to(260,150);c.curve_to(600,70,1320,70,1660,150);c.line_to(1770,880);c.close_path();c.set_source_rgb(.12,.12,.09);c.fill_preserve();c.set_source_rgb(.04,.03,.03);c.set_line_width(14);c.stroke();c.set_fill_rule(0);c.rectangle(930,80,46,800);c.set_source_rgb(.12,.12,.09);c.fill();c.rectangle(0,870,1920,220);c.set_source_rgb(.14,.13,.13);c.fill()
        for j,(x,y) in enumerate(((560,240),(1290,330))): 
            for m in range(6): a=m*1.05+j;c.move_to(x,y);c.line_to(x+110*math.cos(a),y+90*s_(a));c.line_to(x+170*math.cos(a+.2),y+150*s_(a+.2));c.set_source_rgba(1,1,1,.55);c.set_line_width(4);c.stroke()
        for j in range(8): X=140+j*235;c.arc(X,975,70,0,7);c.set_source_rgb(.03,.04,.05);c.fill_preserve();c.set_source_rgb(.45,.42,.38);c.set_line_width(8);c.stroke();a=t*(9 if j%2 else 5)+j;c.move_to(X,975);c.line_to(X+54*math.cos(a),975+54*s_(a));c.set_source_rgb(1,.35,.12);c.set_line_width(7);c.stroke()
    f=over(f,cab);f=BA(f,'nz',tk(A(GRIN,U=.28,D=.2,by=-.46,mw=.32,yaw=.10*s_(t*4)),118,t,.05,.44),t,900,1030+7*s_(t*13),285,LR,rot=.05*s_(t*6),hands=[(1.12,-.65+.14*s_(t*12),.5,1.,-1),(-1.12,-.65-.14*s_(t*12),-.5,1.,1)]);return cz(f,mx(1.02,1.10,u/3.8),940,590,4*nz(t*1.6,1),4*nz(t*1.6,4))
def rasv(t,dy=0):                                                    # рассвет над облаками
    v=np.clip((YY+dy)/760,0,1)[...,None];f=(np.array([70,92,160])*(1-v)**1.2+np.array([255,176,120])*v).astype(np.float32);d=np.hypot(XX-1380,YY-640+dy);f+=np.exp(-(d/330)**2)[...,None]*np.array([120,90,40]);f=over(f,lambda c:(c.arc(1380,640-dy,82,0,7),c.set_source_rgb(1,.95,.78),c.fill()))
    def ob(c):
        for l in range(4):
            for j in range(16): X=(j*170+l*83-t*(8+14*l))%2720-400;Y=760+l*95-dy+22*s_(j*1.7+l);c.save();c.translate(X,Y);c.scale(1.9,.62);c.arc(0,0,105+24*s_(j*2.3+l),0,7);c.restore();q=l/3;c.set_source_rgba(mx(1,.52,q),mx(.82,.42,q),mx(.72,.55,q),.80);c.fill()
    return over(f,ob)
def z8(t): u=t-24.9;f=rasv(t);f,_=heli(f,mx(420,1040,u/2.6),mx(470,400,u/2.6)+9*s_(t*2.3),.62,.04+.02*s_(t*1.7),t,1.35);return cz(f,mx(1.0,1.06,u/2.6),960,540)*1.
SALR=None
def salr(t,li=1.):                                                   # салон на рассвете: тёплый свет из окон
    f=salon(t,1.25)*np.array([1.06,1.10,1.12]);b=np.clip((f[...,2:3]-f[...,:1]-6)/50,0,1);f=f*(1-b)+np.array([255,196,140])*b
    return over(f,lambda c:[(c.move_to(960+sg*(760-j*150),330+j*16),c.line_to(960+sg*(560-j*110),340+j*16),c.line_to(960-sg*(60+j*20),1000-j*70),c.line_to(960+sg*(200-j*20),1010-j*70),c.close_path(),c.set_source_rgba(1,.78,.48,.085),c.fill()) for sg in(-1,1) for j in range(4)])*li
def z9(t):
    if t<28.6:                                                      # пустые места
        u=t-27.5;f=salr(t)
        for n,sg,d,g in(('us',-1,4.1,A(SAD,yaw=.3,px=.5,py=.5)),('jp',1,4.1,A(SAD,yaw=-.3,px=-.5,py=.4)),('ca',1,6.0,A(SAD,yaw=-.3,px=-.4,py=.7))): x,y=SPT(sg*1.80,.58,d);r=.46*1173/d;f=BA(f,n,g,t,x,y+2*s_(t*3),r,LR,sh=0)
        return cz(f,1.0+.05*u,960,600,2*nz(t*1.3,1),2*nz(t*1.3,4))
    if t<30.9: u=t-28.6;f=soft(cz(salr(t),1.7,1250,560),5);f=BA(f,'jp',tk(A(SAD,U=.18,D=.15,px=-.5,py=.15,yaw=-.12),119,t,.0,.22),t,960,1012,285,LR,rot=.01*s_(t*2));return cz(f,mx(1.03,1.10,u/2.3),950,590)
    if t<31.5: u=t-30.9;return cz(salr(t),1.55+.05*u,620,640,2*nz(t*1.3,1),2*nz(t*1.3,4))
    u=t-31.5;f=soft(cz(salr(t),1.7,680,560),5);f=BA(f,'us',tk(A(CALM,U=.19,D=.16,by=-.38,bt=-.14,px=.3,mc=.03),120,t,.0,.22),t,960,1012,285,LR,rot=.01*s_(t*2));return cz(f,mx(1.03,1.11,u/2.9),960,590)
def z10(t):                                                         # царапина под перчаткой
    u=t-34.4
    if t<37.2: f=soft(cz(salr(t),1.7,1250,560),5);x,y,r=960,1012,285;f=KL(f,x-.98*r,y-.35*r,1.,-.3,1,None,LR);f=BA(f,'ca',tk(A(WORRY,U=.25,D=.22,px=-.5*(t>36),py=.4*(t>36),by=-.46,bt=-.17,mw=.17),121,t,.0,.24),t,x,y,r,LR,rot=.012*s_(t*2));f=KL(f,x+.95*r,y-.3*r,1.,.3,-1,None,LR);return cz(f,mx(1.02,1.12,u/2.8),930,600)
    if t<ZB_: return zA(t)
    if t<ZC_: return zB(t)
    return zC(t)
# ---------- финал 28.12: перчатка → рана на ладони → прожилки → жёлтые глаза
ZA_,ZB_,ZC_,ZG_,TK_=37.2,39.3,40.35,41.6,43.15                        # планы: перчатка, рана крупно, лицо, глаза, темнота
PL_=[(-66,-78,-.30,128,27),(-23,-94,-.09,152,28),(23,-92,.10,146,28),(65,-74,.31,116,25)]
def lom(P,sd,n=5,am=.10):                                             # ломаная по опорным точкам с живым изгибом
    r=np.random.default_rng(sd);o=[P[0]]
    for (x0,y0),(x1,y1) in zip(P,P[1:]):
        l=math.hypot(x1-x0,y1-y0);nx,ny=-(y1-y0)/l,(x1-x0)/l
        for q in range(1,n+1): u=q/n;d=0 if q==n else r.uniform(-am,am)*l;o.append((x0+(x1-x0)*u+nx*d,y0+(y1-y0)*u+ny*d))
    return o
VN_=[lom(P,50+i) for i,P in enumerate([[(-34,-30),(-62,-76),(-92,-168)],[(-10,-34),(-26,-98),(-37,-212)],[(26,-34),(26,-98),(36,-206)],[(44,-28),(64,-78),(94,-160)],[(48,10),(84,18),(112,-14),(134,-36)],[(-44,30),(-58,58),(-52,92)],[(6,46),(14,72),(4,104)],[(36,40),(46,64),(36,94)]])]
def vet(c,P,q,w,a=1.):                                               # прожилка растёт: q 0…1
    m=len(P)-1;L_=max(0,min(1,q))*m
    if L_<=0: return
    for k,cl in((2.1,(.03,.24,.05,.85*a)),(1.,(.22,.86,.14,a)),(.38,(.86,1,.62,a))):
        for j in range(int(math.ceil(L_))):
            u=min(1,L_-j);x0,y0=P[j];x1,y1=P[j+1];c.move_to(x0,y0);c.line_to(x0+(x1-x0)*u,y0+(y1-y0)*u);c.set_line_cap(1);c.set_line_width(max(1.,w*k*(1-.72*j/m)));c.set_source_rgba(*cl);c.stroke()
MK=[None]
def kist(x,y,k,an,o,inf,t,cv=0.):                                     # голая ладонь Канады: o — пальцы раскрыты, inf — рана и прожилки; → картинка и маска свечения
    R=int(300*k);n=2*R;out=[]
    for ps in(0,1):
        sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,n,n);c=cairo.Context(sf);c.translate(R,R);c.rotate(an);c.scale(k,k)
        F=[(fx_,fy_,a+(-.10 if i<2 else .10)*(o-1)+.035*s_(t*5+i*1.3)*(1+2*cv),l*mx(.06,1,o),r) for i,(fx_,fy_,a,l,r) in enumerate(PL_)]
        def telo(g,cl):
            c.set_line_cap(1);c.set_line_join(1);c.set_source_rgb(*cl)
            for X,Y,a,l,r in F: c.move_to(X*.9,Y+30);c.line_to(X,Y);c.line_to(X+s_(a)*l,Y-math.cos(a)*l);c.set_line_width(2*r+2*g);c.stroke()
            c.move_to(48,52);c.curve_to(96,34,112,4,mx(100,142,o),mx(-10,-44,o));c.set_line_width(56+2*g);c.stroke()   # большой палец
            c.move_to(-52,-66);c.curve_to(-20,-84,24,-84,52,-62);c.curve_to(76,-10,66,50,40,84);c.curve_to(16,96,-20,96,-42,84);c.curve_to(-72,40,-74,-12,-52,-66);c.close_path();c.fill_preserve();c.set_line_width(24+2*g);c.stroke()
        if ps==0:
            telo(9,(.09,.05,.06));telo(0,(.95,.93,.90));c.push_group();telo(0,(1,1,1));m=c.pop_group();MK[0]=m
            c.push_group();r_=np.random.default_rng(7)                # мазки кисти и тень
            for _ in range(150): X,Y=r_.uniform(-150,160),r_.uniform(-260,110);c.move_to(X,Y);c.line_to(X+r_.uniform(-6,6),Y+r_.uniform(24,60));c.set_line_width(r_.uniform(3,9));w_=r_.uniform(0,1);c.set_source_rgba(*((.72,.68,.72) if w_<.55 else (1,1,1)),.20);c.stroke()
            c.save();c.translate(-6,150);c.scale(1.5,1);c.arc(0,0,84,0,7);c.restore();c.set_source_rgba(.83,.06,.10,.95);c.fill()   # красный край, как у флага
            for X,Y,a,l,r in F:
                for q in(.36,.70): u,v=X+s_(a)*l*q,Y-math.cos(a)*l*q;c.move_to(u-math.cos(a)*r*.7,v-s_(a)*r*.7);c.line_to(u+math.cos(a)*r*.7,v+s_(a)*r*.7);c.set_source_rgba(.45,.34,.38,.55*o);c.set_line_width(4);c.stroke()
                c.move_to(X+math.cos(a)*r*.8,Y+s_(a)*r*.8);c.line_to(X+s_(a)*l+math.cos(a)*r*.8,Y-math.cos(a)*l+s_(a)*r*.8);c.set_source_rgba(.40,.34,.48,.30);c.set_line_width(12);c.stroke()
            for A_ in(((-62,-30),(-30,-54),(20,-50),(62,-34)),((-60,16),(-24,-14),(26,-14),(58,4)),((44,-26),(4,2),(2,44),(16,80))): c.move_to(*A_[0]);c.curve_to(*A_[1],*A_[2],*A_[3]);c.set_source_rgba(.45,.34,.38,.50);c.set_line_width(4.5);c.stroke()
            c.pop_group_to_source();c.mask(m)
        if inf>0:
            if ps==0: c.save();c.scale(1.35,1.);gr=cairo.RadialGradient(0,0,10,0,0,95);gr.add_color_stop_rgba(0,.18,.50,.10,.62*inf);gr.add_color_stop_rgba(1,.18,.50,.10,0);c.set_source(gr);c.arc(0,0,95,0,7);c.fill();c.restore()
            c.push_group();[vet(c,P,(inf-.35)/.65,9.5) for P in VN_];c.pop_group_to_source();c.mask(MK[0])
            pu=.82+.18*s_(t*9)
            for w,cl in((30,(.05,.02,.02,1)),(21,(.42,.03,.05,1)),(13,(.22,.92,.12,1)),(5,(.90,1,.66,pu))):   # три следа зубов: рваный край, кровь, зелёное внутри
                for j in(-1,0,1): c.save();c.translate(j*37,2+abs(j)*7);c.rotate(.34);c.move_to(0,-50);c.curve_to(10,-16,-10,16,2,50);c.restore();c.set_line_cap(1);c.set_line_width(w*min(1,inf*3));c.set_source_rgba(*cl);c.stroke()
        q=np.ndarray((n,n,4),np.uint8,sf.get_data()).astype(np.float32)/255;out.append(q[...,[2,1,0,3]].copy())
    return out,int(x)-R,int(y)-R
def KI(f,x,y,k,an,o,inf,t,cv=0.):                                     # ладонь в кадр: свет салона на коже, зелёное светит само
    (b,g),x0,y0=kist(x,y,k,an,o,inf,t,cv);f=PUT(f,(b,x0,y0),r=80*k,**LR)
    if inf<=0: return f
    G_=np.zeros((H,W,3),np.float32);a0,b0=max(0,-x0),max(0,-y0);a1,b1=min(g.shape[1],W-x0),min(g.shape[0],H-y0);v=g[b0:b1,a0:a1];G_[y0+b0:y0+b1,x0+a0:x0+a1]=v[...,:3]*np.clip(v[...,1:2]*2-v[...,:1]*1.2,0,1)
    S_=cv2.resize(G_,(W//4,H//4),interpolation=cv2.INTER_AREA);S_=cv2.GaussianBlur(S_,(0,0),3.5*k)+.9*cv2.GaussianBlur(S_,(0,0),12*k);S_=cv2.resize(S_,(W,H),interpolation=cv2.INTER_LINEAR);p_=.85+.15*s_(t*7)
    return f+S_*np.array([90,300,60])*.9*p_+G_*70
def zA(t):                                                          # Канада стягивает перчатку: на ладони рана
    v=t-ZA_;dr=ss(v,.20,.95);op=ss(v,.75,1.15);inf=.5*ss(v,1.0,1.6);f=soft(cz(salr(t,.92),1.7,1250,560),6);x,y,r=1215,1030,330;hx,hy=575,590+5*s_(t*3)
    f=glow(f,hx,hy,300,(50,200,35),.42*inf);sh_=ss(v,1.15,1.35);g=A(WORRY,U=.24,D=.22,px=-.62,py=.05,by=-.46,bt=-.17,mw=.17,yaw=-.16) if sh_<=0 else A(AAA,U=mx(.24,.30,sh_),D=mx(.22,.26,sh_),px=-.62,py=.05,ps=.05,yaw=-.16,mw=.20,cl=.22)
    f=BA(f,'ca',g,t,x,y,r,LR,rot=.012*s_(t*2)+.03*sh_*(1-ss(v,1.35,1.8))*s_(t*40));f=KI(f,hx,hy,1.12,-.10+.02*s_(t*2.2),op,inf,t,sh_)
    gx,gy=hx+mx(0,60,dr)+mx(0,190,ss(v,.8,1.6)),hy-10-mx(0,230,dr)+1500*max(0,v-.95)**2                    # перчатка: вверх с пальцев, потом падает
    if gy<H+320: f=KL(f,gx,gy,mx(2.45,2.1,dr),math.pi-.10+.35*dr+2.2*max(0,v-.95),1,None,LR)
    if v<1.35: f=KL(f,mx(hx+330,hx+120,ss(v,.0,.18))+mx(0,60,dr)+500*max(0,v-.98),mx(hy+60,hy-190,ss(v,0,.18))-mx(0,230,dr)+300*max(0,v-.98),1.25,.7,-1,None,LR)
    return cz(f,mx(1.0,1.07,v/2.1),mx(960,760,v/2.1),570)
def zB(t):                                                          # рана во весь экран, прожилки ползут к пальцам
    v=t-ZB_;f=soft(cz(salr(t,.62),2.3,1250,600),10);f=soft(BA(f,'ca',A(AAA,U=.30,D=.26,px=-.5,py=0,ps=.05,yaw=-.16,mw=.20,cl=.22),t,1660,1210,430,LR),9);f=glow(f,900,600,520,(50,210,35),.55);f=KI(f,880,640,2.15,-.08+.02*s_(t*2.2),1,mx(.50,1.,ss(v,0,.95)),t,1);return cz(f,mx(1.0,1.12,v/1.05),890,600,3*nz(t*3,1),3*nz(t*3,4))
FV_=[(lom(P,90+i,5,.09),d,e) for i,(P,d,e) in enumerate([            # точки лица, когда начинает расти, за сколько
 ([(-1.0,-.80),(-.72,-.74),(-.36,-.76),(-.02,-.72),(.30,-.75),(.62,-.80),(.86,-.92)],0.,.80),([(-1.0,-.62),(-.72,-.52),(-.52,-.30),(-.46,-.12)],.06,.45),([(-.80,-.76),(-.72,-1.0),(-.66,-1.30)],.10,.35),
 ([(-.50,-.75),(-.42,-.62),(-.26,-.56)],.28,.25),([(-.62,-.42),(-.44,-.44),(-.32,-.50)],.30,.22),([(.12,-.73),(.24,-.60),(.40,-.55)],.50,.25),([(.46,-.77),(.58,-.60),(.60,-.36),(.52,-.18)],.58,.38),([(.62,-.80),(.70,-1.02),(.66,-1.28)],.66,.30),([(.60,-.48),(.74,-.42),(.82,-.46)],.74,.22)])]
def zC(t):                                                          # «Простите.» — прожилки по лицу, глаза желтеют
    v=t-ZC_;pr=ss(t,40.75,41.65);gl=ss(t,ZG_,ZG_+.16);dm=mx(.95,.36,ss(t,40.9,41.8));f=soft(cz(salr(t,dm),1.7,1250,560),6);x,y,r=1010,1035,335;tw=gl*(1-ss(t,42.1,42.6));rt=.012*s_(t*2)+.035*tw*s_(t*47)+.05*ss(t,42.3,42.9)
    g=tk(A(WORRY,U=.27,D=.24,by=-.48,bt=-.18,mw=.15,px=mx(-.35,0,ss(v,.1,.3)),py=0),122,t,.0,.20) if gl<=0 else dict(ZE,cl=.05+.03*s_(t*30)+.10*ss(t,42.2,42.8),mw=.24+.05*ss(t,42.2,42.8),yaw=0)
    f=glow(f,x-1.3*r,y-1.0*r,260,(50,200,35),.5);f=BA(f,'ca',g,t,x,y,r,LR,rot=rt)
    if pr>0:
        ov=np.zeros((H,W,3),np.float32)
        def lic(c):
            c.translate(x,y);c.rotate(0);c.new_path();c.arc(0,-r,r*.985,0,7);c.clip();c.translate(0,-r);c.rotate(rt);c.translate(0,r)
            c.set_fill_rule(1);c.rectangle(-3*r,-3*r,6*r,4*r);[(c.new_sub_path(),c.arc(sg*.29*r,-1.10*r,.262*r,0,7)) for sg in(-1,1)];c.clip();c.set_fill_rule(0)
            for P,d,e in FV_: vet(c,[(a*r,b*r) for a,b in P],(pr-d)/e,10.5)
        f0=f.copy();f=over(f,lic);d_=np.clip(np.abs(f-f0).sum(2,keepdims=True)/160,0,1)*np.clip((f[...,1:2]-f[...,:1])/90,0,1);S_=cv2.resize(d_,(W//4,H//4),interpolation=cv2.INTER_AREA);S_=cv2.resize(cv2.GaussianBlur(S_,(0,0),6),(W,H))[...,None];f=f+S_*np.array([50,190,30])
    if gl>0:                                                        # белки становятся жёлтыми, зрачок остаётся
        co,si=math.cos(rt),s_(rt)
        for sg in(-1,1): X,Y=x+(sg*.29*co+.10*si)*r,y-r+(sg*.29*si-.10*co)*r;m=np.clip((.272*r-np.hypot(XX-X,YY-Y))/4,0,1)[...,None]*np.clip((f.min(2,keepdims=True)-70)/60,0,1)*gl;f=f*(1-m)+m*(f.max(2,keepdims=True)*np.array([1.06,.86,.05])+np.array([22,12,0]));f=glow(f,X,Y,.30*r,(120,92,4),.34*gl*(.88+.12*s_(t*13)))
    f=KI(f,x-1.34*r,y-.86*r+4*s_(t*3)+tw*6*s_(t*43),.95,-.22+.03*s_(t*2.4)+.05*tw*s_(t*39),1-.45*ss(t,41.7,42.2),1.,t,1);return cz(f,mx(1.0,1.05,ss(v,0,1.2))+.20*ss(t,41.7,43.15),mx(930,1000,ss(t,41.5,42.2)),mx(590,680,ss(t,41.5,42.2)))
ZE=dict(WORRY,U=.27,D=.22,ps=.035,by=-.24,bt=.20,mw=.24,mc=-.08)
T12_=44.7333;C12=(3.0,6.0,10.0,12.0,17.5,21.1,24.9,27.5,34.4,99);F12=(z1,z2,z3,z4,z5,z6,z7,z8,z9,z10)
def titr(t):                                                         # чёрный экран: ALIVE: 3?
    f=np.zeros((H,W,3),np.float32);q=ss(t,43.43,43.53);al=1 if s_(t*37)>-.8 else .4
    def fn(c): c.select_font_face('Anton');c.set_font_size(190);s='ALIVE';e=c.text_extents(s);c.move_to(640,610);c.set_source_rgba(.96,.96,.98,q);c.show_text(s);c.move_to(1110,610);c.set_source_rgba(.45,1,.35,q*al);c.show_text('3' if t<44.03 else '3?');c.new_path()
    return over(f,fn)
def scene(t):
    if t>=TK_: return titr(t)
    for e,fn in zip(C12,F12):
        if t<e:
            f=np.asarray(fn(t),np.float32)
            return hudL(f,L0-t,3) if t<TB else f
if __name__=='__main__': glav(scene,T12_,.35)
