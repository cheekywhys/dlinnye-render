# g1.py — глава 1 «Погоня от банка». g1.py s лист.jpg t… | r от до папка
from gl2 import *
AT.clear();AT.update({int(k):v for k,v in json.load(open('/home/claude/gta/at.json')).items()})
C=[0,4.4,10.4,12.3,16.3,22.5,26.4,31.35,35.6,44.5]                  # границы планов
UL,BOK=Ulica('pered'),Ulica('bok')
TUP=[cv2.resize(cv2.imread(GD+'bg/%s/000.jpg'%n)[...,::-1],(W,H)).astype(np.float32) for n in('tupik','tupik2')]
SUS=dict(CALM,U=.12,D=.17,by=-.24,bt=.14,mc=-.09,mw=.17,ps=.10)
HA=dict(GRIN,mw=.34);RIM=dict(rim=(255,110,170),rk=.8);RIC=dict(rim=(110,200,255),rk=.8)
sh=lambda t,a=1.:(a*9*nz(t*1.3,1),a*8*nz(t*1.4,4));udar=lambda t,t0,a=1.,k=6:(a*math.exp(-(t-t0)*k)*s_((t-t0)*80),a*math.exp(-(t-t0)*k)*s_((t-t0)*97+1)) if t>=t0 else (0,0)
say=lambda n,t:AT[n]<=t<AT[n]+DL[n]
def krew(f,t,T_,us,br,au,inn,st=0.,fon=1.,low=0.,bag_=1,hop=0.,dr=(0,0),post=None,capj=(0,0),au_c=0,sp=1.,raz=0.,ind=(0,0,1.)):
    """экипаж вид спереди. us/br/au/inn — лица; low — пригнулись; au_c — Австралия встал посередине"""
    k=T_.k;j=lambda s:4*k*s_(t*23+s)*sp;R0=dr[0]
    f=shad(f,[(T_.x,T_.y-4,600*k,44*k,.8)]);f=ov(f,on(T_,car_zad,t,sp))
    ax,ay,ar=(mx(-410,10,au_c),mx(-455,-575,au_c)+low*150,mx(130,172,au_c))
    f=B(f,'au',au,t,*T_.p(ax,ay+j(1)),ar*k,rot=T_.an+.04*s_(t*4+1),S=ST(t,1.4),**RIC);f=B(f,'in',inn,t,*T_.p(424+ind[0],-512+low*205+ind[1]+j(2)),130*k*ind[2],rot=T_.an-.04*s_(t*4.4),S=ST(t+.7,1.4),**RIC)
    f=ov(f,on(T_,car_kresla)) if not low else f
    f=B(f,'br',br,t,*T_.p(203+raz+R0,-394+low*175+j(3)),164*k,rot=T_.an+.10+.05*s_(t*13)*sp+dr[1],h=hop*60*k,S=ST(t+.3,1.),post=(post or {}).get('br'),capj=capj[1],**RIM)
    f=B(f,'us',us,t,*T_.p(-206-raz*.8+R0,-392+low*195+j(4)),186*k,rot=T_.an-.08+.03*s_(t*3.3)+dr[1],h=hop*40*k,S=ST(t,1.),post=(post or {}).get('us'),capj=capj[0],**RIM)
    f=ov(f,on(T_,car_pered,t*(1 if sp else 0),st,fon))
    b=np.zeros((H,W,4),np.float32)
    if not low:
        for sg in(-1,1): a=st+sg*1.05-1.571;u,v=-206+104*math.cos(a)*1.0,-392-57*abs(math.sin(a))**.8+4;X,Y=T_.p(u,v);b=put(b,KU,X,Y,.44*k,T_.an+sg*.4+st*.5,None,-sg)
        if bag_: X,Y=T_.p(356+raz*.7+R0,-446+hop*-90+8*s_(t*11)*sp);f=ov(f,on(T(X,Y,.52*k,.18+.08*s_(t*9)*sp),meshok,t));b=put(b,KU,X-34*k,Y+44*k,.44*k,.35)
        f=comp(f,b,.4,6)
    if fon: f=gl(f,on(T_,fary),22*k+6,.55);f=gl(f,on(T_,fary),70*k+10,.7)
    return f
# ---------- 1. погоня
def s1(t):
    dx,dy=sh(t,.9);bt=4.50;ux,uy=udar(t,bt,34);q=ss(t,0,1.1);k=mx(1.12,.86,q)-.03*s_(t*.9);T_=T(mx(1010,950,q)+38*s_(t*1.25)+dx,1062+dy+uy+(k-.86)*330,k,-.045+.035*s_(t*1.25+.6)+ux*.0006)
    f=zf(UL(t+.2),1.07,960+dx*2,520+dy*2,.7*s_(t*1.1))
    for i,(x0,am,k0,k1,sp,ph) in enumerate(((620,70,.30,.40,1.3,0),(1330,80,.28,.42,1.1,2),(300,60,.62,.70,1.6,4))): w=(k0+k1)/2+(k1-k0)/2*s_(t*sp+ph);f=cop(f,t+i*.11,x0+am*s_(t*sp*.8+ph),535+410*w,w,ph=ph)
    w=.78+.10*s_(t*2)+.16*ss(t,3.7,bt)-.22*ss(t,bt,bt+.35);f=cop(f,t+.3,1640-190*ss(t,3.7,bt)+230*ss(t,bt,bt+.4),535+410*w,w)
    us=tk(A(HA,yaw=mx(.02,.34,ss(t,1.6,1.9))*(1-ss(t,4.5,4.6)),px=mx(.05,.75,ss(t,1.6,1.9)-.6*ss(t,4.5,4.6)),py=.05),2,t,.02,.36);us=blink(us,t,.4)
    if 4.12<t<4.42: us=dict(us,lid=1.,U=.05)
    if t>4.53: us=A(SCARE,yaw=.1,cl=.22,mw=.20) if t<4.95 else A(HA,yaw=.1,px=.2)
    pn=mx(-.35,.2,ss(t,1.2,1.5));br=tk(A(SCARE,U=.29,D=.27,yaw=pn,px=pn*1.5+.15*s_(t*17),mw=.26),1,t,.05,.42)
    if t>1.8: br=A(br,cl=.26+.14*abs(s_(t*9)))
    hp=max(0,s_((t-bt)*8))*math.exp(-(t-bt)*4) if t>bt else 0
    f=krew(f,t,T_,us,br,A(SMI,yaw=-.2,px=-.5*s_(t)),A(CALM,yaw=-.35,px=-.7,py=.6),st=.25*s_(t*2.6),hop=hp,capj=(.25*hp,.45*hp))
    X,Y=T_.p(400,-640);f=ov(f,lambda c:dengi(c,t+3,X,Y,18));f=ov(f,lambda c:dengi(c,t+7,X,Y,6,mode='k'))
    f=iskry(f,*T_.p(560,-300),t,bt,70);f=iskry(f,*T_.p(-540,-20),t,1.45,40,.7);f=iskry(f,*T_.p(540,-20),t,2.6,40,.7);return linii(f,t,960,500,30,.22)
# ---------- 2. Германия штрафует себя
def chief(f,t,T_,g,rot=0.,dv=1.,hands=()):
    f=shad(f,[(T_.x,T_.y,250*T_.k,30*T_.k,.8)])
    def niz(c):
        for sg in(-1,1): rr(c,sg*175-34,-70,68,74,8);fs(c,'#0b0a12',8)
        poly(c,[(-150,-446),(150,-446),(196,-178),(-196,-178)]);fs(c,lin(0,-446,0,-178,[(0,'#2b2040'),(1,'#141230')]),0)
        for sg in(-1,1): rr(c,sg*78-34,-330,68,110,18);fs(c,'#2f2a52',5)
    f=ov(f,on(T_,niz));f=B(f,'de',g,t,*T_.p(0,-184+3*s_(t*19)),94*T_.k,rot=T_.an+rot,S=ST(t,.4),rim=(120,150,255) if s_(t*21)<0 else (255,90,100),rk=.7)
    a=s_(t*21)>0
    def verh(c):
        poly(c,[(-150,-446),(150,-446),(196,-178),(-196,-178)]);c.set_source_rgb(*hx('#0d0c1a'));c.set_line_width(15);c.set_line_join(1);c.stroke()
        for x0 in(-110,30): x0+=26*s_(t*1.4);poly(c,[(x0,-184),(x0+66,-438),(x0+94,-438),(x0+30,-184)]);c.set_source_rgba(1,1,1,.10);c.fill()
        c.translate(0,-154);c.translate(0,154);cop_verh(c,t,0,0)
    # капот и фары обычной полиции, проблесковая балка выше крыши
    def kap(c): c.rectangle(-400,-196,800,300);c.clip();cop_verh(c,t,0,0)
    f=ov(f,on(T_,lambda c:(None)));f=ov(f,on(T_,kap))
    def ramka(c):
        poly(c,[(-150,-446),(150,-446),(196,-180),(-196,-180)]);c.set_source_rgb(*hx('#0d0c1a'));c.set_line_width(14);c.set_line_join(1);c.stroke()
        for x0 in(-110,30): x0+=26*s_(t*1.4);poly(c,[(x0,-190),(x0+66,-438),(x0+94,-438),(x0+30,-190)]);c.set_source_rgba(1,1,1,.09);c.fill()
        rr(c,-112,-486,224,38,8);fs(c,'#15131f',8)
        for X,o,cl,hi,of in((-106,a,'#ff1a2c','#ffd8d0','#6a1020'),(6,not a,'#1e62ff','#d6e8ff','#142a6a')): c.rectangle(X,-481,100,28);fs(c,cl if o else of,0);c.rectangle(X+18,-473,64,11);fs(c,hi if o else cl,0)
    f=ov(f,on(T_,ramka))
    def sv(c): c.arc(-54 if a else 54,-466,56,0,7);c.set_source_rgb(*((1,.05,.12) if a else (.12,.3,1)));c.fill();[(c.arc(sg*160,-108,28,0,7),c.set_source_rgb(1,.93,.75),c.fill()) for sg in(-1,1)]
    f=gl(f,on(T_,sv),40*T_.k,.55);return gl(f,on(T_,sv),110*T_.k,.55)
def s2(t):
    u=t-C[1];dx,dy=sh(t,.7);z=mx(1.0,1.10,u/6);k=2.02*z;T_=T(960+dx+20*s_(t*1.1),1165+dy,k,.012*s_(t*1.7));f=zf(UL(t+.2),1.12,960+dx*2,480+dy*2)
    for i,(x,w) in enumerate(((330,.50),(1600,.56),(120,.85))): f=cop(f,t+i*.13,x+40*s_(t*1.2+i),540+400*w,w)
    lk=ss(t,8.0,8.3)*(1-ss(t,10.35,10.5));g=A(CALM,U=.155,D=.15,by=-.25,bt=.05,mc=-.07,mw=.18,py=.5*lk,px=.45*lk,yaw=.15*lk+.05*s_(t*1.3))
    g=blink(tk(tk(g,3,t,.0,.26),4,t,.0,.26),t,.2);f=chief(f,t,T_,g,rot=.02*s_(t*2.2))
    # руки: левая на руле, правая пишет
    def rul(c): c.save();c.translate(-10,-190);c.scale(1,.42);c.arc(0,0,72,math.pi,2*math.pi);c.restore();c.set_source_rgb(*hx('#120c16'));c.set_line_width(15);c.stroke()
    f=ov(f,on(T_,rul));b=np.zeros((H,W,4),np.float32);X,Y=T_.p(-74,-206);b=put(b,KU,X,Y,.72,-.3);pi_=ss(t,7.6,7.95)
    if t<10.1:
        X,Y=T_.p(mx(66,60,pi_),-206);b=put(b,KU,X,Y,.72,.3,None,-1) if pi_<.05 else b
    f=comp(f,b,.4,6)
    if pi_>0:
        pr=ss(t,10.15,10.33);px,py=mx(1190,1240,pr),mx(mx(1300,770,pi_),700,pr);an=mx(.08,-.09,pr);K=mx(1.12,1.24,pr)-.12*math.exp(-max(0,t-10.33)*9)*(t>10.33);f=ov(f,on(T(px,py,K,an),shtraf,min(1,max(0,t-8.15)/1.8)))
        if t<10.45:
            w=(t-8.15)*5;hx_,hy_=px+(-60+(w*70)%150)*K*(1-pr),py+(-10+min(2,int(max(0,t-8.15)/.45))*38)*K*(1-pr);b=np.zeros((H,W,4),np.float32);f=ov(f,lambda c:(c.save(),c.translate(hx_+20,hy_+6),c.rotate(.7+.12*s_(t*40)),rr(c,-9,-78,18,130,6),fs(c,'#ffd24a',6),c.restore()));b=put(b,KU,hx_+66,hy_+42+6*s_(t*43),.80,.2);f=comp(f,b,.4,8)
    if int(t*3.2)%2==0:                                            # поворотник
        fn=on(T_,lambda c:(c.save(),c.translate(206,-150),rr(c,-16,-12,40,24,6),fs(c,'#ffb01a',6),c.restore()));f=gl(ov(f,fn),fn,26,1.3)
    return f
# ---------- 3. «налево»
def s3(t):
    u=t-C[2];dx,dy=sh(t,.8);f=zf(UL(t+.2),1.5,900+dx,470+dy);f=cv2.GaussianBlur(cv2.resize(f,(W//2,H//2)),(0,0),3);f=cv2.resize(f,(W,H));f=cop(f,t,1700,820,.7);w=.42;f=cop(f,t+.2,760,700,w)
    f=ov(f,lambda c:(c.move_to(-20,700),c.line_to(330,470),c.line_to(560,470),c.line_to(640,900),c.line_to(-20,1100),c.close_path(),fs(c,lin(0,470,0,1000,[(0,'#7a3258'),(1,'#1b0a1c')]),12)))
    us=A(HA,yaw=mx(.45,.05,ss(u,.9,1.2)),px=mx(.8,0,ss(u,.9,1.2)),mw=.30);wob=.10*ss(u,1.2,1.5)
    f=B(f,'us',us,t,500+dx,1010+dy+8*s_(t*22),265,rot=-.06-wob,S=ST(t,1.),**RIM)
    g=tk(A(WORRY,U=.24,D=.21,yaw=-.36,px=-.75,by=-.44,mw=.24),5,t,.06,.44);f=B(f,'in',g,t,1330+dx,945+dy+8*s_(t*24),292,rot=.05+.03*s_(t*5),S=ST(t,1.8),**RIC)
    f=ov(f,lambda c:(c.move_to(-20,1000),c.curve_to(500,930,1400,930,1940,985),c.line_to(1940,1100),c.line_to(-20,1100),c.close_path(),fs(c,lin(0,930,0,1080,[(0,'#ff8a72'),(.3,'#e4122a'),(1,'#7a0420')]),13)))
    q=1-(1-ss(u,0,.22))*.6;f=ov(f,on(T(925+dx,880+dy+8*s_(t*21),.90*q,-.05+.02*s_(t*9)),noutbuk,t));b=np.zeros((H,W,4),np.float32);b=put(b,KU,1130+dx,950+dy,.90,.3);b=put(b,KU,mx(690,735,ss(u,.1,.3))+dx,930+dy+8*s_(t*21),.86,-.3);f=comp(f,b,.4,9);return linii(f,t,900,500,24,.16)
HIT=13.92
def s3b(t):
    u=t-C[3];dx,dy=sh(t,1.);tr=ss(t,12.45,HIT);bk=ss(t,HIT+.25,15.3);ux,uy=udar(t,HIT,60,5);x=mx(mx(1130,560,tr),930,bk)+dx+ux;an=mx(-.02,-.17,ss(t,12.4,12.9))*(1-ss(t,HIT,HIT+.5))+.05*s_(t*3)*bk;T_=T(x,1055+dy+uy,.84,an)
    f=zf(UL(t+.2),1.10,960+dx*2-120*tr*(1-bk),520+dy*2,mx(0,-5,tr)*(1-bk));f=cop(f,t,1250,680,.36);f=cop(f,t+.2,900,650,.30);f=cop(f,t+.1,1640,800,.62)
    gx=13.15;K=mx(3.4,.92,ss(t,gx,HIT)) if t>=gx else 0
    if say(6,t) or t<HIT: us=A(HA,yaw=-.35*ss(t,12.35,12.6),px=-.7,mw=.30);inn=tk(A(SCARE,yaw=-.3,px=-.6,U=.28,D=.25,mw=.24),6,t,.08,.46);br=A(SCARE,U=.30,D=.28,px=-.6,cl=.45,mw=.28,yaw=-.2);au=A(LAUGH,yaw=.1)
    if t>=HIT:
        e=ss(t,14.75,14.95);us=A(HA if t>14.9 else SCARE,yaw=.12*s_(t*2),px=.2);br=A(WIDE,U=.26,D=.22,cl=.10+.10*abs(s_(t*11)),mw=.20) if t>14.7 else A(SCARE,cl=.4);inn=A(SUS,yaw=-.35,px=-.8) if t>14.7 else A(SCARE,yaw=-.2);au=A(LAUGH,yaw=.25,px=.4)
    po={}
    if t>HIT+.18:
        po['us']=lambda c,Lx,Ly,R:ponchik(c,Lx-.10*R,Ly-R*2.22-R*.14*abs(s_((t-HIT)*7))*math.exp(-(t-HIT)*2.2),R*.56,.10*s_(t*5),.42,0)
        po['br']=lambda c,Lx,Ly,R:ponchik(c,Lx+.04*R,Ly-R*.66+.05*R*s_(t*22)*(t>14.7),R*.36,t*.8,1.-.05*abs(s_(t*11)),1)
    hp=abs(s_((t-HIT)*7))*math.exp(-(t-HIT)*4) if t>HIT else 0
    f=krew(f,t,T_,us,br,au,inn,st=-1.25*ss(t,12.35,12.75)*(1-ss(t,HIT+.2,14.6)),post=po,hop=hp,capj=(0,.4*hp),dr=(26*(ss(t,12.4,12.8)-ss(t,HIT,HIT+.3)),0))
    if t<gx+.02 or t>HIT: pass
    else: f=ov(f,on(T(mx(-250,600,ss(t,gx,HIT)),mx(2100,1010,ss(t,gx,HIT)),K,.05*s_(t*20)),lar))
    if t<gx: X,Y=T_.p(420,-640);f=ov(f,lambda c:dengi(c,t+3,X,Y,14))
    d=t-HIT
    if d>=0:
        R_=np.random.default_rng(8);P=[(R_.uniform(-1.9,1.9),R_.uniform(-1.3,.5),R_.uniform(.7,2.3),int(R_.integers(4)),R_.uniform(0,6),R_.uniform(-7,7)) for _ in range(46)]
        def let(c):
            for i,(vx,vy,vz,gk,a0,w) in enumerate(P):
                z=1/max(.12,1-vz*d*.62)
                if d>1.5 or z>7: continue
                X=600+(vx*620*d)*z;Y=620+(vy*760*d+520*d*d)*z
                if i%3==2: c.save();c.translate(X,Y);c.rotate(a0+w*d);c.rectangle(-70*z*.5,-9*z*.5,140*z*.5,18*z*.5);fs(c,('#ff8ac8','#fff4d8','#ff4a8a')[i%9//3],5);c.restore()
                else: ponchik(c,X,Y,34*z,a0+w*d,.35+.65*abs(s_(a0+w*d)),gk)
        f=ov(f,let);f=dym(f,600,760,t,HIT,12,2.1,(1,.86,.94));f=iskry(f,600,700,t,HIT,60,1.1,((1,.6,.85),(1,1,1),(1,.85,.4)))
        fl=max(0,1-d/.12);f=f+(255-f)*fl*.75
        sp=14.10                                                    # пончик шлёпается на стекло камеры и сползает
        if t>=sp and t<16.1:
            q=t-sp;K=mx(3.2,1.,min(1,q/.09));y=430+150*max(0,q-.45)**1.7*2.4;sq=1+.10*math.exp(-q*8)*s_(q*40)
            def lens(c):
                R_=np.random.default_rng(4);c.push_group()
                for i in range(15): a=i*6.283/15+R_.uniform(-.15,.15);r=(230+R_.uniform(0,150))*min(1,q/.10);z=R_.uniform(16,44);c.new_path();c.arc(1430+r*math.cos(a),430+r*math.sin(a)*.9,z,0,7);c.fill();c.move_to(1430,430);c.line_to(1430+r*.86*math.cos(a),430+r*.86*math.sin(a)*.9);c.set_line_width(z*.9);c.set_line_cap(1);c.stroke()
                c.rectangle(1300,430,260,max(1,y-430));c.fill();c.pop_group_to_source();m_=c.get_source();c.set_source_rgba(1,.55,.80,.62*max(0,1-q/2.1));c.mask(m_)
                c.new_path();ponchik(c,1430,y,205*K,.3+q*.12,sq,0)
            f=ov(f,lens)
    return linii(f,t,960,500,30,.2)
# ---------- 4. дверь банка
BRO,STR_=19.30,20.35
def s4(t):
    u=t-C[4];dx,dy=sh(t,.7);pan=ss(t,19.35,19.9)*(1-ss(t,21.5,22.1));cx=mx(0,330,pan)
    f=BOK(t);f=zf(f,1.14,960+(-60 if pan else 0)*pan+dx,520+dy);gy=930+dy
    ux,uy=udar(t,STR_,30,5);X0=1210+cx+18*s_(t*1.7)+ux;T_=T(X0,gy+uy,.80,.010*s_(t*7))
    # полиция: три машины в ряд
    for i,(x0,y0,k) in enumerate(((150,gy-62,.62),(-120,gy-20,.70),(40,gy+58,.80))):
        x=x0+cx+30*s_(t*1.3+i*2)+mx(-160,0,ss(u,0,.8));th=STR_+i*.16;d=t-th
        if d<0: f=shad(f,[(x,y0,400*k,34*k,.7)]);tr=T(x,y0+4*s_(t*29+i),k,.012*s_(t*11+i));f=ov(f,on(tr,cop_bok,t+i*.1));f=gl(f,on(tr,cop_bok_sv,t+i*.1),60,.8)
        elif d<1.9:
            vx,vy,w=((-260,-1500,-7.5),(180,-1750,6.),(-420,-1300,-9.))[i];X=x+vx*d;Y=y0+vy*d+1500*d*d
            if Y<y0+260: tr=T(X,Y-120*k,k*(1+.25*d),w*d);f=ov(f,on(tr,lambda c:(c.translate(0,150),cop_bok(c,t+i*.1))));f=gl(f,on(tr,lambda c:(c.translate(0,150),cop_bok_sv(c,t+i*.1))),60,.8)
        f=iskry(f,x+120,y0-130,t,th,60,1.1);f=dym(f,x,y0,t,th,10,1.5)
    # машина банды
    f=shad(f,[(T_.x,T_.y,560*T_.k,40*T_.k,.8)]);f=ov(f,on(T_,bok_zad,t));j=lambda s:4*s_(t*23+s);lk=ss(t,19.5,19.75)
    f=B(f,'br',A(SCARE,yaw=mx(.2,-.4,lk),px=mx(.3,-.8,lk),cl=.25+.12*abs(s_(t*9))),t,*T_.p(-30,-236+j(1)),118*T_.k,S=ST(t,1.2),**RIC)
    f=B(f,'in',A(WORRY,yaw=mx(.1,-.45,lk),px=mx(.2,-.8,lk)),t,*T_.p(-236,-240+j(2)),114*T_.k,S=ST(t,1.6),**RIC)
    f=B(f,'us',A(HA,yaw=.42,px=.6,mw=.28),t,*T_.p(158,-236+j(3)),140*T_.k,rot=.03*s_(t*4),S=ST(t,1.),**RIM);f=ov(f,on(T_,bok_pered,t))
    b=np.zeros((H,W,4),np.float32);b=put(b,KU,*T_.p(262,-268),.36,.2);f=comp(f,b,.3,5)
    # Австралия на багажнике
    up=ss(t,18.45,18.85);br_=ss(t,BRO-.22,BRO+.05);ax,ay=T_.p(-520,-286);r=128*T_.k*1.12;sq=.10*ss(t,18.75,19.05)*(1-br_)
    g=tk(A(SMI,yaw=mx(.25,-.35,up),px=mx(.4,-.7,up),U=.20,mw=.28),7,t,.05,.40)
    if t>BRO: g=A(LAUGH,yaw=-.40,px=-.7) if t>STR_ else A(GRIN,yaw=-.4,px=-.8)
    rot=mx(.03*s_(t*3.4),.18,ss(t,18.7,19.05))*(1-br_)-.30*br_*(1-ss(t,19.5,19.9));hd=()
    if t>=BRO+.05: hd=((-.95,-.1-.25*abs(s_(t*8)) if t>STR_ else .1,.4,.9,1),(.92,-.1-.25*abs(s_(t*8+1)) if t>STR_ else .3,-.4,.9,-1))
    f=B(f,'au',g,t,ax,ay+3*s_(t*23),r,rot=rot,sq=sq,S=ST(t,1.5),hands=hd,**RIC)
    if t>18.35:                                                     # сама дверь
        if t<BRO+.05:
            q=mx(ss(t,18.35,18.75),1,0);dxx=ax+mx(70,mx(20,46,ss(t,18.8,19.05)),up)-150*br_;dyy=ay-mx(40,2*r+118,up)+3*s_(t*23)+30*br_;K=.66;a=.15*s_(t*5);f=ov(f,on(T(dxx,dyy,K*mx(.5,1,ss(t,18.35,18.6)),0),dver,a));b=np.zeros((H,W,4),np.float32);[b:=put(b,KU,dxx+sg*92,dyy+112,.62,sg*.3,None,-sg) for sg in(-1,1)];f=comp(f,b,.4,6)
        else:
            d=t-BRO-.05;x1=ax-150-(ax-150-(150+cx))*min(1.,d/(STR_-BRO-.05)) if t<STR_ else 150+cx-1050*(t-STR_);fl=max(0,1-d/.32);y1=mx(gy-150,ay-2*r-90,fl**1.6) if fl>0 else gy-150-90*abs(s_((d-.32)*7))*math.exp(-(d-.32)*2.4)
            if x1>-260: f=shad(f,[(x1,gy,150,22,.6)]);f=ov(f,on(T(x1,y1,.66),dver,-d*11));f=iskry(f,x1,gy,t,BRO+.40,50,.9);f=iskry(f,x1,gy,t,BRO+.75,36,.8)
    if BRO<t<BRO+1.2 or t<18: f=ov(f,lambda c:dengi(c,t,*T_.p(-150,-420),7,sx=-1.4,k0=.9))
    fl=max(0,1-abs(t-STR_-.02)/.09);return f+(255-f)*fl*.55
# ---------- 5. «ты украл дверь?»
def s5(t):
    u=t-C[5];dx,dy=sh(t,.6);z=mx(1.16,1.26,ss(u,0,3.6));T_=T(960+dx,1290+dy,z,-.02+.015*s_(t*1.6));f=zf(UL(t+.2),1.15,960+dx*2,480+dy*2);w=.22;f=cop(f,t,640,620,w-.03*u)
    us=tk(A(WIDE,yaw=.38,px=.75,py=-.35,U=.27,D=.22,by=-.47,cl=.12,mw=.20),8,t,.05,.42)
    if t>AT[9]+.9: us=A(SUS,yaw=mx(.38,0,ss(t,25.75,25.95)),px=mx(.7,0,ss(t,25.75,25.95)),lid=0,U=.14,D=.13,mc=0) if t<26.05 else A(HA,yaw=0,U=.18)
    au=tk(A(SMI,yaw=-.30,px=-.65,py=.25,U=.20,D=.15,mw=.24),9,t,.05,.40)
    if t>AT[9]+DL[9]: au=A(GRIN,yaw=-.2,px=-.4+.8*ss(t,25.9,26.1),mw=.30)
    return linii(krew(f,t,T_,us,A(WIDE,yaw=-.30,px=-.6,py=-.2,U=.24,cl=.06,mw=.16),au,A(CALM,by=-.44,yaw=-.35,px=-.7,py=-.2),st=.2*s_(t*2.2),au_c=1.,raz=70,ind=(70,190,.92)),t,960,420,22,.14)
# ---------- 6. переулок
SVET=31.35
def s6(t):
    u=t-C[6];q=ss(u,0,1.0);T_=T(960,mx(1300,985,q)-12*math.exp(-max(0,u-1.)*5)*s_(max(0,u-1.)*22),mx(1.05,.74,q),0);f=TUP[0]*mx(1.,.82,ss(u,.9,1.3));z=mx(1.0,1.14,ss(u,1.0,4.6));fon=1 if u<1.25 else 0;lo=ss(u,1.1,1.35)*(1-.80*ss(t,27.9,28.2))
    us=tk(A(HA,yaw=.30*ss(t,28.9,29.1),px=.7*ss(t,28.9,29.1),U=.18,D=.14,by=-.40,mw=.26),10,t,.0,.20)
    if t>AT[10]+DL[10]: us=A(HA,yaw=.1,lid=0,U=.12,D=-.05)
    pr=lambda s:.8*s_(t*3.1+s);br=A(WORRY,U=.25,D=.22,px=pr(0),py=-.1,mw=.14);T2=T_
    f=krew(f,t,T_,us,br,A(CALM,px=pr(2),by=-.40),A(WORRY,px=pr(4),U=.20),fon=fon,low=lo+.001,sp=0 if u>1.05 else 1)
    f=shad(f,[]) ;f=cam(f,z,960,mx(540,640,ss(u,1.,4.6)));return f*mx(1,.86,ss(u,1.0,1.4))
def s7(t):                                                          # фары, Германия с рупором
    u=t-C[7];dx,dy=udar(t,C[7],20,7);f=zf(UL.__call__(0.,ph=5),1.10,960+dx,470+dy);f=f*.80
    for i,(x,w) in enumerate(((560,.40),(1360,.40),(235,.68),(1690,.68))): f=cop(f,t+i*.17,x+dx,560+420*w,w,wob=0)
    T_=T(930+dx,1085+dy,1.55);f=shad(f,[(T_.x,T_.y-10,400,40,.8)]);f=ov(f,on(T_,lambda c:(cop_niz(c,t),cop_verh(c,t))));pop=ss(u,0,.22);r=196;X,Y=930+dx,585+dy+(1-pop)*70
    g=tk(A(CALM,U=.155,D=.15,by=-.24,bt=.07,mc=-.05,mw=.17,yaw=.30,px=.25),11,t,.02,.30);f=B(f,'de',blink(g,t,.5),t,X,Y,r,rot=.02*s_(t*3),S=ST(t,.3),rim=(255,235,200),rk=.7)
    e=float(V[11][min(len(V[11])-1,max(0,int((t-AT[11])*30)))]) if say(11,t) else 0;rx,ry=X+r*1.12,Y-r*.62;f=ov(f,on(T(rx+40,ry,1.08+.05*e,-.06+.03*e),rupor));b=np.zeros((H,W,4),np.float32);b=put(b,KU,rx+4,ry+92,.78,.2,None,-1);b=put(b,KU,X-r*.98,Y-r*.72,.74,-.2);f=comp(f,b,.4,8)
    if e>.05:
        def zv(c):
            for i in range(3): q=(t*2.6+i/3)%1;c.arc(rx+150,ry-6,70+260*q,-.55,.50);c.set_source_rgba(1,1,1,.65*(1-q)*e);c.set_line_width(13*(1-q)+3);c.set_line_cap(1);c.stroke()
        f=ov(f,zv)
    f=gl(f,on(T_,cop_svet,t),60,.8);f=gl(f,on(T_,cop_svet,t),190,.8)
    def pro(c):                                                     # прожекторы прямо на нас
        for x,y in((420,300),(1500,300)): X_=x+60*s_(t*1.1+x);c.arc(x,y,50,0,7);c.set_source_rgb(1,.96,.85);c.fill()
    f=gl(f,pro,34,1.1);f=gl(f,pro,150,1.);f=f+(255-f)*max(0,1-u/.22)*.9;return cam(f,mx(1.02,1.10,ss(u,0,4.2)),950,mx(540,480,ss(u,0,4.)))
def s8(t):                                                          # кто из нас?
    u=t-C[8];cl=ss(t,37.7,41.5);z=mx(1.18,1.34,cl);dx,dy=udar(t,C[8],16,5);T_=T(960+dx,mx(1290,1370,cl)+dy,z,0);a=TUP[1];mg=s_(t*21);f=zf(a,1.35,960,430)*1.02;f+=(np.array([60,8,14]) if mg>0 else np.array([8,18,70]))*.55*abs(mg)
    lk=lambda *P:next((v for a_,v in reversed(P) if t>=a_),P[0][1])          # взгляд ступенькой
    us=A(SCARE,U=.24,D=.21,cl=.12,mw=.16,yaw=.1);br=tk(A(SCARE,U=.29,D=.27,mw=.26,yaw=mx(-.0,-.25,ss(t,36.8,37.1)),px=-.2),12,t,.08,.46);au=A(WIDE,U=.22,cl=.08,mw=.14);inn=A(WORRY,U=.22)
    if t>37.7:
        au=A(SUS,yaw=(p:=lk((37.7,-.1),(40.2,.35),(41.3,.45),(42.6,.0),(43.0,.45))),px=p*2);us=A(SUS,U=.17,D=.15,mc=.02,yaw=(p:=lk((37.7,.25),(39.9,.38),(41.2,-.1),(42.0,.35),(43.1,0))),px=p*2,py=0);br=A(WORRY,yaw=(p:=lk((37.7,.25),(39.8,-.35),(41.1,.38),(42.3,-.35),(43.0,.1))),px=p*2,mw=.14)
        inn=tk(A(SUS,yaw=(p:=lk((37.7,-.3),(40.0,-.12),(40.8,-.36))),px=p*2,mw=.20),13,t,.03,.32)
    f=krew(f,t,T_,us,br,au,inn,fon=0,low=.001,sp=0,raz=-14,ind=(52,72,1.12));f=migalka(f,t,.13)
    e=ss(t,38.3,39.2)*(1-ss(t,41.7,42.2));return cam(f,mx(1,1.13,e)+.05*ss(t,42.2,44.4),mx(960,1290,e),mx(540,560,e))
OF=[0,1.0,1.6,1.6,1.6,1.6,1.6,1.6,1.6];KON=[5.4,12.0]+[c+1.6 for c in C[3:]]   # сдвиги планов и их концы на настоящих часах
def frame(t):
    i=next((k for k in range(9) if t<KON[k]),8);f=(s1,s2,s3,s3b,s4,s5,s6,s7,s8)[i](t-OF[i])
    f=bloom(f,.42)*(VG_*.5+.5)
    m=5e6-min(t,28)*1370-(9000 if t>4.5 else 0)-(21000 if t>HIT+1.6 else 0);m-=m%50;live=np.interp(t,[0,3,8,14,20,26,30,32.2,33.6,37.6,42.6,46.1],[3,9,41,212,640,988,1204,4318,6051,9377,12904,15220])
    return tablo(f,t,2 if t>=SVET+1.6 else 1,SVET+1.6 if t>=SVET+1.6 else -9,m,live,0)
if __name__=='__main__': glav(frame,KON[-1],0.)
