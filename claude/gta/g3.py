# g3.py — болото и выбор
from gl4 import *
R=plan([('b1',[.7,38,.25,39,.6]),('b2',[.5,40,.35,41,.4]),('b3',[.05,42,.45]),('b4',[.1,43,.2,44,.7]),('b5',[.2,45,.75]),('h1',[.35,46,.4]),('b6',[.1,47,.15,48,.2]),('b7',[2.6,49,2.3]),
 ('z1',[1.1,50,.25,51,.4]),('z2',[.15,52,.2]),('z3',[.1,53,.3]),('z4',[.5,54,.55]),('z5',[.1,55,.4]),('z6',[.2,56,.9]),('z7',[.35,57,.7]),('z8',[.3,58,1.1]),('z9',[3.0]),('z10',[.4,59,.5,60,1.4])])
S_={n:(a,b) for n,a,b in R}
class Bol(Ulica):
    def __call__(s,t,v=30.,ph=0):
        i=int(t*v+ph)%48;p=GD+'bg/boloto/%03d.jpg'%i;p=p if os.path.exists(p) else GD+'t_boloto.jpg'
        if p not in s.c: s.c[p]=cv2.imread(p)[...,::-1].copy()
        return cv2.resize(s.c[p],(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
BOL=Bol('x');RS=np.random.default_rng(12).uniform(0,1,(40,6))
def svet(f,t,n=26):                                                 # светлячки и туман
    def fn(c):
        for q in RS[:n]: x=q[0]*W+90*s_(t*(.5+q[1])+q[2]*6);y=180+q[3]*620+60*s_(t*(.7+q[4])+q[5]*6);a=max(0,s_(t*2.2+q[2]*20));c.new_path();c.arc(x,y,5+4*q[1],0,7);c.set_source_rgba(.85,1,.35,a);c.fill()
    f=gl(ov(f,fn),fn,18,1.3)
    def tu(c):
        for i in range(7): x=(i*380+t*46)%2700-380;y=600+30*s_(i*2.1);c.save();c.translate(x,y);c.scale(1,.18);g=cairo.RadialGradient(0,0,0,0,0,420);g.add_color_stop_rgba(0,.65,.95,.92,.20);g.add_color_stop_rgba(1,.65,.95,.92,0);c.arc(0,0,420,0,7);c.set_source(g);c.fill();c.restore()
    return ov(f,tu)
NO=lambda f,k=.72:f*np.array([.72,.86,.98],np.float32)*k               # ночь на болоте
def b1(t,a,b):
    u=t-a;f=svet(NO(zf(BOL(t,9.),1.06,960,540)),t);T_=T(960+16*s_(t*.9),1010+8*s_(t*1.6),mx(.72,.80,ss(u,0,6)),.012*s_(t*1.1));us=tk(A(HA,yaw=.1,px=.3,U=.18,mw=.26),39,t,.0,.20);inn=tk(A(CALM,yaw=-.3,px=-.4,by=-.30,U=.20),38,t,.01,.26);return ekL(f,t,T_,us,A(WORRY,px=.9*s_(t*1.6),yaw=.2*s_(t*1.6)),A(SMI,px=.4*s_(t)),inn,sp=.25)
def fb(t,z=1.35,cx=760,cy=600): return svet(NO(razmyt(zf(BOL(t,9.),z,cx,cy),2.5),.8),t,18)
def flam_c(c):                                                      # спрятанный фламинго на болоте
    c.set_line_cap(1);c.move_to(0,0);c.line_to(0,-120);c.set_source_rgb(.45,.12,.22);c.set_line_width(7);c.stroke();c.save();c.translate(0,-150);c.scale(1.35,.85);c.arc(0,0,40,0,7);c.restore();fs(c,'#ff5f9c',6);c.move_to(-36,-165);c.curve_to(-90,-190,-30,-230,-62,-270);c.curve_to(-70,-286,-96,-284,-100,-268);c.set_source_rgb(*hx('#ff5f9c'));c.set_line_width(17);c.stroke();c.move_to(-98,-270);c.line_to(-116,-252);c.set_source_rgb(.1,.05,.08);c.set_line_width(9);c.stroke()
def b2(t,a,b):
    u=t-a;f=fb(t);f=ov(f,on(T(1085,770,.62),flam_c));q=ss(t,a,end(40));x=mx(1840,1450,q);f=ov(f,on(T(x,820+6*s_(t*1.8),.95),brevno,t));f=ov(f,lambda c:[(c.save(),c.translate(x,850),c.scale(1,.12),c.arc(0,0,(300+i*70+(t*60)%70),0,7),c.restore(),c.set_source_rgba(.7,1,.95,.25),c.set_line_width(5),c.stroke()) for i in range(3)])
    s2=ss(t,AT[41]-.15,AT[41]+.1);br=tk(A(WORRY,U=.26,D=.23,yaw=.38,px=.85,mw=.18),40,t,.0,.24);f=B(f,'br',br,t,470,1040,265,rot=.02*s_(t*17),S=ST(t,.4),**RIM)
    if s2>0: f=B(f,'au',tk(A(GRIN,yaw=.32,px=.7,U=.22,mw=.28),41,t,.03,.34),t,mx(500,930,s2),mx(1500,1045,s2),245,rot=.05,S=ST(t,1.),**RIC)
    return ov(f,lambda c:(c.rectangle(-20,1000,W+40,120),fs(c,lin(0,1000,0,1080,[(0,'#ffd866'),(.3,'#f0a81c'),(1,'#6a3204')]),12)))
UK=0.
def b3(t,a,b):                                                      # Кевин выскакивает
    u=t-a;q=min(1,u/.22);dx,dy=udar(t,a,24,5);f=fb(t,1.5);op=ss(u,.0,.2)*(1-ss(t,b-.18,b-.05));y=mx(1250,660,1-(1-q)**3)+16*s_(t*9);f=ov(f,on(T(1330+dx-90*ss(t,b-.3,b),y+dy,1.75,.10),kevin,op,t,-1))
    def kap(c):
        for z in RS: d=u;x=1300+(z[0]-.5)*1500*d*2;yy=900-(700+900*z[1])*d*1.3+1900*d*d;c.new_path();c.arc(x,yy,8+22*z[2],0,7);c.set_source_rgba(.75,1,.97,.75*max(0,1-d));c.fill()
    f=ov(f,kap);br=tk(A(SCARE,U=.31,D=.29,yaw=.30,px=.6,mw=.28),42,t,.08,.48);f=B(f,'br',br,t,520-60*q,1050+dy,270,rot=-.12,h=60*abs(s_(u*9))*max(0,1-u),S=ST(t,3.),capj=.4*max(0,1-u*2),**RIM);f=ov(f,on(T(760,960,.75,.1*s_(t*20)),meshok,t));return f
def b4(t,a,b):                                                      # жуёт миллион
    u=t-a;f=fb(t,1.35,860);ch=abs(s_(t*7));f=ov(f,on(T(1450,770+8*ch,1.45,.04*s_(t*7)),kevin,.18*ch,t,.6*s_(t*1.3),1));f=ov(f,lambda c:[bill(c,1150-160*((t*.8+i*.33)%1),760+260*((t*.8+i*.33)%1),.42,t*4+i,.7) for i in range(3)])
    s2=ss(t,AT[44]-.15,AT[44]+.1);br=tk(A(SCARE,U=.29,D=.27,yaw=.22,px=.4),43,t,.07,.46);f=B(f,'br',br,t,mx(520,300,s2),1040,255,rot=.04*s_(t*19),S=ST(t,1.),**RIM)
    if s2>0: f=B(f,'au',tk(A(SMI,yaw=.35,px=.7,U=.20,D=.14,mw=.24),44,t,.02,.30),t,mx(700,770,s2),mx(1500,1045,s2),245,rot=.03*s_(t*2),S=ST(t,.6),**RIC)
    return ov(f,lambda c:(c.rectangle(-20,1005,W+40,120),fs(c,lin(0,1005,0,1080,[(0,'#ffd866'),(.3,'#f0a81c'),(1,'#6a3204')]),12)))
def luch0(f,k,t):                                                   # столб света сверху
    return gl(f,lambda c:(poly(c,[(880,-60),(1040,-60),(1640,1120),(280,1120)]),c.set_source_rgba(1,.97,.80,k),c.fill()),20,1.)
def b5(t,a,b):
    u=t-a;on_=t>end(45)+.12;T_=T(960+12*s_(t*.9),1180,1.05,.01*s_(t));f=svet(NO(zf(BOL(t,9.),1.12,960,500)),t);us=tk(A(HA,yaw=.05,U=.17,D=.13,mw=.26),45,t,.0,.22);br=A(WORRY,U=.14,D=.05,by=-.36)
    if on_: us=A(WIDE,py=-.6,cl=.05,mw=.14);br=A(SCARE,py=-.6,cl=.1,mw=.16)
    f=ekL(f,t,T_,us,br,A(SMI) if not on_ else A(CALM,py=-.6),A(CALM) if not on_ else A(SCARE,py=-.6,cl=.12),sp=.25)
    if on_: f=luch0(f*1.05,.20,t);f=FL(f,max(0,1-(t-end(45)-.12)/.1)*.4)
    return f
def nebN(t): return NO(zf(M('moyka') if 0 else BOL(0.),2.1,960,215),.85)
def h1(t,a,b):
    u=t-a;f=svet(NO(razmyt(zf(BOL(0.),1.9,960,240),3),1.0),t,14);e=float(V[46][min(len(V[46])-1,max(0,int((t-AT[46])*30)))]) if say(46,t) else 0;x,y=mx(1500,1010,ss(u,0,.45))+14*s_(t*1.4),mx(260,560,ss(u,0,.45))+16*s_(t*2.);k=1.95;f=vertF(f,t,x,y,k,blink(tk(A(DEG_,yaw=-.30,px=-.4),46,t,.02,.30),t,.2),.03*s_(t*1.6),1,(120,1500));X,Y=x-125*k,y-32*k;f=ov(f,on(T(X,Y,(.95+.05*e),math.pi+.12),rupor));f=comp(f,put(np.zeros((H,W,4),np.float32),KU,X+70,Y+70,.8,.2),.4,6)
    if e>.05: f=ov(f,lambda c:[(c.new_path(),c.arc(X-110,Y-14,60+230*((t*2.6+i/3)%1),math.pi-.5,math.pi+.5),c.set_source_rgba(1,1,1,.65*(1-(t*2.6+i/3)%1)*e),c.set_line_width(11),c.stroke()) for i in range(3)])
    return f
DEG_=A(CALM,U=.155,D=.15,by=-.25,bt=.05,mc=-.06,mw=.18)
def pog(t,z=1.08): dx,dy=sh(t,.9);return svet(NO(zf(BOL(t,40.),z,960+dx*2,520+dy),.85),t,14),dx,dy
def b6(t,a,b):
    f,dx,dy=pog(t);br=tk(A(SCARE,U=.30,D=.28,py=-.5,mw=.27),47,t,.07,.46);us=tk(A(HA,yaw=.1,mw=.32),48,t,.05,.42) if t>AT[48]-.1 else A(SCARE,py=-.5,cl=.15);w=.62+.05*s_(t*2);f=vertF(f,t,1270+70*s_(t*1.3),265+24*s_(t*2.1),w,A(DEG_,yaw=-.2),.10+.04*s_(t*2),1,(980,900));T_=T(960+60*s_(t*1.5)+dx,1070+dy,mx(1.05,.86,ss(t,a,a+.6)),.05*s_(t*1.5+.8));return linii(ekL(f,t,T_,us,br,A(LAUGH),A(SCARE,cl=.2),sp=1.),t,960,480,30,.18)
def most_d(c):                                                      # низкий деревянный мост снизу
    for i in range(16): c.rectangle(-1200+i*150,-120,146,120);fs(c,('#8a5a34','#7a4c2a','#9a6a40')[i%3],8)
    c.rectangle(-1220,-10,2440,60);fs(c,lin(0,-10,0,50,[(0,'#b07a48'),(1,'#4a2c18')]),10);[(c.rectangle(sg*x-30,50,60,900),fs(c,'#6a4226',9)) for sg in(-1,1) for x in(1000,)]
def b7(t,a,b):
    g0=end(49)+.10;q=(t-g0)/.85;f,dx,dy=pog(t);du=ss(t,g0-.35,g0-.1)*(1-ss(t,g0+.35,g0+.6));hit=g0+.62;d=t-hit;hy=265+24*s_(t*2.1);hx0=1240+50*s_(t*1.3)
    if d>0: hy-=520*d*d*.55;an=.35*s_(d*9)
    else: an=.10+.04*s_(t*2)
    if hy>-420: f=vertF(f,t,hx0,hy,.62,A(DEG_,yaw=-.2) if d<0 else A(WIDE,cl=.1),an,0 if d>0 else 1,(980,900) if d<0 else (980+700*s_(t*6),900))
    if d>0: f=ov(f,on(T(hx0-260*d,370-200*d+1100*d*d,.62,d*7),lambda c:(c.move_to(-190,0),c.line_to(170,0),c.move_to(-110,-70),c.line_to(-124,0),c.move_to(90,-70),c.line_to(104,0),c.set_source_rgb(*hx('#15131f')),c.set_line_width(17),c.set_line_cap(1),c.stroke())))
    f=iskry(f,hx0,360,t,hit,60,.8)
    if 0<q<1.6: K=mx(2.6,.33,min(1,q)**.55);Y=mx(-260,430,min(1,q)**.7);f=ov(f,on(T(960,Y,K),most_d)) if q>.42 else f
    T_=T(960+60*s_(t*1.5)+dx,1070+dy,.86,.05*s_(t*1.5+.8));inn=tk(A(SCARE,py=-.2,U=.29,mw=.26),49,t,.07,.46);W2=A(LAUGH) if d>.3 else A(SCARE,cl=.3)
    f=ekL(f,t,T_,A(HA,yaw=.15*s_(t*1.6),mw=.32) if d>.3 or t<g0-.55 else A(SCARE,U=.08,D=.02),A(SCARE,cl=.4) if d<.3 else A(WORRY),A(LAUGH) if d>.3 else A(CALM),inn if d<.3 else A(GRIN),sp=1.,low=du*1.5,bag=1)
    if 0<q<=.42: K=mx(2.6,.33,q**.55);Y=mx(-260,430,q**.7);f=ov(f,on(T(960,Y,K),most_d))
    return linii(f,t,960,480,30,.18)
# ---------- глава 5: заправка
ZA=lambda z=1.,cx=960,cy=540:zf(M('zapravka',1.55,.96,1.12),z,cx,cy)
RZ=dict(rim=(255,190,120),rk=.9,tn=(1.05,.98,.96))
def pyl(f,t):
    return ov(f,lambda c:[(c.new_path(),c.arc((q[0]*W+t*30*(1+q[1]))%W,300+q[2]*640,2+3*q[3],0,7),c.set_source_rgba(1,.85,.6,.35),c.fill()) for q in RS])
def mash(f,t,x,y,k): CV['car']=1.;T_=T(x,y,k);f=shad(f,[(x,y,600*k,40*k,.6)]);f=g1.ov(f,on(T_,car_zad,0,0));f=ov(f,on(T_,car_kresla));f=g1.ov(f,on(T_,car_pered,0,0,0));return g1.ov(f,on(T_,cvety,0))
def ryd(f,t,g,X=(520,850,1130,1470),y=960,r=150,st=0,ex={}):
    for n,x in zip(('us','in','br','au'),X): f=shad(f,[(x,y,r,r*.17,.5)]);f=B(f,n,g[n],t,x,y,r*(1.05 if n=='us' else 1),rot=.02*s_(t*2+x),h=4*abs(s_(t*2.6+x)),S=ST(t+x,.6),**dict(RZ,**ex.get(n,{})))
    return f
def z1(t,a,b):
    u=t-a;f=mash(pyl(ZA(mx(1.0,1.07,ss(u,0,7)),900,560),t),t,330,800,.42);w=ss(t,AT[51]-.1,AT[51]+.1);g=dict(us=tk(A(SUS,U=.18,D=.16,yaw=.25*s_(t*.8),px=.4*s_(t*.8),mw=.2),50,t,.02,.32),br=A(WORRY,px=-.5),au=A(SMI,yaw=-.2,px=-.4));g['in']=tk(A(SUS,yaw=mx(-.2,.25,w),px=mx(-.4,.5,w)),51,t,.02,.28);return ryd(f,t,g)
def kp(n,g,t,k=1.,y=1060,x=960,r=330,z=1.5,cx=1100,**kw): f=razmyt(pyl(ZA(z,cx,600),t),3);return B(f,n,g,t,x,y,r,rot=.02*s_(t*2.4),S=ST(t,.6),**dict(RZ,**kw))
def z2(t,a,b): return kp('br',tk(A(SCARE,U=.28,D=.25,yaw=-.15*s_(t*9),px=.5*s_(t*11),mw=.2),52,t,.03,.40),t)
def z3(t,a,b): u=t-a;f=kp('in',tk(A(SUS,yaw=.28,px=.6,U=.15,D=.15),53,t,.02,.30),t,x=860,r=mx(320,345,ss(u,0,3)));return comp(f,put(np.zeros((H,W,4),np.float32),KU,1330+14*s_(t*8)*(say(53,t)),760,1.35,-1.45),.4,8)
def z4(t,a,b): p=ss(t,AT[54]+DL[54]+.15,AT[54]+DL[54]+.35);return kp('au',tk(blink(A(CALM,U=.22,D=.18,by=-.44,yaw=-.12,px=-.3,mw=.18),t,.3),54,t,.0,.26),t,cx=1250)
def z5(t,a,b): f=kp('us',tk(A(SUS,U=.15,D=.15,yaw=.1,px=.3,mw=.2),55,t,.02,.32),t,r=mx(330,372,ss(t,a,b)),y=1080);return f
def ruki(f,t,X,n,q): 
    for x,on_ in zip(X,n):
        if on_>0: f=comp(f,put(np.zeros((H,W,4),np.float32),KU,x+100,mx(960,560,on_)+(5*s_(t*24) if on_<1 or x==X[2] else 0),.72,.2),.35,6)
    return f
def z6(t,a,b):
    u=t-a;X=(480,790,1080,1500);h1_=ss(t,AT[56]+.35,AT[56]+.6);h2=ss(t,end(56)-.15,end(56)+.1);g=dict(us=tk(A(SUS,U=.17,D=.15,yaw=.15,px=.4),56,t,.02,.28),br=A(WORRY,U=.25,D=.22,px=.7*s_(t*3),yaw=.2*s_(t*3)),au=A(WORRY,yaw=-.28,px=-.6,U=.23));g['in']=A(SUS,yaw=.3,px=.6);f=mash(pyl(ZA(1.05,900,560),t),t,330,800,.42);f=ryd(f,t,g,X);f=ruki(f,t,X,(h1_,h2,0,0),0);return zagl(f,t,end(56)+.1,'KEEP HIM OR KICK HIM?',150,96,5.)
def z7(t,a,b):
    X=(480,790,1080,1500);h3=ss(t,end(57)-.1,end(57)+.35)*.94;g=dict(us=A(SUS,U=.17,yaw=.1,px=.5),br=tk(A(WORRY,U=.14,D=.03,by=-.40,yaw=.1,mw=.18),57,t,.0,.24),au=A(WORRY,yaw=-.28,px=-.6,U=.24,D=.20,by=-.46));g['in']=A(CALM,yaw=.2,px=.4,by=-.3);f=mash(pyl(ZA(1.05,900,560),t),t,330,800,.42);f=ryd(f,t,g,X);f=ruki(f,t,X,(1.,1.,h3,0),0);return zagl(f,t,S_['z6'][1]-1.,'KEEP HIM OR KICK HIM?',150,96,3.)
def z8(t,a,b):                                                      # отдаёт шляпу
    u=t-a;g0=AT[58]+DL[58]*.42;q=ss(t,g0,g0+.55);f=razmyt(pyl(ZA(1.35,1150,600),t),2.5);f=B(f,'br',A(WORRY,U=.24,D=.20,yaw=.25,px=.6,py=-.2,mw=.12),t,560,1030,270,rot=.02*s_(t*3),S=ST(t,.4),**RZ);au_=tk(A(SMI,U=.19,D=.13,by=-.42,bt=-.14,yaw=-.28,px=-.55,mw=.22),58,t,.0,.26)
    if t<g0: return B(f,'au',au_,t,1340,1030,275,rot=.02*s_(t*2),S=ST(t,.6),**RZ)
    with bez('au'): f=B(f,'au',au_,t,1340,1030,275,rot=.02*s_(t*2),S=ST(t,.0),**RZ)
    x,y=mx(1340,560,q),mx(545,530,q)-220*s_(math.pi*q);f=shlyapa(f,x,y,.93,-.12*q+.25*s_(math.pi*q));return comp(f,put(np.zeros((H,W,4),np.float32),KU,x+170,y+10,.9,-.3),.35,8) if q<1 else f
def z9(t,a,b):                                                      # остаётся один на дороге
    u=(t-a)/(b-a);e=1-(1-u)**1.7;f=pyl(ZA(mx(1.5,1.02,e),mx(1120,1000,e),600),t);r=mx(250,34,e);x,y=mx(1050,1090,e),mx(1010,668,e);f=shad(f,[(x-r*.6,y,r*1.6,r*.16,.5)])
    with bez('au'): f=B(f,'au',A(SMI,U=.19,D=.11,by=-.42,bt=-.16,mw=.22,mc=.04),t,x,y,r,rot=.03*s_(t*2),S=ST(t,.0),**RZ)
    f=comp(f,put(np.zeros((H,W,4),np.float32),KU,x+r*1.05,y-r*1.35,r/330,.35*s_(t*6)),.3,5);X=mx(-200,2100,(u*1.1)%1.2);Y=880-70*abs(s_(u*13))
    def pk(c): c.translate(X,Y);c.rotate(u*16);[(c.new_path(),c.arc(20*s_(i*2.1),20*math.cos(i*1.7),52-i*3,i,i+4.6),c.set_source_rgb(.62-.02*i,.42,.22),c.set_line_width(5),c.stroke()) for i in range(9)]
    return ov(f,pk)
def z10(t,a,b):                                                     # в машине без него
    CV['car']=1.;f=ZA(mx(1.75,1.0,ss(t,a-1,b+1)),1010,560+3*nz(t));f=razmyt(f,1.5);T_=T(960+8*s_(t*1.3),1250+4*s_(t*15),1.14,.008*s_(t*2));br=tk(A(WORRY,U=.21,D=.14,by=-.42,bt=-.2,py=.3,yaw=.05,mw=.18),59,t,.0,.24);us=tk(A(CALM,U=.19,D=.17,by=-.38,yaw=.1,px=.3,mw=.22,mc=.03) if t>AT[60]-.1 else A(CALM,py=.2),60,t,.0,.28)
    if t>end(60)+.15: us=A(WORRY,U=.20,D=.18,px=-.6,yaw=-.2)
    s0=g1.B;g1.B=bezB('au');CV['br_h']=1;f=krew(f,t,T_,us,br,CALM,A(CALM,by=-.38,py=.3,yaw=-.2),sp=.5,low=.001);g1.B=s0;f=g1.ov(f,on(T_,cvety,t));X,Y=T_.p(203,-394-300);return shlyapa(f,X,Y-24,.60*1.14,.10+.03*s_(t*3))
F={k:globals()[k] for k in S_};T2=R[-1][2]
def hudf(t):
    m=4431588-1e6*(t>S_['b3'][1]-.12);n3=S_['h1'][0];live=np.interp(t,[0,10,20,30,T2],[640000,910000,1310000,1822000,3140000]);return (3 if t>=n3 else 2),(n3 if t>=n3 else -9),m,live
frame=kadr(R,F,hudf)
if __name__=='__main__':
    if len(ARZ)<3: print([(n,round(a,2),round(b,2)) for n,a,b in R])
    glav(frame,T2,0.)
