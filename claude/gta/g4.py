# g4.py — пляж, отель, бассейн, мост
from gl5 import *
R=plan([('p1',[1.8,61,.3,62,.5]),('p2',[.3,63,.6]),('p3',[1.1,64,.5]),('p4',[.1,65,.3]),('p5',[.1,66,.3]),('o1',[.4,67,.3]),('o2',[.2,68,.5]),('o3',[.7,69,1.5]),('o4',[.5,70,1.4]),('o5',[.9,71,1.0]),
 ('m1',[1.6,72,.25]),('m2',[.35,73,.55]),('m3',[.1,74,.25]),('m4',[.35,75,.5]),('m5',[.35,76,1.2]),('m6',[.7,77,.7]),('m7',[.2,78,.5]),('m8',[.7,79,.9]),('m9',[1.0,80,.3]),('m10',[.05,81,.25]),('m11',[.15,82,1.7])])
S_={n:(a,b) for n,a,b in R}
PL=lambda z=1.,cx=960,cy=540:zf(M('plyazh',1.75,.95,1.10),z,cx,cy)
RP=dict(rim=(255,250,220),rk=.55,tn=(1.03,1.,.98))
def hatB(f,x,y,r,an=0.): return shlyapa(f,x,y-1.72*r,r/280,an)
def p1(t,a,b):
    u=t-a;f=PL(mx(1.12,1.0,ss(u,0,3)),960,560);D=((430,'us',61,'#ff5f9c'),(970,'in',62,'#3fb8ff'),(1510,'br',0,'#ffd23a'))
    for x,n,l,cl in D:
        f=shad(f,[(x,1000,270,30,.45)]);f=ov(f,on(T(x,1000,1.02),lezhak,cl));y=1000-104;g=A(GRIN,yaw=.05*s_(t),mw=.26) if n!='br' else A(WORRY,U=.21,D=.15,px=.5*s_(t*1.3),mw=.14)
        if l: g=tk(g,l,t,.02,.30)
        f=B(f,n,g,t,x,y,158,rot=-.06+.03*s_(t*1.7+x),S=ST(t,.4),post=(lambda c,X,Y,R_:ochki(c,X,Y,R_)) if n!='br' else None,**RP)
        if n=='br': f=hatB(f,x,y,158,.05)
    return ov(ov(f,on(T(700,930,.8),kokteil,t)),on(T(1240,930,.8),kokteil,t))
def p2(t,a,b):
    u=t-a;f=razmyt(PL(1.25,1050,600),1.5);dr=ss(t,end(63),b)*3;q=ss(t,AT[63]+DL[63]*.45,AT[63]+DL[63]*.75);f=shad(f,[(1300,1000,320,36,.4)]);f=ov(f,on(T(1300+dr*3*s_(t*60),1000,1.25),zamok,t,dr));Y=1000-300*1.25-10;f=ov(f,lambda c:(c.translate(1300+dr*3*s_(t*60),Y+128),c.scale(140,140),furazhka(c,.03*s_(t*2)*(1+dr))))
    br=tk(A(WORRY,U=.27,D=.24,yaw=.32,px=.8,py=mx(.1,-.35,q),mw=.18),63,t,.0,.28);f=B(f,'br',br,t,470,1040,250,rot=.02*s_(t*2),S=ST(t,.4),**RP);f=hatB(f,470,1040,250,.05);return cam(f,mx(1,1.10,q),mx(960,1080,q),580)
PES=np.random.default_rng(31).uniform(0,1,(60,5))
def pesok(f,x,y,t,t0,k=1.):
    d=t-t0
    if not 0<=d<1.4: return f
    return ov(f,lambda c:[(c.new_path(),c.arc(x+(q[0]-.5)*1500*d*k,y-(500+900*q[1])*d*k+1500*d*d,(9+26*q[2])*k*max(0,1-d/1.4),0,7),c.set_source_rgba(1,.80-.2*q[3],.50-.15*q[3],.95),c.fill()) for q in PES])
def p3(t,a,b):                                                      # встаёт из песка, за ним спецназ с утками
    u=t-a;g0=a+.12;q=1-(1-min(1,max(0,t-g0)/.4))**3;dx,dy=udar(t,g0,20,5);f=PL(1.08,960+dx,560+dy)
    for i,(x,n) in enumerate(zip((330,1590,1370),SW)):
        s=1-(1-min(1,max(0,t-g0-.45-i*.12)/.3))**3
        if s>0: f=spec(f,n,A(SUS,U=.17,D=.16,px=(960-x)/900),t,x,mx(1300,880,s),128,**RP);f=pesok(f,x,880,t,g0+.45+i*.12,.6)
    f=B(f,'de',blink(tk(A(CALM,U=.155,D=.15,by=-.25,bt=.05,mc=-.06,mw=.18),64,t,.02,.30),t,.3),t,960,mx(1560,1020,q),262,rot=.015*s_(t*2.4),S=ST(t,.3),**RP)
    f=ov(f,lambda c:(c.move_to(500,1100),c.curve_to(620,990,760,1010,960,985),c.curve_to(1160,1010,1300,990,1420,1100),c.close_path(),fs(c,lin(0,980,0,1080,[(0,'#ffe0a0'),(1,'#d8a05a')]),8,'#a8703a')));f=pesok(f,960,960,t,g0,1.2);k=ss(t,AT[64]-.2,AT[64]+.05)
    if k>0: X,Y=1330,mx(1250,690,k);f=ov(f,on(T(X,Y,1.15,.10+.05*s_(t*5)),lambda c:(rr(c,-70,-120,140,250,34),fs(c,lin(-70,0,70,0,[(0,'#ffd23a'),(1,'#ff8a1a')]),9),rr(c,-40,-172,80,58,12),fs(c,'#ffffff',8),nadpis(c,'SPF',0,10,56,(1,1,1),(.8,.3,.05),.12),nadpis(c,'50',0,82,72,(1,1,1),(.8,.3,.05),.10))));f=comp(f,put(np.zeros((H,W,4),np.float32),KU,X-70,Y+60,.95,.2),.35,8)
    return f
def p4(t,a,b): u=t-a;f=razmyt(PL(1.6,900,600),4);z=mx(.9,1.25,ss(u,0,.35));f=B(f,'br',tk(A(SCARE,U=.31,D=.29,mw=.27),65,t,.07,.46),t,960,1130,330*z,rot=.03*s_(t*17),S=ST(t,1.),**RP);return linii(hatB(f,960,1130,330*z,.05+.04*s_(t*9)),t,960,560,30,.30)
def p5(t,a,b): f=razmyt(PL(1.4,1100,600),3);f=B(f,'us',tk(A(SCARE,U=.24,D=.22,yaw=.2,px=.5,by=-.36,bt=.1,mw=.28),66,t,.07,.46),t,820,1060,300,rot=-.06+.04*s_(t*13),S=ST(t,1.4),**RP);return comp(f,put(np.zeros((H,W,4),np.float32),KU,1220+16*s_(t*13),700,1.4,-1.3),.4,8)
OT=lambda z=1.,cx=960,cy=540:zf(M('otel',1.12,.95,1.05),z,cx,cy)
def edut(f,t,bx,by,k,g,towel=0,sp=1.):                                 # три мотоцикла рядом
    for n,x,dy,cl in(('in',bx[1],-40,'#ff9a2a'),('br',bx[2],-20,'#2ab86a'),('us',bx[0],20,'#ff3f9e')): f=motoB(f,n,g[n],t,x+26*s_(t*2+x)*sp,by+dy,k*(1-.0004*abs(dy)),.05*s_(t*2+x+1)*sp,cl,hat=n=='br',post=(lambda c,X,Y,R_:(c.save(),c.translate(X,Y-R_*2.25),c.rotate(.2),polot(c,t),c.restore())) if towel and n=='in' else None)
    return f
def chemod(c,x,y,k,a,cl):
    c.save();c.translate(x,y);c.rotate(a);c.scale(k,k);rr(c,-90,-60,180,120,18);fs(c,cl,9);rr(c,-30,-86,60,34,12);c.set_source_rgb(*hx('#17131f'));c.set_line_width(12);c.stroke();[(c.rectangle(q-9,-60,18,120),fs(c,'#ffe0a0',5)) for q in(-50,50)];c.restore()
def letit(f,t,t0,x,y,n=14):                                          # чемоданы в камеру
    d=t-t0
    if not 0<d<1.6: return f
    def fn(c):
        for i in range(n): q=PES[i];z=1/max(.14,1-(.3+.9*q[0])*d);X=x+(q[1]-.5)*900*d*z;Y=y+((q[2]-.75)*900*d+800*d*d)*z;chemod(c,X,Y,.42*z,q[3]*6+(q[4]-.5)*9*d,('#e8323a','#3a7ad8','#2ab86a','#a85ad8')[i%4]) if z<6.5 else None
    return ov(f,fn)
def o1(t,a,b):
    u=t-a;f=OT(1.25-.25*ss(u,0,2.4),960,560);k=mx(.42,.80,ss(u,0,.8));m=lambda x:960+(x-960)*k/.8;g=dict(us=A(HA,mw=.3),br=A(SCARE,cl=.3),);g['in']=tk(A(WORRY,yaw=.35*s_(t*4),px=.7*s_(t*4),mw=.24),67,t,.04,.38);f=edut(f,t,(m(960),m(1480),m(440)),mx(760,1050,ss(u,0,.8)),k,g,t>AT[67]+DL[67]*.55);f=letit(f,t,a+.55,560,820);f=dym(f,560,900,t,a+.55,8,1.2);return linii(f,t,960,480,24,.18)
def o2(t,a,b):
    u=t-a;dx,dy=sh(t,.7);f=OT(1.12,960+dx*2,540+dy);f=[f:=spec(f,n,A(SUS,U=.17),t,x,760+10*abs(s_(t*9+i)),92,rot=.08*s_(t*9+i)) for i,(n,x) in enumerate(zip(SW,(560,1360,1140)))][-1];us=tk(A(HA,yaw=.08,mw=.34),68,t,.05,.44);g=dict(us=us,br=A(SCARE,cl=.24+.12*abs(s_(t*9))));g['in']=A(GRIN,yaw=-.2);f=edut(f,t,(960,1520,400),1130,mx(.92,1.0,ss(u,0,1.6)),g,1)
    q=(t-end(68)+.5)/.9
    if 0<q<1: X,Y=mx(1150,1500,q),mx(760,1300,q*q)-420*s_(math.pi*q*.8);f=ov(f,on(T(X,Y,1.2,q*9),lambda c:(c.arc(-40,0,34,0,7),c.set_source_rgb(1,.8,.25),c.set_line_width(18),c.stroke(),c.rectangle(-8,-9,110,18),fs(c,'#ffd23a',5),c.rectangle(70,8,16,28),fs(c,'#ffd23a',5),rr(c,-150,-40,80,80,10),fs(c,'#e8323a',6),nadpis(c,'101',-110,14,38))))
    return linii(f,t,960,480,24,.18)
BAS=lambda z=1.,cx=960,cy=540:zf(M('bassein',1.55,.93,1.10),z,cx,cy)
def krugi(c,t,x,y,k,cl): c.save();c.translate(x,y+5*s_(t*2+x));c.scale(k,k*.36);c.new_path();c.arc(0,0,150,0,7);c.new_sub_path();c.arc_negative(0,0,70,0,-6.2832);c.set_fill_rule(1);fs(c,cl,14);[(c.new_path(),c.arc(0,0,110,i*1.047,i*1.047+.5),c.set_source_rgb(1,1,1),c.set_line_width(60),c.stroke()) for i in range(0,6,1) if i%2]if 1 else 0;c.set_fill_rule(0);c.restore()
def o3(t,a,b):                                                      # по надувным кругам через бассейн
    u=t-a;f=BAS(1.03,960,540);KX=(330,680,1030,1380,1730);f=ov(f,lambda c:[krugi(c,t,x,800,1.05,('#ff5f9c','#ffd23a','#3fb8ff','#ff8a2a','#a85ad8')[i]) for i,x in enumerate(KX)])
    for n,dl,cl in(('us',0,'#ff3f9e'),('in',.45,'#ff9a2a'),('br',.95,'#2ab86a')):
        s=(u-dl)/2.0;x=mx(-260,2200,s);j=((x-330)/350);h=175*abs(s_(math.pi*j)) if -0.2<j<4.2 else 0;y=815-h;an=-.22*math.cos(math.pi*(j%1)) if h else 0
        if -260<x<2200:
            T_=T(x,y,.62,an);f=ov(f,on(T_,motoS,t,cl));g=A(HA,yaw=.35,px=.6) if n=='us' else A(WORRY,yaw=.35,px=.6) if n=='in' else tk(A(SCARE,U=.30,D=.28,yaw=.25,px=.4,mw=.27),69,t,.07,.46);X,Y=T_.p(-60,-205);f=B(f,n,g,t,X,Y,105,rot=an,S=ST(t,2.),**RP)
            if n=='br': f=hatB(f,X,Y,105,an-.12)
            for i in range(5): f=vspl(f,KX[i],800,t,a+dl+(KX[i]+260)/2460*2.0)
    if u>1.9:
        for i,n in enumerate(SW): f=spec(f,n,A(SUS,px=.7,yaw=.35),t,-230-i*250+(u-1.9)*820,905+8*s_(t*9+i*2),112,rot=.09*s_(t*10+i*2),**RP)
    return f
def vspl(f,x,y,t,t0):
    d=t-t0
    if not 0<=d<.6: return f
    return ov(f,lambda c:[(c.new_path(),c.arc(x+(q[0]-.5)*620*d,y-(260+420*q[1])*d+1300*d*d,(5+13*q[2])*(1-d/.6),0,7),c.set_source_rgba(.85,.98,1,.95),c.fill()) for q in PES[:22]])
def o4(t,a,b):                                                      # Германия: не бегать!
    u=t-a;f=BAS(1.25,1100,640);w=ss(t,end(70)-.1,b);x=mx(560,760,ss(u,.0,.5));f=[f:=spec(f,n,A(CALM,U=.17,D=.16,px=.6,yaw=.3) if t>AT[70]+.3 else A(SUS,px=.6,yaw=.3),t,mx(-160+i*0,1180-i*260,0)*0+mx(-300-i*230,1330+300-i*280,ss(u,0,.9))+w*(90+20*i),1010-12*abs(s_(t*3.2+i)) if t>AT[70]+.3 else 1010-40*abs(s_(t*11+i)),120,rot=.05*s_(t*(3.2 if t>AT[70]+.3 else 11)+i),**RP) for i,n in enumerate(SW)][-1];g=tk(A(CALM,U=.17,D=.16,by=-.22,bt=.10,mc=-.08,mw=.20,yaw=.25,px=.5),70,t,.05,.42);f=B(f,'de',g,t,430,1050,225,rot=.02*s_(t*3),S=ST(t,.3),**RP);f=comp(f,put(np.zeros((H,W,4),np.float32),KU,700,660+12*s_(t*9)*say(70,t),1.05,-1.4),.4,8);return f
def o5(t,a,b):
    u=t-a;f=zf(M('doroga',1.2),1.12+.08*u/3,960,500);f=razmyt(f,2);q=ss(u,.35,.8);T_=T(960,1180,1.0,.01*s_(t*2));f=shad(f,[(960,1180,200,26,.5)]);f=ov(f,on(T_,motoZ,0,'#2ab86a'));X,Y=T_.p(0,-352);f=B(f,'br',tk(A(WORRY,U=.20,D=.10,by=-.42,bt=-.22,py=.6*q,mw=.18),71,t,.0,.24),t,X,Y,205,rot=.02*s_(t*2),S=ST(t,.4));f=ov(f,on(T_,motoR,t));hx1,hy1=mx(X,X,q),mx(Y-1.72*205,Y+95,q);f=shlyapa(f,hx1,hy1,mx(205/280,.66,q),.05*s_(t*2));b_=np.zeros((H,W,4),np.float32);[b_:=put(b_,KU,mx(X+sg*196,X+sg*175,q),mx(Y-76,hy1+16,q),.62,sg*-.4,None,-sg) for sg in(-1,1)];return comp(f,b_,.35,6)
# ---------- мост
MO=lambda z=1.,cx=960,cy=540:zf(M('most',1.12,1.06),z,cx,cy)
def GB(us,br,inn): return {'us':us,'br':br,'in':inn}
def m1(t,a,b): u=t-a;dx,dy=sh(t,.6);f=MO(1.35-.10*u,960+dx,560+dy);g=GB(A(HA),A(WORRY,U=.2),tk(A(GRIN,yaw=-.1,U=.23,mw=.28),72,t,.04,.42));return linii(edut(f,t,(960,1490,430),1110,.92,g),t,960,520,28,.18)
def tanki(f,t,n,u,fl=0):
    for i,(x,k,y) in enumerate(((960,.62,790),(560,.52,745),(1360,.52,745),(250,.95,960),(1680,.95,960))[:n]): f=shad(f,[(x,y,330*k,36*k,.6)]);f=ov(f,on(T(x+3*s_(t*31+i),y+2*s_(t*37+i),k*mx(.9,1.05,ss(u,0,1.6))),tank,t));f=gl(f,lambda c:(c.arc(x,y-430*k,60*k,0,7),c.set_source_rgb(*((1,.1,.15) if s_(t*21)>0 else (.15,.35,1))),c.fill()),50*k+10,.7)
    return f
def m2(t,a,b): u=t-a;s2=ss(t,AT[73]-.15,AT[73]);f=tanki(MO(1.05),t,3,u);f=B(f,'br',tk(A(WIDE,U=.28,D=.25,mw=.16,yaw=-.35,px=-.6,lid=0),73,t,.0,.20),t,1500,mx(1500,1110,s2),215,S=ST(t,.3));return hatB(f,1500,mx(1500,1110,s2),215,.05)
def bok2(f): return f[:,::-1].copy()
def m3(t,a,b): f=razmyt(bok2(MO(1.4,900,560)),3);f=B(f,'us',tk(A(HA,yaw=.15*s_(t*2),U=.19,mw=.28),74,t,.02,.32),t,960,1070,310,rot=.03*s_(t*3),S=ST(t,.7));return f
def m4(t,a,b): u=t-a;s2=ss(t,AT[75]-.15,AT[75]);f=tanki(bok2(MO(1.05)),t,5,u);f=B(f,'br',tk(A(SCARE,U=.31,D=.29,mw=.16,yaw=.0,cl=.1),75,t,.0,.24),t,960,mx(1600,1140,s2),235,rot=.03*s_(t*31),S=ST(t,.6));return hatB(f,960,mx(1600,1140,s2),235,.05+.03*s_(t*31))
def shir(t,z=1.,cx=960,cy=540,tri=1,sh_=0):                             # общий вид разведённого моста
    f=M('most2',1.12,1.05)
    for sg in(-1,1): f=ov(f,on(T(960+sg*800,664,.19),tank,t))if 1 else f
    if tri:
        for i,(n,x,y) in enumerate((('us',868,520),('in',820,546),('br',772,572))): f=B(f,n,A(SCARE,cl=.2),t,x,y,25,rot=-.4+.1*s_(t*9+i))
    return zf(f,z,cx,cy)
def m5(t,a,b): u=t-a;q=ss(t,end(76)-.1,end(76)+.25);f=shir(t,mx(1.,1.30,ss(u,1.2,3.4)),mx(960,900,ss(u,1.2,3.4)),560) if q>0 else None;f0=None if q>=1 else razmyt(MO(1.3,960,560+16*s_(t*30)),2);f0=B(f0,'in',tk(A(SCARE,U=.29,D=.27,mw=.26,yaw=.2),76,t,.07,.46),t,960,1080,300,rot=.10+.05*s_(t*23),S=ST(t,1.5)) if f0 is not None else None;return f if f0 is None else f0 if f is None else f0*(1-q)+f*q
def m6(t,a,b): u=t-a;f=razmyt(shir(t,1.7,820,560,0),3);f=B(f,'us',tk(A(WORRY,U=.23,D=.21,by=-.42,bt=-.15,yaw=-.1+.2*ss(u,.8,1.4),px=-.4+.8*ss(u,.8,1.4),mw=.18),77,t,.0,.26),t,960,1060,mx(290,325,ss(u,0,3)),rot=.02*s_(t*1.5),S=ST(t,1.2));return f
def m7(t,a,b):
    u=t-a;f=MO(1.05);f=tanki(f,t,3,1.6);T_=T(960,1210,1.55);f=ov(f,on(T_,tank,t));X,Y=960,1210-440*1.55+20;f=B(f,'de',blink(tk(A(CALM,U=.16,D=.15,by=-.26,mc=.02,mw=.18,yaw=.3,px=.3),78,t,.02,.30),t,.3),t,X,Y,150,rot=.02*s_(t*2),S=ST(t,.3));f=ov(f,on(T(X+190,Y-95,.8,-.06),rupor));f=comp(f,put(np.zeros((H,W,4),np.float32),KU,X+165,Y-26,.6,.2),.35,6);q=ss(t,AT[78]+DL[78]*.5,AT[78]+DL[78]*.65)
    def lenta(c):                                                    # столбики с лентой для очереди
        for i in range(5): x=240+i*360;y=mx(1500,1060,q);c.rectangle(x-9,y-190,18,190);fs(c,'#ffd23a',6);c.new_path();c.arc(x,y-200,20,0,7);fs(c,'#ffd23a',6);(c.move_to(x,y-180),c.curve_to(x+90,y-110,x+270,y-110,x+360,y-180),c.set_source_rgb(*hx('#17131f')),c.set_line_width(24),c.stroke_preserve(),c.set_source_rgb(*hx('#e8323a')),c.set_line_width(14),c.stroke()) if i<4 else None
    return ov(f,lenta) if q>0 else f
def m8(t,a,b): u=t-a;f=razmyt(shir(t,1.7,800,560,0),3);f=B(f,'br',tk(A(WORRY,U=.20,D=.08,by=-.42,bt=-.22,mw=.18,py=.3),79,t,.0,.24),t,960,1080,300,rot=.02*s_(t*1.6),S=ST(t,.8));f=hatB(f,960,1080,300,.05+.03*s_(t*1.6)+.05*ss(t,end(79)+.2,b)*s_(t*30));return f
RAU=dict(rim=(255,150,170),rk=.9)
def samAU(f,t,x,y,k,an,g,vv=1,lines=1):                                # самолёт с Австралией; vv=-1 — вверх ногами
    T_=T(x,y,k,an);s=on(T_,lambda c:(c.scale(1,vv),samS(c,t)));X,Y=T_.p(150,-130*vv)
    with bez('au'): f=B(f,'au',g,t,X,Y+(0 if vv>0 else 2*118*k*0),118*k,rot=an+(math.pi if vv<0 else 0),S=ST(t,0.),**RAU) if vv>0 else Bver(f,'au',g,t,X,Y,118*k,an)
    return ov(f,s)
def Bver(f,n,g,t,x,y,r,an):                                          # шар вниз головой: рисуем слой и поворачиваем
    m=int(r*2.4);b=np.zeros((H,W,4),np.float32);l=LY(n,g,t,960.,540.+r,r,S=ST(t,0.));lay_,x0,y0=l;h,w=lay_.shape[:2];M_=cv2.getRotationMatrix2D((960-x0,540-y0),180-math.degrees(an),1);M_[:,2]+=np.array([x-(960-x0),y+r*.92-(540-y0)]);q=cv2.warpAffine(lay_,M_.astype(np.float32),(W,H),flags=cv2.INTER_LINEAR);return f*(1-q[...,3:])+q[...,:3]*255
def m9(t,a,b):                                                      # пролетает под мостом вверх ногами
    u=t-a;g0=a+.15;q=(t-g0)/(b-g0);f=shir(t,mx(1.3,1.12,ss(u,0,2)),960,590);e=ss(q,0,1);x=mx(-500,1250,1-(1-min(1,max(0,q)*1.25))**2);y=770-90*s_(q*3)+10*s_(t*5);g=tk(A(LAUGH if t<AT[80]-.1 else GRIN,U=.22,mw=.32),80,t,.05,.44);f=ov(f,lambda c:[(c.new_path(),c.arc(x-420-i*70,y+10*s_(i),30+i*7,0,7),c.set_source_rgba(1,.9,.95,.40*(1-i/9)),c.fill()) for i in range(9)]);return linii(samAU(f,t,x,y,.72,.03*s_(t*3),g,-1),t,960,600,20,.2)
def m10(t,a,b): f=razmyt(shir(t,1.7,800,560,0),3);f=B(f,'br',tk(A(LAUGH,U=.27,D=.22,by=-.48,mw=.34),81,t,.07,.46),t,960,1080-60*abs(s_(t*9)),310,rot=.06*s_(t*9),S=ST(t,2.));return linii(hatB(f,960,1080-60*abs(s_(t*9)),310,.05+.08*s_(t*9)),t,960,560,28,.28)
def m11(t,a,b):                                                     # прыжок в самолёт
    u=t-a;g0=end(82)-.35;f=shir(t,1.32,1010,540,0);x=mx(-300,1500,ss(t,a,g0+.9)) if t<g0+.9 else mx(1500,2300,((t-g0-.9)/.8)**1.6);x=mx(-420,1330,ss(t,a+.1,g0+.7))+900*max(0,t-g0-1.25)**1.5*1.2;y=760-260*ss(t,g0+1.1,b)+10*s_(t*5)
    with bez('au'): pass
    X0=[(838,500),(780,535),(720,570)];D=[]
    for i,(n,(x0,y0)) in enumerate(zip(('us','in','br'),X0)):
        d=(t-g0-i*.12)/.95;tx,ty=x+[-20,-110,-200][i]*.8,y-118
        if d>=1: D.append((n,tx,ty,64,0,i))
        elif d<=0: D.append((n,x0,y0-(10*abs(s_(t*9+i))),64,-.35,i))
        else: D.append((n,mx(x0,tx,d),mx(y0,ty,d)-330*s_(math.pi*d),64,6.283*d,i))
    for n,X,Y,r,an,i in D:
        g=tk(A(HA,by=-.42,mw=.32),82,t,.06,.46) if n=='us' else A(SCARE,cl=.4);f=B(f,n,g,t,X,Y,r,rot=an,S=ST(t,2.),**RAU)
        if n=='br' and abs(an)<.4: f=hatB(f,X,Y,r,an)
    T_=T(x,y,.80,-.10*ss(t,g0+.9,b));f=samAU(f,t,x,y,.80,-.10*ss(t,g0+.9,b),A(LAUGH,yaw=-.2),1);return f
F={k:globals()[k] for k in S_};T2=R[-1][2]
def hudf(t):
    n4=S_['p3'][0]+.55;n5=S_['m2'][0];zv,new=(5,n5) if t>=n5 else (4,n4) if t>=n4 else (3,-9);return zv,new,3431588-(t>S_["o1"][0]+.55)*31000-(t>S_["m1"][0])*2,np.interp(t,[0,20,37.23,37.24,60,T2],[3240000,5100000,7081500,7600000,9800000,12400000])
frame=kadr(R,F,hudf)
if __name__=='__main__':
    if len(ARZ)<3: print([(n,round(a,2),round(b,2)) for n,a,b in R])
    glav(frame,T2,0.)
