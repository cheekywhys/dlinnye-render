# gm4.py — миссия 4: «Пушки и печенье»
from obsh import *
C=[0,20.9,25.7,46.6,52.0]
AT.clear();AT.update({227:.9,228:5.0,229:9.3,230:11.6,231:15.6,232:19.05,233:26.2,234:30.1,235:33.6,236:36.3})
HAT['gb']=('kotelok',280,310,.90,-.70)                                  # продавец в котелке
YP=742                                                                # верх стойки (низ продавца)
POL=dict(us=(610,985,128),au=(1330,985,124),br=(330,1000,112),**{'in':(1620,1000,106)})
def stol(f):                                                          # стойка поверх продавца
    s=FT('ruzh') if stol.k else FT('ruzh2');m=((YC>690)&(YC<860)&(XX>345)&(XX<1575)).astype(np.float32)[...,None];return f
stol.k=1
def prod(f,t,g,x=960,duck=0.,post=None):                               # Британия за стойкой
    src=prod.bg;r=104;f=B(f,'gb',g,t,x,735+duck,r,S=ST(t,.5),post=post,**RIC);m=np.clip((YC-703)/2,0,1)*(np.abs(XX-960)<640);m=m[...,None].astype(np.float32);return f*(1-m)+src*m
def babochka(c,X,Y,R):                                               # бабочка продавца
    y=Y-R*.17
    for sg in(-1,1): poly(c,[(X,y),(X+sg*R*.34,y-R*.17),(X+sg*R*.34,y+R*.17)]);fs(c,'#c81e34',R*.03)
    c.new_path();c.arc(X,y,R*.075,0,7);fs(c,'#7a0c1c',R*.03)
def steklo(f,t,t0,x,y,sg,n=26,sd=1):
    d=t-t0
    if not 0<=d<1.5: return f
    Q=np.random.default_rng(sd).uniform(0,1,(n,4))
    def fn(c):
        for q in Q:
            X=x+sg*(200+1100*q[0])*d;Y=y+(q[1]-.5)*380+(q[2]-.6)*500*d+900*d*d;s=14+26*q[3];c.save();c.translate(X,Y);c.rotate(d*9*(q[3]-.5)+q[0]*6);poly(c,[(-s,-s*.6),(s,-s*.2),(s*.2,s)]);fs(c,'#d6f0ff',3);c.restore()
    return ov(f,fn)
def puli(f,t,a,b,n=5,sd=0):                                              # снаружи поливают магазин: трассеры из окон, щепки
    if not a<=t<b: return f
    for sg in(-1,1): f=tras(f,[(960+sg*980,560+40*sg,960-sg*(200+140*i),470+70*s_(t*3+i*2+sg),k) for i,(*_,k) in enumerate(och(t,0,0,1,1,.3*sg+sd,3.4,2))],6)
    for i in range(n): k=math.floor(t*4+i/n)/4;q=np.random.default_rng(int(k*4)*7+i+500).uniform(0,1,2);f=iskry(f,430+1060*q[0],360+290*q[1],t,k,12,.55)
    return f
def fon4(t): return FT('ruzh') if t<14.55 else FT('ruzh2')
def s1(t):                                                           # вбежали; маленькое; крыша
    k1,ob=10.35,14.55;tx,ty=tryas(t,(.35,30),(k1,16),(13.0,14),(ob,70),(19.95,40),(20.37,60));f=fon4(t);prod.bg=f.copy();f=zf(f,1.0,960,540)
    # продавец
    g=tk(tk(tk(A(CALM,lid=.30,yaw=.0),227,t,0,.26),229,t,0,.26),231,t,0,.26);g=dict(blink(g,t),lid=.28)
    if t<.9: g=A(CALM,lid=.45,py=.7)
    if 12.9<t<14.9: g=A(CALM,lid=.05,py=-.8)
    f=prod(f,t,g,post=babochka)
    f=puli(f,t,.5,14.0,4)
    for i,(x,s0) in enumerate(((455,.55),(1465,1.6))):                    # лампа отлетает
        pass
    e=ss(t,.25,.95);en=lambda n,sg,h:(mx(-200 if sg<0 else 2120,POL[n][0],e),POL[n][1]-240*math.sin(math.pi*e)*h,POL[n][2])
    f=steklo(f,t,.35,40,520,1,30,2);f=steklo(f,t,.42,1880,520,-1,30,3)
    # Бразилия
    x,y,r=en('br',-1,1.);du=.10*abs(s_(t*9));vs=19.95
    if t<vs:
        br=KRI(t) if t<3 or 13.8<t<15.5 else A(WOW,cl=.04+.05*abs(s_(t*5)),yaw=.3*s_(t*2.),px=.7*s_(t*2.)) if t<18.2 else tk(A(CALM,U=.28,D=.25,yaw=.25,px=.4),232,t,.02,.44)
        f=ten(f,x,1000,r);f=B(f,'br',br,t,x,y,r,sq=du if t<14 else 0,rot=-e*6.28 if e<1 else .04*s_(t*7),S=ST(t,1.4),**RIM)
        if t>18.0: q=ss(t,18.,18.4);f,_=stvol(f,'bazuka',x-60,y-r*.62+(1-q)*200,165,0,-1,0,t,1,.46)
    # США с пистолетиком
    x,y,r=en('us',-1,1.2);us=tk(A(HA if t<9 or 9.9<t<10.6 else CALM,yaw=.35,px=.6,py=-.2),228,t,.03,.40)
    if 10.45<t<13.6: us=A(CALM,U=.27,D=.25,yaw=.1,py=-.7 if t<11.4 else -.1,cl=.02)
    if t>ob: us=A(SCARE,cl=.02,mw=.13,yaw=.3,px=.5)
    f=ten(f,x,985,r);f=B(f,'us',us,t,x,y,r,rot=e*6.28 if e<1 else .03*s_(t*4),S=ST(t,1.2),capj=.3*max(0,s_((t-k1)*9))*math.exp(-(t-k1)*4) if t>k1 else 0,**RIM)
    if 8.2<t<14.3: q=ss(t,8.2,8.5);f,_=stvol(f,'pistol',x+r*.95,y-r*.9+(1-q)*200,110,.55+.5*math.exp(-(t-k1)*6)*(t>k1),1,k1<=t<k1+.09,t,2,.38);f=dym(f,x+r*1.5,y-r*1.4,t,k1,5,.35)
    if t>=k1:                                                         # выстрел сбил лампу
        d=t-k1;f=iskry(f,960,330,t,k1+.05,40);
    # Индия: набирает печенье
    x,y,r=en('in',1,.9);f=ten(f,x,1000,r);inn=A(SCARE,cl=.1) if t<3 or ob<t<ob+1 else A(CALM,yaw=-.35,px=-.6,cl=.05+.05*abs(s_(t*13)) if 5<t<14 else .02,mw=.15);f=B(f,'in',inn,t,x,y,r,rot=-e*6.28 if e<1 else .03*s_(t*5),S=ST(t+.7,1.2),**RIC)
    if 4.5<t<14.4:
        cy=(t*.9)%1;px_,py_=mx(1470,x-20,ss(cy,.1,.6)),mx(690,y-r*.75,ss(cy,.1,.6))-90*math.sin(math.pi*ss(cy,.1,.6));f=ov(f,lambda c:(c.arc(px_,py_,24,0,7),fs(c,'#c9853e',5),[(c.new_path(),c.arc(px_+a,py_+b,4,0,7),c.set_source_rgb(.25,.12,.05),c.fill()) for a,b in((-9,-6),(8,-3),(-2,9))])) if cy<.72 else iskry(f,x-20,y-r*.7,t,math.floor(t*.9)/.9+.8,10,.4,((.8,.5,.25),)) ;f=ruki(f,[(px_,py_+14,.34,0,1)]) if cy<.72 else f
    # Австралия: побольше… это крыша
    x,y,r=en('au',1,1.1);f=ten(f,x,985,r);au=tk(A(HA if t<14 else SMI,yaw=-.35 if t<12.6 else 0,px=-.6 if t<12.6 else 0,py=0 if t<12.6 else -.7),230,t,.03,.38)
    if t>ob+.8: au=A(SMI,yaw=-.35,px=-.6,py=-.1,cl=.02)
    pu=ss(t,12.7,13.2);dn=ss(t,14.2,ob);f=B(f,'au',au,t,x,y,r,sq=.12*pu*(1-dn)-.0,rot=e*6.28 if e<1 else .03*s_(t*5),S=ST(t,1.2),**RIC)
    if t>12.7:                                                       # балка потолка в руках
        by=mx(-60,150,0) if t<14.2 else mx(105,y-2*r-60,dn);bx=1430;an=.02*s_(t*40)*pu*(t<ob)+.05*s_(t*2.)*(t>ob)
        if t<14.2: f=trub(f,[(x-26,y-2*r-120+0*pu),(x-26,150)],14,'#8a8fa8');f=ruki(f,[(x-26,y-2*r-90+30*s_(t*20)*pu,.5,0,1),(x-20,y-2*r-20+30*s_(t*20)*pu,.5,0,-1)])
        else:
            def balka(c):
                c.save();c.translate(bx,by);c.rotate(an);rr(c,-290,-46,580,92,10);fs(c,lin(0,-46,0,46,[(0,'#a85c26'),(1,'#4a200c')]),9)
                for i in range(6): c.move_to(-270,-30+i*13);c.curve_to(-120,-36+i*13,90,-20+i*12,270,-28+i*12);c.set_source_rgba(.15,.05,.02,.5);c.set_line_width(3);c.stroke()
                for sg in(-1,1): c.move_to(sg*215,46);c.line_to(sg*215,118);c.set_source_rgb(.06,.04,.08);c.set_line_width(7);c.stroke();poly(c,[(sg*215-54,160),(sg*215-26,112),(sg*215+26,112),(sg*215+54,160)]);fs(c,'#d89a3a',6);c.arc(sg*215,162,20,0,7);fs(c,'#fff3c0',5)
                c.restore()
            f=ov(f,balka);f=ruki(f,[(x-90,by+52,.5,.2,-1),(x+90,by+52,.5,-.2,1)])
    if t>=ob:
        d=t-ob;Q=np.random.default_rng(6).uniform(-1,1,(34,4))
        def doski(c):
            for q in Q:
                X=960+q[0]*980;Y=-60+(1500+500*q[1])*d*(.5+d)+60*q[2]
                if Y<1000: c.save();c.translate(X,Y);c.rotate(q[2]*3+d*5*q[3]);L_=90+90*abs(q[1]);rr(c,-L_,-15,2*L_,30,5);fs(c,('#8a4a1e','#6a3414')[int(q[3]>0)],6);c.restore()
        f=ov(f,doski) if d<1.4 else f
        for i in range(6): f=dym(f,250+i*290,930,t,ob+.35+i*.05,12,2.0,(.80,.70,.62))
        f=FL(f,max(0,.35-(d)/.5))
    f=vzryv(f,30,560,t,3.6,230,sd=2);f=vzryv(f,1890,560,t,7.4,230,sd=3)
    for a,sg in((3.6,1),(7.4,-1)): f=steklo(f,t,a,960-sg*900,520,sg,16,int(a))
    if t>19.95:                                                       # выстрел влево, отдача уносит вправо сквозь стену
        d=t-19.95;f=vspyh(f,150,870,math.pi,360,t,1) if d<.12 else f;X=330-1500*d*2;f=spr(f,'raketa',X,890,165,270) if X>-200 else f;f=vzryv(f,10,640,t,20.12,420,sd=2);f=dym(f,260,880,t,19.95,16,1.6)
        w=d/.42
        if w<1: f=B(f,'br',A(WOW,cl=.36),t,mx(330,1760,w),mx(1000,640,w)-150*math.sin(math.pi*w),112,rot=w*9,S=ST(t,2.5),capj=.5,**RIM);f=linii(f,t,2200,600,30,.3)
        else: f=dyrB(f,1690,560,92,2)
        f=kirpichi(f,t,20.37,1700,560,50,1.3,4);f=dym(f,1690,600,t,20.37,16,1.8,(.8,.7,.65))
    return zf(f,1.0+0,960-tx,540-ty) if abs(tx)+abs(ty)>1 else f
STR=[cv2.resize(cv2.imread(GD+'bg/%s.jpg'%n)[...,::-1],(W,H),interpolation=cv2.INTER_AREA).astype(np.float32) for n in('stoit','stoit2')]
def s2(t):                                                           # отдача выносит Бразилию сквозь три стены
    u=(t-20.9);v=u*1500;D=[2,900,1760,2620];cam_=max(0,min(2350,v-620)) if u<2.2 else max(0,min(2350,2.2*1500-620))
    big=s2.big if s2.big is not None else None
    if big is None: s2.big=big=np.concatenate([STR[1],STR[0][:,:],STR[1][:,::-1]],1)
    tx,ty=tryas(t,*[(20.9+(d+100)/1500,34) for d in D[:4]]);x0=int(cam_+max(0,min(60,0)));f=big[:,x0:x0+W].copy()
    if abs(tx)+abs(ty)>1: f=zf(f,1.0,960-tx,540-ty)
    WX=[300,1180,2050,2950]
    for i,w in enumerate(WX):                                        # витрины с дырками в форме Бразилии
        tt=20.9+(w+60)/1500
        if t>tt: f=dyrB(f,w-cam_,620,112,i)
        f=kirpichi(f,t,tt,w-cam_,620,34,1.,i);f=dym(f,w-cam_,640,t,tt,10,1.3,(.8,.72,.7))
    X=v-60-cam_;Y=620+30*s_(u*9)
    if u<2.25: f=B(f,'br',A(WOW,cl=.34+.08*s_(t*20),yaw=-.2),t,X,Y+100,100,rot=u*7,S=ST(t,2.4),capj=.4,**RIM);f=linii(f,t,X,Y,30,.25);f=spr(f,'bazuka',X-190,Y+20,170,90,an=u*5)
    else:                                                          # приехал: фонарь
        X=WX[3]-cam_+330;w=t-23.15;sl=ss(w,0,.9)
        f=ten(f,X,915,90);f=B(f,'br',A(CALM,U=.27,D=.25,cl=.02,lid=.25,mw=.14,yaw=.1*s_(t*4)),t,X,mx(720,915,sl**2),100,rot=(1-sl)*-1.3+.04*s_(t*5),S=ST(t,1.2),post=lambda c,a,b,R:gari(c,a,b,R,.7),**RIM);f=zvezdy(f,X,mx(520,715,sl**2),120,t);f=iskry(f,X+60,700,t,23.15,60)
    return f
s2.big=None
def dyrB(f,x,y,r,i):                                                    # дыра в стене: шар и шапка Бразилии
    J_=np.random.default_rng(i).uniform(-.05,.05,40)
    def fn(c):
        for e,cl in((1.12,'#3a1a26'),(1.,'#0c0618')):
            c.new_path();[c.line_to(x+r*e*(1+J_[k])*math.cos(k*.157),y+r*e*(1+J_[k])*math.sin(k*.157)) for k in range(40)];c.close_path();c.set_source_rgb(*hx(cl));c.fill();rr(c,x-r*.92*e,y-r*1.30*e,r*1.84*e,r*.9,r*.4);c.set_source_rgb(*hx(cl));c.fill()
    return ov(f,fn)
def s3(t):                                                           # счёт за стену; Германия в очереди
    tx,ty=tryas(t,(38.9,14),(45.55,30));f=FT('ruzh2');prod.bg=f.copy();f=dyrB(f,1690,560,92,2)
    g=dict(blink(tk(tk(A(CALM,lid=.28,yaw=-.2 if t<30 else .1,px=-.4 if t<30 else .2),233,t,0,.26),236,t,0,.26),t),lid=.25)
    if t>43: g=A(CALM,lid=.02,U=.26,D=.24,py=.6,cl=.02)
    f=prod(f,t,g,post=babochka)
    u=ss(t,26.4,29.2);L_=int(60+700*u)
    def chek(c):                                                     # чек ползёт через весь магазин
        c.move_to(1165,668);c.curve_to(1100,770,960,752,880,790);c.curve_to(790,830,700,830,mx(840,520,u),mx(740,1010,u));c.set_source_rgb(*hx('#1a0a12'));c.set_line_width(66);c.stroke_preserve();c.set_source_rgb(*hx('#fffdf4'));c.set_line_width(56);c.stroke()
        for i in range(int(20*u)): q=i/20;X,Y=(mx(1100,860,q*2.5),mx(745,796,q*2.5)) if q<.4 else (mx(860,540,(q-.4)/.6),mx(796,985,(q-.4)/.6));c.move_to(X-16,Y-8);c.line_to(X+12,Y+8);c.set_source_rgb(.2,.2,.3);c.set_line_width(4);c.stroke()
    if 26.4<t<33.2: f=ov(f,chek)
    # США у стойки
    x,y,r=POL['us'];lk=ss(t,32.9,33.2);us=A(CALM,U=.27,D=.25,yaw=.35,px=.6,py=.3) if t<30 else tk(A(WOW if t>33.2 else SMI,U=.26,D=.24,yaw=mx(.35,-.4,ss(t,32.6,32.9)) if t<38.5 else .3,px=mx(.6,-.8,ss(t,32.6,32.9)) if t<38.5 else .5,cl=.02),235,t,.02,.30)
    jump=ss(t,43.9,44.6)
    G=(250,1005,124);gx=mx(-160,G[0],ss(t,28.9,29.7));sd=ss(t,38.6,39.3)*(1-ss(t,42.6,42.7)*0)
    if t<44.0: X=mx(x,x+190,ss(t,38.3,38.9));f=ten(f,X,y,r);f=B(f,'us',us,t,X,y,r,rot=.03*s_(t*4),S=ST(t,1.),**RIM)
    g=blink(tk(A(SUS,U=.16,D=.17,bt=0,yaw=.35,px=.6,py=-.1),234,t,0,.27),t,.4);gx=mx(gx,460,ss(t,38.6,39.3)) if t<44 else 460
    if t>43: g=A(CALM,yaw=.3,px=.5,py=.3,U=.24,D=.22)
    f=ten(f,gx,1005,124);f=B(f,'de',g,t,gx,1005,124,rot=.03*s_(t*7)*(t<29.8),h=abs(s_(t*7))*10*(t<29.7 or 38.6<t<39.3),S=ST(t,.4),**RIC)
    if 39.4<t<44.6:                                                   # фонарик: светит — а там граната без чеки
        q=ss(t,39.4,39.7);X,Y=gx+130,930-(1-q)*60+0;aim=mx(-.10,-.52,ss(t,41.0,41.5));tx_=mx(1500,1115,ss(t,41.0,41.5));ty_=mx(800,672,ss(t,41.0,41.5))
        if t>39.9:
            def luch(c): a=math.atan2(ty_-Y,tx_-X);n_=(-math.sin(a),math.cos(a));c.move_to(X+60*math.cos(a),Y+60*math.sin(a));c.line_to(tx_+n_[0]*95,ty_+n_[1]*95);c.line_to(tx_-n_[0]*95,ty_-n_[1]*95);c.close_path();c.set_source_rgba(1,.96,.7,.42);c.fill()
            f=ov(f,luch);f=glow(f,tx_,ty_,130,(255,240,180),.8)
        def fonarik(c): c.save();c.translate(X,Y);c.rotate(math.atan2(ty_-Y,tx_-X));rr(c,-70,-17,100,34,10);fs(c,'#2a2d48',6);poly(c,[(30,-17),(66,-32),(66,32),(30,17)]);fs(c,'#ffcf3a',6);c.restore()
        f=ov(f,fonarik);f=ruki(f,[(X-30,Y+8,.42,-.3,1)])
    # граната на стойке
    if t>40.6: f=spr(f,'granata',1115,672+(4*s_(t*60) if t>43 else 0),210,90,an=.25)
    # Индия и Австралия с печеньем, Бразилия вернулась
    x,y,r=POL['in'];inn=A(CALM,yaw=-.35,px=-.6,cl=.05+.05*abs(s_(t*13)),mw=.15) if t<41.6 else A(CALM,U=.29,D=.27,yaw=-.3,px=-.8,cl=.02) if t<43 else A(WOW,yaw=-.3,px=-.8)
    au=A(SMI,yaw=-.3,px=-.6) if t<41.6 else A(CALM,U=.25,yaw=-.35,px=-.7);
    if t<44.0:
        f=ten(f,x,y,r);f=B(f,'in',inn,t,x,y,r,rot=.03*s_(t*5),S=ST(t+.7,1.),**RIC);x,y,r=POL['au'];f=ten(f,x,y,r);f=B(f,'au',au,t,x,y,r,rot=.03*s_(t*5+1),S=ST(t,1.),**RIC)
    if 35.2<t<44.0: X=mx(2050,1790,ss(t,35.2,35.9));f=ten(f,X,1010,96);f=B(f,'br',A(CALM,U=.28,D=.26,yaw=-.35,px=-.7,cl=.02,lid=.2) if t<41.8 else KRI(t),t,X,1010,96,S=ST(t,1.),h=abs(s_(t*9))*20*(t<35.9),post=lambda c,a,b,R:gari(c,a,b,R,.6),**RIM)
    if t>=44.0:                                                       # все прыгают в окно
        for i,(n,x0,y0,r_) in enumerate((('us',800,985,128),('au',1330,985,124),('in',1620,1000,106),('br',1790,1010,96))):
            w=np.clip((t-44.0-(3-i)*.10)/.55,0,1)
            if w<1: f=B(f,n,A(WOW,cl=.3,yaw=.4),t,mx(x0,2080,w),mx(y0,640,w)-260*math.sin(math.pi*w),r_,rot=w*7,S=ST(t,2.),**(RIC if n in('au','in') else RIM))
        f=steklo(f,t,44.3,1880,520,-1,30,5)
    f=puli(f,t,26,44,2,.4)
    if t>45.55: f=vzryv(f,1115,690,t,45.55,700,0,sd=1);f=FL(f,ss(t,45.75,46.4))
    return zf(f,1.,960-tx,540-ty) if abs(tx)+abs(ty)>1 else f
def s4(t):                                                           # магазин взлетает на воздух, джип уносит всех; Германия в копоти с фонариком
    bo=46.75;tx,ty=tryas(t,(bo,80),(47.2,40),(48.4,30));f=zf(STR[0].copy(),1.04,960-tx,540-ty)
    f=vzryv(f,960,600,t,bo,640,sd=1);f=vzryv(f,520,640,t,bo+.25,360,sd=2);f=vzryv(f,1420,640,t,bo+.4,380,sd=3)
    Q=np.random.default_rng(9).uniform(-1,1,(30,5));d=t-bo
    for i,k in enumerate(('avtomat','minigan','bazuka','pistol','raketa','avtomat','bazuka','pistol','minigan','avtomat')):
        if 0<d<2.6: q=Q[i];Y=600-(900+300*q[1])*d+620*d*d;f=spr(f,k,960+q[0]*760*d,Y,130*(1+.5*d*abs(q[2])),90,an=q[3]*3+d*7*q[4]) if Y<1100 else f
    def pech(c):
        for i in range(10,30):
            q=Q[i];X,Y=960+q[0]*900*d,600-(800+400*q[1])*d+640*d*d
            if Y<1100: c.new_path();c.arc(X,Y,26,0,7);fs(c,'#c9853e',5);[(c.new_path(),c.arc(X+a,Y+b,4,0,7),c.set_source_rgb(.25,.12,.05),c.fill()) for a,b in((-9,-6),(8,-3),(-2,9))]
    f=ov(f,pech) if 0<d<2.8 else f
    q=ss(t,47.3,49.0);X=mx(300,2500,q**1.3)                              # джип уезжает вправо
    if q<1:
        y=985;p=170;f=ten(f,X,y,p*2.3)
        f=spr(f,'jeep',X,y,p,90)
        for n,g,a,b,r in(('au',A(GRIN,mw=.36,yaw=.3),-1.95,1.62,.38),('br',KRI(t),-1.20,1.66,.35),('in',A(WOW,yaw=.3),-.42,1.58,.31),('us',A(HA,yaw=.35),.22,1.58,.33)): f=B(f,n,g,t,X+a*p,y-b*p+r*p+3*s_(t*23+a),r*p,S=ST(t,1.5),**(RIC if n in('au','in') else RIM))
        f=spr(f,'jeep',X,y,p,90,clip=niz(y-1.28*p));f=zemlya(f,X-350,y,t,.8,6)
    if t>48.6:                                                       # из дыма — Германия, фонарик, чек
        x,y,r=960,980,150;e=ss(t,48.6,49.0);g=blink(A(CALM,U=.24,D=.22,yaw=.15,px=.3) if t<50.6 else A(SUS,yaw=.4,px=.8),t,.2);[f:=dym(f,960+(i-3)*70,900,t,48.4+i*.05,10,1.3,(.3,.25,.32)) for i in range(7)];f=ten(f,x,y,r);f=B(f,'de',g,t,x,y,r,S=ST(t,.4),post=lambda c,a,b,R:gari(c,a,b,R,1.),**RIC)
        X_,Y_=x+170,y-90;a=-.12+.05*s_(t*3);f=ov(f,lambda c:(c.save(),c.translate(X_,Y_),c.rotate(a),c.move_to(66,-24),c.line_to(900,-190),c.line_to(900,190),c.line_to(66,24),c.close_path(),c.set_source_rgba(1,.96,.7,.40*(1 if int(t*13)%7 else .1)),c.fill(),rr(c,-70,-17,100,34,10),fs(c,'#2a2d48',6),poly(c,[(30,-17),(66,-32),(66,32),(30,17)]),fs(c,'#ffcf3a',6),c.restore()));f=ruki(f,[(X_-30,Y_+8,.46,-.2,1)])
        f=ov(f,lambda c:(c.translate(x-190,y-150),c.rotate(-.10+.04*s_(t*2.5)),rr(c,-46,-80,92,190,4),fs(c,'#fffdf4',6),[(c.move_to(-30,-50+i*22),c.line_to(30-10*(i%3),-50+i*22),c.set_source_rgb(.25,.25,.35),c.set_line_width(5),c.stroke()) for i in range(6)]));f=ruki(f,[(x-180,y-70,.46,.2,-1)])
    return f
CAM={0:[(0,1.,960,540),(.8,1.,960,540),(1.2,1.8,960,600),(4.5,1.85,960,600),(4.8,1.5,700,760),(7.6,1.5,700,760),(8.0,1.,960,540),(8.9,1.,960,540),(9.2,1.45,820,680),(10.2,1.45,820,680),(10.5,1.0,960,540),(11.3,1.0,960,540),(11.5,1.6,1330,760),(12.6,1.6,1330,760),(12.9,1.,960,540),(15.2,1.,960,540),(15.6,1.5,1060,620),(18.4,1.5,1060,620),(18.7,1.6,430,820),(19.6,1.7,430,820),(19.95,1.,960,540),(20.9,1.,960,540)],
 1:[(20.9,1.,960,540),(23.2,1.,960,540),(23.9,1.6,1250,680),(25.7,1.65,1250,680)],
 2:[(25.7,1.5,960,620),(28.6,1.5,960,620),(29.2,1.,960,540),(29.8,1.7,430,820),(32.6,1.7,430,820),(33.1,1.75,560,800),(35.4,1.75,560,800),(35.8,1.15,960,600),(36.2,1.6,960,620),(38.3,1.6,960,620),(38.7,1.,960,540),(41.0,1.,960,540),(41.7,1.9,1080,640),(43.6,2.1,1090,640),(43.95,1.,960,540),(46.6,1.,960,540)],
 3:[(46.6,1.,960,540),(48.9,1.,960,540),(49.6,1.7,1000,800),(52.0,1.75,1000,800)]}
frame=mission('gm4',[s1,s2,s3,s4],C,CAM,[(0,4)],lambda t:1035000+t*700,lambda t:3370000+t*21000)
