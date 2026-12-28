# g5.py — самолёт, дождь из денег, разгадка, финал
from gl5 import *
R=plan([('a1',[.8,83,.3,84,.5]),('a2',[.35,85,.3]),('a3',[.5,86,.35]),('a4',[3.6]),('a5',[.4,87,.7]),('a6',[.5,88,3.2]),('r1',[.6,89,.35]),('r2',[.15,90,.35]),('r3',[.05,91,.25]),('r4',[.15,92,.9]),('r5',[4.2]),('r6',[.15,93,.25]),('r7',[.2,94,.5]),
 ('i1',[1.4,95,.3]),('i2',[.05,96,1.3]),('i3',[.6,97,.45]),('i4',[.35,98,.45]),('i5',[.3,99,.9]),('i6',[.9,100,.8]),('i7',[.5,101,.3]),('i8',[.7,102,.9]),('i9',[3.6]),('i10',[2.4]),('i11',[9.])])
S_={n:(a,b) for n,a,b in R}
RK=dict(rim=(255,170,120),rk=.8)
def ekS(f,t,T_,us,br,au,inn,kv=1,kop=0.,ey=0.,bag=1,sp=1.,sv=0,low=0):  # экипаж самолёта, вид спереди. au без шляпы, шляпа у Бразилии
    k=T_.k;f=ov(f,on(T_,samZ_z,t));j=lambda s:3*k*s_(t*17+s)*sp
    if kv: X,Y=T_.p(560,-520);f=ov(f,on(T(X,Y+j(5),.62*k,.06),kevin,kop,t,ey,1 if kop else 0))
    for n,g,u,v,r in(('in',inn,-400,-340,150),('br',br,170,-318,166),('us',us,-130,-318,176),('au',au,430,-335,158)):
        x,y=T_.p(u,v+j(u))
        if n=='au':
            with bez('au'): f=B(f,n,g,t,x,y,r*k,rot=T_.an+.03*s_(t*3+u),S=ST(t,0.),**RK)
        else: f=B(f,n,g,t,x,y,r*k,rot=T_.an+.03*s_(t*3+u),S=ST(t+u,1.6*sp+.4),post=(lambda c,a_,b_,r_:kamera(c,a_,b_,r_,t,sv)) if n=='us' and sv else None,**RK)
        if n=='br': f=shlyapa(f,x,y-1.72*r*k,r*k/270,.05+.05*s_(t*5))
    f=ov(f,on(T_,samZ_p,t))
    if bag: X,Y=T_.p(20,-420);f=ov(f,on(T(X,Y,.58*k,.05*s_(t*9)),meshok,t));f=comp(f,put(np.zeros((H,W,4),np.float32),KU,X+60*k,Y+44*k,.46*k,-.35),.4,6)
    return f
def kamera(c,Lx,Ly,R,t,on_=1):                                        # маленькая камера на шапке: красный огонёк
    pass                                                            # камера уже нарисована на шапке (gl.shapka_us)
def a1(t,a,b):
    s2=ss(t,AT[84]-.15,AT[84]+.1);f=nebo3(t,1.);T_=T(960+14*s_(t*.9),1080+12*s_(t*1.4),mx(.92,1.0,ss(t,a,b)),.02*s_(t*.9));us=tk(A(WORRY,U=.20,D=.12,by=-.42,bt=-.16,yaw=.35,px=.8,mw=.20),83,t,.0,.26);au=tk(A(LAUGH if t>AT[84] else SMI,yaw=-.2,px=-.5),84,t,.03,.36);return ekS(f,t,T_,us if t<end(83)+.2 else A(HA,yaw=.2),A(GRIN,yaw=.2),au,A(SMI,yaw=.2),kv=1,kop=.0,ey=.3,bag=1)
def a2(t,a,b):                                                      # Кевин ест мешок
    u=t-a;f=nebo3(t,1.);ch=abs(s_(t*8));X,Y=1230,650;f=ov(f,on(T(X+60,Y+140,1.05,.1*s_(t*14)),meshok,t));f=ov(f,on(T(1500,600+6*ch,1.55,.06*s_(t*8)),kevin,.25+.15*ch,t,-.6,1));f=ov(f,lambda c:[bill(c,X-60-260*((t*.9+i*.25)%1),Y+100-200*((t*.9+i*.25)%1),.45,t*5+i,.7) for i in range(4)]);return B(f,'in',tk(A(SCARE,U=.26,D=.23,yaw=.32,px=.8,mw=.2),85,t,.02,.30),t,480,1060,280,rot=.02*s_(t*3),S=ST(t,1.6),**RK)
def rvan(c,t,x0,y0,d,n=60):                                         # взрыв купюр
    for i in range(n):
        q=OBL[i%26];w=PES[i%60];z=1/max(.12,1-(.2+1.*w[0])*d);X=x0+(w[1]-.5)*1500*d*z;Y=y0+((w[2]-.75)*1100*d+320*d*d)*z
        if z<7: bill(c,X,Y,.30*z,w[3]*6+(w[4]-.5)*9*d,.35+.65*abs(s_(t*7+i)))
PES=np.random.default_rng(31).uniform(0,1,(60,5))
def a3(t,a,b):
    u=t-a;g0=a+.32;dx,dy=udar(t,g0,26,5);f=nebo3(t,1.2);T_=T(960+dx,1120+dy,1.12,.0);br=tk(A(SCARE,U=.32,D=.30,mw=.30),86,t,.10,.54);f=ekS(f,t,T_,A(SCARE,cl=.45),br,A(WIDE,cl=.12),A(SCARE,cl=.4),kv=1,kop=.5 if t<g0 else 0.,ey=.2,bag=t<g0)
    if t>=g0: X,Y=T_.p(20,-420);f=ov(f,lambda c:rvan(c,t,X,Y,t-g0,60));f=ov(f,lambda c:rvan(c,t+5,X,Y,(t-g0)*.6,40));f=FL(f,max(0,1-(t-g0)/.1)*.5)
    return cam(f,mx(1,1.12,ss(t,g0,b)),1060,520)
def dozhd(f,t,n=70,k=1.,sd=0,y0=-100):                                 # падающие деньги
    R_=np.random.default_rng(17+sd).uniform(0,1,(n,6))
    def fn(c):
        for q in R_: z=.25+1.0*q[0]**2;y=((q[1]+t*(.10+.12*z))%1)*(H+260)-130;x=q[2]*W+70*s_(t*(1+q[3])+q[4]*6);bill(c,x,y,.55*z*k,.6*s_(t*1.7+q[4]*9)+q[5]*6,.3+.7*abs(s_(t*(2+2*q[3])+q[5]*7)))
    return ov(f,fn)
def a4(t,a,b):                                                      # самолёт над городом, деньги сыпятся
    u=(t-a)/(b-a);f=zf(M('krysha',1.15),mx(1.02,1.16,u),960,560);f=dozhd(f,t,40,.6,1);x=mx(-300,2250,u);y=250+30*s_(t*2);T_=T(x,y,.42,-.04);f=ov(f,lambda c:[bill(c,x-120-(i*47)%900,y+40+((i*61+t*220)%800)*.9,.24,t*4+i,.7) for i in range(46) if x-120-(i*47)%900>-60]);f=ov(f,on(T_,samS,t));f=dozhd(f,t+4,26,1.2,2);return f
def a5(t,a,b): u=t-a;f=nebo3(t,.6);f=dozhd(f,t*.6,16,.5,3);T_=T(700,1230,1.35,.0);return ekS(f,t,T_,A(WORRY,px=.6,yaw=.2),tk(A(WORRY,U=.27,D=.25,by=-.40,mw=.16,px=0,py=.4),87,t,.0,.22),A(SMI,py=.5),A(WORRY,yaw=.2),kv=0,bag=0,sp=.4)
HAT['it']=('kolpak',260,362,.86,-.72);HAT['gb']=('kotelok',280,310,.90,-.70);HAT.pop('jp',None)
for q_ in('kolpak','kotelok','usy'): OD[q_]=ldo(q_)
TOLPA=(('jp',330),('it',610),('fr',1330),('gb',1610),('eg',180),('nz',1770),('ru',960))
def a6(t,a,b):                                                      # внизу все танцуют
    u=t-a;f=zf(M('doroga',1.2),mx(1.0,1.10,ss(t,a,b)),960,560);f=dozhd(f,t,44,.8,5)
    for i,(n,x) in enumerate(sorted(TOLPA,key=lambda q:abs(q[1]-960)*-1)):
        y=1000 if i%2 else 930;r=118 if i%2 else 100;h=70*abs(s_(t*6+i*1.1));f=shad(f,[(x,y,r,r*.17,.5)]);f=B(f,n,A(LAUGH if i%3 else GRIN,yaw=.3*s_(t*3+i),py=-.4),t,x,y,r,h=h,rot=.18*s_(t*6+i),S=ST(t+i,2.),hands=((-.95,-.55-.25*abs(s_(t*6+i)),.4,.9,1),(.95,-.55-.25*abs(s_(t*6+i+1)),-.4,.9,-1)),**RIC)
    return dozhd(f,t+9,22,1.5,6)
def bl(t,z,x,y): return razmyt(zf(nebo3(t,.7),1.02,960,540),1)
def r1(t,a,b):                                                      # Индия замечает огонёк
    u=t-a;f=nebo3(t,.8);z=ss(t,AT[89]+DL[89]*.35,AT[89]+DL[89]*.6);f=B(f,'us',A(HA,yaw=.2*s_(t),px=.3,py=-.2),t,1330,1080,330,rot=.02*s_(t*2),S=ST(t,.6),post=lambda c,x,y,r:kamera(c,x,y,r,t),**RK);X,Y=1330+.46*330,1080-330*1.88;f=gl(f,lambda c:(c.arc(X,Y,20+8*s_(t*8),0,7),c.set_source_rgb(1,.1,.15),c.fill()),40,1.3+.6*s_(t*8));f=B(f,'in',tk(A(SUS,U=.17,D=.17,yaw=.35,px=.8,py=-.35,mw=.2),89,t,.02,.30),t,470,1080,290,rot=.03,S=ST(t,.6),**RK);return cam(f,mx(1,1.75,z*(1-ss(t,end(89)+.05,b)*0)),mx(960,1330,z),mx(540,470,z))
def r2(t,a,b): f=nebo3(t,.8);x,y,r=960,1080,350;f=B(f,'us',tk(A(HA,yaw=-.1,U=.20,mw=.28),90,t,.03,.36),t,x,y,r,rot=.03*s_(t*3),S=ST(t,.6),post=lambda c,X,Y,R_:kamera(c,X,Y,R_,t),**RK);return gl(f,lambda c:(c.arc(x+.46*r,y-r*1.88,18,0,7),c.set_source_rgb(1,.1,.15),c.fill()),36,1.2+.6*s_(t*8))
def r3(t,a,b): f=nebo3(t,.8);z=mx(1.,1.12,ss(t,a,a+.2));f=B(f,'in',tk(A(SCARE,U=.31,D=.29,mw=.24),91,t,.08,.50),t,960,1100,330*z,rot=.03*s_(t*21),S=ST(t,1.4),**RK);return linii(f,t,960,560,26,.26)
def komm(f,t,a):                                                    # вокруг США всплывают сердечки и глаза эфира
    def fn(c):
        for i in range(16):
            q=(t*.45+i/16)%1;x=(300 if i%2 else 1620)+90*s_(t*2+i*2)+(i%5-2)*40;y=1100-1050*q;s=(34+10*(i%3))*(1-.3*q);c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(0,.9);c.curve_to(-1.5,-.2,-.8,-1.2,0,-.4);c.curve_to(.8,-1.2,1.5,-.2,0,.9);c.close_path();c.set_source_rgba(*((1,.25,.45) if i%3 else (1,.55,.8)),.95*(1-q));c.fill();c.restore()
    return ov(f,fn)
def r4(t,a,b):
    f=nebo3(t,.8);x,y,r=960,1090,340;f=komm(f,t,a);f=B(f,'us',tk(A(GRIN,U=.23,D=.18,mw=.34,yaw=.06*s_(t*3)),92,t,.05,.42),t,x,y-14*abs(s_(t*6)),r,rot=.05*s_(t*4),S=ST(t,1.),post=lambda c,X,Y,R_:kamera(c,X,Y,R_,t),**RK);q=ss(t,end(92)-.9,end(92)-.6);f=comp(f,put(np.zeros((H,W,4),np.float32),KU,1400,mx(1250,520,q),1.4,.35*s_(t*11)),.4,8);return f
def r5(t,a,b):                                                      # вспышки: США подмигивает в камеру в каждой главе
    u=t-a;f=nebo3(t,.4)*.45;L=[('k',129),('k',505)]+[tuple(q) for q in json.load(open(GD+'vsp/l.json'))]
    for i,(m,q) in enumerate(L):
        g0=.12+i*.55;s=ss(u,g0,g0+.16)
        if s<=0: continue
        im=KAD(q) if m=='k' else KG(m,q);x,y,an=((470,330,-.07),(1430,330,.06),(520,760,.05),(1400,770,-.05),(960,360,.02),(960,740,-.03))[i];k=(1.5-.5*s);f=kartinka(f,im,x,y,700*k,394*k,an);kx,ky=x-300*k,y-170*k;f=ov(f,lambda c:(rr(c,kx,ky,96,40,8),c.set_source_rgb(.92,.06,.16),c.fill(),c.arc(kx+18,ky+20,7,0,7),c.set_source_rgb(1,1,1),c.fill(),c.select_font_face('Anton'),c.set_font_size(27),c.move_to(kx+34,ky+31),c.show_text('LIVE')));f=FL(f,max(0,1-(u-g0)/.08)*.35)
    return f
def KG(m,q,_c={}):                                                  # кадр другой главы (готовый файл с диска)
    k=(m,q)
    if k not in _c: p=GD+'vsp/%s_%s.jpg'%(m,q);im=cv2.imread(p);_c[k]=im[...,::-1] if im is not None else KAD(75)
    return _c[k]
def r6(t,a,b):
    u=t-a;f=nebo3(t,.9)*np.array([1.05,.72,.72],np.float32);z=mx(1.,1.12,ss(u,0,.3));f=B(f,'br',tk(A(SCARE,U=.24,D=.24,by=-.22,bt=.22,mw=.30),93,t,.09,.52),t,960,1110,320*z,rot=.03*s_(t*31),S=ST(t,1.2),**dict(RK,tn=(1.18,.88,.86)));f=shlyapa(f,960,1110-1.72*320*z,320*z/280,.05+.05*s_(t*23))
    def par(c):
        for sg in(-1,1):
            for i in range(6): q=(t*1.8+i/6)%1;c.new_path();c.arc(960+sg*(330+260*q),620-60*q+16*s_(i*3),24+46*q,0,7);c.set_source_rgba(1,1,1,.6*(1-q));c.fill()
    return linii(ov(f,par),t,960,560,30,.28)
def r7(t,a,b):
    f=nebo3(t,.7)
    with bez('au'): return B(f,'au',tk(A(LAUGH,mw=.30),94,t,.03,.36),t,960,1090,330,rot=.05*s_(t*6),S=ST(t,0.),**RK)
# ---------- остров
OS=lambda z=1.,cx=960,cy=540:zf(M('ostrov',1.6,.96,1.10),z,cx,cy)
RO=dict(rim=(255,200,130),rk=.8,tn=(1.05,.99,.95))
def cetv(f,t,g,X=(360,720,1080,1440),y=970,r=150,st=0.,ph=0):
    for n,x in zip(('au','in','us','br'),X):
        f=shad(f,[(x,y,r,r*.17,.45)]);h=st*70*abs(s_(t*6.5+x))
        if n=='au':
            with bez('au'): f=B(f,n,g[n],t,x,y,r,h=h,rot=.02*s_(t*2+x)+.12*st*s_(t*6+x),S=ST(t,0.),**RO)
        else: f=B(f,n,g[n],t,x,y,r,h=h,rot=.02*s_(t*2+x)+.12*st*s_(t*6+x),S=ST(t+x,.6),post=(lambda c,X_,Y_,R_:kamera(c,X_,Y_,R_,t)) if n=='us' and ph>=0 else None,**RO)
        if n=='br': f=shlyapa(f,x,y-h-1.72*r,r/280,.05+.04*s_(t*2))
    return f
def GG(**k): g=dict(us=CALM,br=WORRY,au=SMI);g['in']=CALM;g.update(k);return g
def i1(t,a,b):
    u=t-a;f=OS(mx(1.12,1.,ss(u,0,2.5)),960,560);f=ov(f,on(T(mx(2300,1690,ss(u,0,1.2)),900,.42),samS,t*(u<1.4)));p=t>AT[95]-.2;inn=tk(A(WIDE if p else CALM,py=.45,yaw=.1,U=.24,cl=.06,mw=.17),95,t,.02,.30);f=cetv(f,t,GG(us=A(WORRY,py=.4),br=A(WORRY,U=.2,D=.1),**{'in':inn}))
    if p: q=ss(t,AT[95]-.2,AT[95]);f=ov(f,on(T(850,mx(1200,830,q),.42,-.12),telefon));f=ov(f,on(T(850,mx(1200,830,q),.42,-.12),lambda c:(nadpis(c,'LIVE',0,-150,90,(1,.2,.3),(1,1,1),.05),nadpis(c,'$5M',0,40,150,(.35,.9,.45),(1,1,1),.05))));f=comp(f,put(np.zeros((H,W,4),np.float32),KU,800,mx(1230,870,q),.6,.4),.35,6)
    return cam(f,mx(1,1.35,ss(t,AT[95]+.2,AT[95]+1.2)),mx(960,800,ss(t,AT[95]+.2,AT[95]+1.2)),720)
def i2(t,a,b): f=OS(1.02);f=dozhd(f,t,14,.7,8);g=GG(us=A(LAUGH),br=tk(A(LAUGH,U=.26,D=.20,mw=.34),96,t,.07,.46),au=A(LAUGH));g['in']=A(GRIN);return cetv(f,t,g,st=1.)
def i3(t,a,b):                                                      # Германия вырастает у них за спиной
    u=t-a;q=1-(1-min(1,u/.35))**3;f=OS(1.05);f=ov(f,on(T(1690,880,.42),samS,0));f=shad(f,[(960,1000,225*min(1,.3+u*2.4),225*.17*min(1,.3+u*2.4),.5)]);f=B(f,'de',blink(tk(A(CALM,U=.16,D=.15,by=-.27,bt=.0,mc=.03,mw=.18),97,t,.02,.30),t,.3),t,960,mx(-260,1000,min(1,u/.30)**2),225,h=70*abs(math.sin(math.pi*min(1,max(0,u-.30)/.32)))*(u<.62),rot=.02*s_(t*2),S=ST(t,.3),**RO);lk=ss(t,AT[97]+.5,AT[97]+.7);W_=lambda x:A(WIDE,yaw=mx(0,x,lk),px=mx(0,2*x,lk),py=-.4*lk,cl=.06,mw=.14) if t>AT[97]+.4 else A(LAUGH);g=GG(us=W_(-.2),br=W_(-.4),au=W_(.4));g['in']=W_(.25);f=cetv(f,t,g,X=(240,545,1375,1690),y=1010,r=150);q2=ss(t,AT[97]+DL[97]*.45,AT[97]+DL[97]*.6);return ov(f,on(T(960,mx(1240,985,q2),.86,.03*s_(t*4)),lambda c:(rr(c,-170,-60,340,130,14),fs(c,'#fffdf0',9),nadpis(c,'BILL',0,36,96,(.9,.12,.25),(1,1,1),.05)))) if q2>0 else f
def i4(t,a,b):
    u=t-a;f=razmyt(OS(1.5,900,620),3);p=ss(t,AT[98]+DL[98]*.5,AT[98]+DL[98]*.62);f=B(f,'us',tk(A(WIDE,U=mx(.22,.29,p),D=.22,py=.3,yaw=.25,px=.5,mw=.2),98,t,.02,.34),t,560,1080,310,rot=.02*s_(t*3),S=ST(t,.6),post=lambda c,X,Y,R_:kamera(c,X,Y,R_,t),**RO)
    def bl_(c): schet(c,0,t) if 0 else None;rr(c,-300,-330,600,660,20);fs(c,'#fffdf0',12);nadpis(c,'BILL',0,-220,110,(.9,.12,.25),(1,1,1),.04);[(c.move_to(-240,-150+i*52),c.line_to(-240+200+60*s_(i*2.1),-150+i*52),c.move_to(120,-150+i*52),c.line_to(240,-150+i*52),c.set_source_rgb(.5,.52,.66),c.set_line_width(12),c.stroke()) for i in range(5)];nadpis(c,'$5,000,00'+('1' if p>.5 else '0'),0,250,112*(1+.18*math.exp(-max(0,t-AT[98]-DL[98]*.56)*8)*(p>.5)),(.1,.1,.2),(1,1,1),.04)
    f=ov(f,on(T(1330,560,1.05,.03+.02*s_(t*3)),bl_));return comp(f,put(np.zeros((H,W,4),np.float32),KU,1010,740,1.2,.3),.4,8)
def i5(t,a,b): f=razmyt(OS(1.6,1050,640),4);f=B(f,'br',tk(A(WORRY,U=.27,D=.25,by=-.40,bt=-.2,mw=.13),99,t,.0,.20),t,960,1080,320,rot=.02*s_(t*17),S=ST(t,.5),**RO);return shlyapa(f,960,1080-1.72*320,320/280,.05)
def moneta(c,k=1.): bill(c,0,0,2.2,0,.95);nadpis(c,'1',0,26,76,(.1,.5,.22),(.85,1,.8),.10)
def i6(t,a,b):                                                      # одалживает доллар
    u=t-a;f=razmyt(OS(1.5,960,640),3);sm=ss(t,AT[100],end(100));f=B(f,'de',blink(tk(A(CALM,U=.17,D=.15-.05*sm,by=-.30-.08*sm,bt=-.02,mc=.02+.09*sm,mw=.20,yaw=.1,px=.2*s_(t*.9)*(1-sm)),100,t,.01,.26),t,.25),t,800,1080,310,rot=.02*s_(t*1.8),S=ST(t,.3),**RO);q=ss(t,AT[100]-.55,AT[100]-.1);f=ov(f,on(T(1330,mx(1300,640,q),1.05,.08+.05*s_(t*3)),moneta));return comp(f,put(np.zeros((H,W,4),np.float32),KU,1200,mx(1390,730,q),1.2,.2),.4,8)
def i7(t,a,b): f=razmyt(OS(1.5,900,620),3);return B(f,'us',tk(A(SUS,U=.18,D=.17,yaw=.22,px=.5,mw=.2),101,t,.02,.30),t,960,1080,315,rot=.02*s_(t*2),S=ST(t,.6),post=lambda c,X,Y,R_:kamera(c,X,Y,R_,t),**RO)
def i8(t,a,b): u=t-a;f=razmyt(OS(1.5,960,640),3);g=tk(A(SMI,U=.21,D=.13,by=-.42,bt=-.10,mc=.13,mw=.22,yaw=.12*s_(t*1.1),px=.4*s_(t*1.1),py=.2),102,t,.01,.26);f=B(f,'de',g,t,mx(960,760,ss(t,end(102)-.3,b-.2)),1080,315,rot=.03*s_(t*1.6),S=ST(t,.3),**RO);f=gl(f,lambda c:[(c.save(),c.translate(mx(960,760,ss(t,end(102)-.3,b-.2))+sg*190,850),c.scale(1,.55),c.arc(0,0,44,0,7),c.restore(),c.set_source_rgb(1,.25,.3),c.fill()) for sg in(-1,1)],20,.45);q=ss(t,end(102)-.3,b-.2);return ov(f,on(T(1380,mx(1500,600,q),1.05,.06),telefon)) if q>0 else f
def i9(t,a,b):                                                      # его телефон: первая секунда эфира, 3 зрителя
    u=t-a;z=mx(1.0,1.18,ss(u,0,3.4));f=razmyt(OS(1.6,960,640),6)*.8;w,h=1240*z,698*z;im=KAD(min(14,int(u*8)));f=ov(f,lambda c:(rr(c,960-w/2-46,540-h/2-40,w+92,h+80,64),fs(c,'#15131f',14)));f=kartinka(f,im,960,540,w,h,0.,0);kx,ky=960-w/2+w*.047,540-h/2+h*.052
    q=ss(u,.7,1.0);f=ov(f,lambda c:(c.save(),c.translate(kx+w*.10,ky+h*.03),c.scale(1,1),rr(c,-w*.115,-h*.055,w*.23,h*.11,20),c.set_source_rgba(1,.9,.2,q),c.set_line_width(9),c.stroke(),c.restore()))
    if u>1.1: s=1+.25*math.exp(-(u-1.1)*8);f=ov(f,lambda c:nadpis(c,'VIEWER #1',960,900,120*s,(1,.92,.25)))
    return comp(f,put(np.zeros((H,W,4),np.float32),KU,960-w/2-40,760,1.7,.5),.4,8)
def i10(t,a,b):                                                     # все машут, эфир выключается
    u=t-a;f=OS(1.04+.03*ss(u,0,2));f=ov(f,on(T(1690,880,.42),samS,0));f=shad(f,[(960,995,200,34,.5)]);f=B(f,'de',A(SMI,U=.19,D=.11,by=-.42,mc=.14),t,960,995,200,h=30*abs(s_(t*6.5)),rot=.05*s_(t*6.5),S=ST(t,.3),**RO);g=GG(us=A(LAUGH),br=A(LAUGH),au=A(LAUGH));g['in']=A(GRIN);f=cetv(f,t,g,X=(270,590,1330,1650),y=1000,r=150,st=.45);k=ss(u,1.75,1.95)
    if k>0: hh=max(2,(1-k)*540);m=np.zeros((H,W,3),np.float32);y0,y1=int(540-hh),int(540+hh);m[y0:y1]=cv2.resize(f,(W,max(2,y1-y0)));f=m*(1+k)
    return f
def i11(t,a,b):                                                     # эфир окончен: полосы, Кевин жуёт доллар (место под конечную заставку)
    u=t-a;f=np.zeros((H,W,3),np.float32);C_=((235,235,235),(240,205,60),(70,205,225),(80,200,90),(225,80,190),(225,60,60),(60,80,210))
    for i,c_ in enumerate(C_): f[:,int(i*W/7):int((i+1)*W/7)]=c_
    f*=.42;f*=(.93+.07*np.sin(np.arange(H)*.9+t*9))[:,None,None];f+=np.random.default_rng(int(t*30)).standard_normal((H//4,W//4)).astype(np.float32).repeat(4,0).repeat(4,1)[...,None]*7;p=1+.35*math.exp(-u*7);ch=abs(s_(t*5))
    f=ov(f,lambda c:(rr(c,560,64,800,150,24),c.set_source_rgba(.04,.03,.09,.86),c.fill(),nadpis(c,'STREAM ENDED',960,178,104*p,(1,1,1),(.85,.06,.16),.10)))
    f=ov(f,on(T(1080,985+6*ch,1.0,.03*s_(t*5)),kevin,.16*ch,t,.5*s_(t*.9),0));return ov(f,lambda c:bill(c,640-40*ch,985+10*ch,.62,.15+.12*s_(t*5),.9))
F={k:globals()[k] for k in S_};T2=R[-1][2]
def hudf(t):
    m=3400586;g=S_['a3'][0]+.32;m=m*(1-ss(t,g,S_['a4'][1]-.3)) if t<AT[95]+DL[95]*.4 else 5e6*ss(t,AT[95]+DL[95]*.4,end(95));m=m*(1-ss(t,S_['i4'][1]-.3,S_['i4'][1]+.3)) if t>S_['i4'][0] else m;return 5 if t<S_['i6'][1] else max(0,5-int((t-S_['i6'][1])/.35)),-9,m,np.interp(t,[0,S_['r4'][0],S_['r4'][1],T2],[12600000,15000000,15100000,18400000])
_k=kadr(R,F,lambda t:hudf(t))
def frame(t):
    if S_['i11'][0]<=t: return i11(t,*S_['i11'])
    if S_['i10'][0]+1.75<t: f=i10(t,*S_['i10']);return f
    return _k(t)
if __name__=='__main__':
    if len(ARZ)<3: print([(n,round(a,2),round(b,2)) for n,a,b in R])
    glav(frame,T2,0.)
