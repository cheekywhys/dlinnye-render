from dv2 import *
T=init('K');AT.update({214:1.45,216:3.6,217:5.76,219:7.35,220:8.8,221:10.8,222:12.75,223:18.4,224:25.2})
HK_=json.load(open(GD+'k_dyr.json')) if os.path.exists(GD+'k_dyr.json') else []
ZLB=dict(SUS,U=.17,D=.17,bt=.18,mw=.2)
def telefon(c,x,y,p,t):
    c.save();c.translate(x,y);c.rotate(.1+.12*s_(t*37)*(t<9.3));rr(c,-.10*p,-.19*p,.20*p,.38*p,.035*p);fs(c,'#17122a',.02*p);rr(c,-.085*p,-.165*p,.17*p,.32*p,.02*p);c.set_source_rgb(*hx('#3ad07a'));c.fill();nadpis(c,'MOM',0,.03*p,.085*p,(1,1,1),(.05,.3,.15),.08);c.new_path();c.arc(0,-.08*p,.035*p,0,7);c.set_source_rgb(1,.3,.4);c.fill();c.restore()
def struya(k,f,P,D,t0,t1,sd=0):                                         # из дырки хлещет горючее
    t=k.t
    if not t0<t<t1: return f
    g=min(1,(t-t0)*4);P_=[k.P((P[0]+D[0]*u*(1+.05*s_(t*13+sd)),P[1]+D[1]*u,max(.015,P[2]-(P[2]+.02)*u*u))) for u in np.linspace(0,g,14)];z=P_[0][2]
    if z<.7: return f
    e=min(1,(t-t0)*.9);x,y,_,p=k.P((P[0]+D[0]*1.05,P[1]+D[1]*1.05,.012))
    def fn(c):
        for m,cl in((1.35,'#8a5206'),(1.,'#ffb21e'),(.45,'#ffe48a')):
            if g>=1 and m>.5: c.save();c.translate(x,y);c.scale(1,.26);c.new_path();c.arc(0,0,p*(.12+.42*e)*(1 if m==1. else 1.10),0,7);c.restore();c.set_source_rgb(*hx(cl));c.fill()
            for (a0,b0,_z,q0),(a1,b1,_y,q1),u in zip(P_,P_[1:],np.linspace(0,1,13)): c.move_to(a0,b0);c.line_to(a1,b1);c.set_line_cap(1);c.set_source_rgb(*hx(cl));c.set_line_width(q0*(.055+.03*u)*m);c.stroke()
        if g>=1:
            for j in range(6): u=((t*2.7+j/6)%1);c.new_path();c.arc(x+p*.35*(j/2.5-1)*u,y-p*.35*math.sin(math.pi*u)*.8,p*.028,0,7);c.set_source_rgb(*hx('#ffb21e'));c.fill()
    return k.za(f,lambda w:ov(w,fn),z-.25)
def bandit(k,f,n):
    t=k.t;P,r,ro,s=T.gang(n,t)
    if s=='net' or t<.0: return f
    hid={'mx':(9.9,21.1),'pl':(9.7,17.5),'za':(9.8,T.JB),'tr':(10.,T.DIV)}[n]
    sp=max(math.exp(-((t*3.1+len(n)*.3+ord(n[0]))%1)*5),0)*(T.OG<t<17.4)
    if s=='let': g=A(WOW,cl=.36)
    elif s=='sad': g=tk(A(CALM,U=.27,D=.25,cl=.03,py=.0,by=-.45),224,k.f,.05,.44);g=blink(g,t) if t<25 else dict(g,U=.24)
    elif n=='mx': g=tk(ZLB,214,k.f,.03,.36) if t<4 else ZLB;g=A(SMI,yaw=.1,px=.2) if 18.3<t<20.4 else A(CALM,U=.28,D=.26,yaw=.35,px=.8,py=.3,cl=.02) if 20.4<=t<20.95 else A(WOW,cl=.3) if 20.95<=t<24 else g
    elif n=='pl':
        g=tk(ZLB,216,k.f,.03,.40);g=A(SMI,mw=.3,yaw=0) if 15<t<15.9 else A(SMI,mw=.24,yaw=-.35,px=-.7,py=.1) if 15.9<=t<16.35 else A(CALM,U=.29,D=.27,yaw=-.35,px=-.7,py=.2,cl=.02,mw=.13) if t<16.9 and t>16.3 else A(CALM,U=.29,D=.27,yaw=0,px=0,cl=.02,mw=.13) if 16.9<=t<17.6 else g
    elif n=='tr': g=tk(ZLB,217,k.f,.03,.38)
    else: g=ZLB
    if hid[0]<t<hid[1] and n in('za','tr'): g=A(ZLB)
    if s=='' and T.OG<t<17.4: g=zhmur(g,sp*.8)
    du=.14*max(0,s_(t*2.3+ord(n[1])))*(T.OG<t<17.4)*r;P=(P[0],P[1],P[2]-du)
    def post(c,X,Y,R):
        tsep(c,X,Y,R)
        if s=='sad': gari(c,X,Y,R,1.)
    f=sh2(k,f,n,g,P,r,.12,rot=ro+.05*s_(t*4+ord(n[0])),S=ST(t,1.2),post=post,**RIC)
    if s==''and t<21 and not(n=='pl' and t>14.8) and not(n=='mx' and t>18.2):             # автомат в руках
        h=T.hero(t);cel=(h[0],h[1]-1.0,1.0) if t>T.OG or n in('mx','za') else (4.,5.,.6) if n=='pl' and t<5.6 else (3.6,.8,.6) if n=='tr' and 5.5<t<8 else (h[0],h[1],1.0)
        fire=T.OG<t<17.2 and stre(t,ord(n[0])*.7,8) and (t<9.1 or t>10.2) and s_(t*2.3+ord(n[1]))<.55;sg=1 if k.P(cel)[0]>k.P(P)[0] else -1
        C=(P[0]+sg*.30,P[1]-.35,P[2]-.05+.05*s_(t*9));x,y,z,p=k.P(C);a,b,q,_=k.P(cel);an=math.atan2(-(b-y),abs(a-x));an=max(-.5,min(.7,an))
        if z>.7:
            f=k.za(f,lambda w:stvol(w,'avtomat',x,y,p*1.05,an,sg,fire,t,ord(n[0]),ruka=.0017*p)[0],z-.35)
            if t>T.OG: f=puli_m(k,f,ocher(t,(C[0]+sg*.8,C[1],C[2]+.1),(h[0],h[1]-1.2,.8),ord(n[0])*.1,4.,4,1.1))
    return f
def ogonek(k,f,P,t0,t1,R=.5,sd=0):                                      # горит на земле
    t=k.t
    if not t0<t<t1: return f
    x,y,z,p=k.P(P)
    if z<1: return f
    e=min(1,(t-t0)*3)
    return k.za(f,lambda w:ov(glow(w,x,y-p*R*.8,p*R*1.6,(255,110,30),.25),lambda c:P2.plamya(c,x,y,p*R*1.5*e,t,sd)),z-.3,1.5)
def frame(n):
    k=Kadr(n);t=k.t;f=k.img;h=T.hero(t);i=k.i
    for j,(x,y,t0) in enumerate(T.BO): f=ogonek(k,f,(x,min(y,12.4),.05),t0+.35,29.9,.5+.12*(j%3),j) if j%2==0 or j==1 else f
    L=[(k.P(T.gang(q,t)[0])[2],q) for q in('mx','pl','tr','za')];zh_=k.P(h[:3])[2]
    for z,q in sorted(L,reverse=True):
        if z>zh_: f=bandit(k,f,q)
    # свои
    sp=max(math.exp(-((t*4)%1)*5),0)*(T.OG<t<17.4)
    us=blink(A(SMI,yaw=.2*s_(t*.7),px=.4*s_(t*.7)),t) if t<T.OG else A(SCARE,yaw=.2*s_(t*2),px=.4*s_(t*2)) if t<21.4 else A(WOW,cl=.2) if t<24.6 else A(HA)
    br=A(WOW,cl=.10+.05*abs(s_(t*7)),yaw=.3*s_(t*2.3),px=.6*s_(t*2.3)) if t<10.7 else tk(A(WOW,U=.28,D=.26,yaw=.30,px=.6,by=-.5),221,k.f,.06,.46) if t<12.7 else A(WOW,cl=.25+.1*abs(s_(t*8)))
    inn=A(SCARE,yaw=.3*s_(t*1.9+1),px=.5*s_(t*1.9+1)) if t<7.2 else tk(A(WOW,U=.24,D=.22,by=-.2,cl=.05),219,k.f,.03,.40) if t<8.5 else tk(blink(A(CALM,yaw=.12,px=.25),t),220,k.f,.02,.34) if t<11 else tk(blink(A(HA,yaw=.12,px=.2),t),222,k.f,.03,.36) if t<15.1 else blink(A(CALM,yaw=.12,px=.25,cl=.03+.05*abs(s_(t*6))*(t<20)),t)
    au=A(SMI,yaw=.2*s_(t*.8),px=.4*s_(t*.8)) if t<18.3 else tk(A(GRIN if t<20 else SMI,yaw=-.25,px=-.5),223,k.f,.03,.38) if t<21.6 else A(GRIN,mw=.36)
    if n>0 and T.OG<t<21: us=zhmur(us,sp*.8);br=zhmur(br,sp*.6) if not 10.7<t<12.7 else br
    G=dict(us=us,br=br,au=au);G['in']=inn;J=T.jip2(t)
    f=ekip(k,f,G,h,T.mesto)
    if 8.35<t<24.3: P,r=T.mesto('in',t);C=(P[0]+.33,P[1]-.10,P[2]+.30+.04*s_(t*3));x,y,z,p=k.P(C);f=k.za(f,lambda w:ov(w,lambda c:telefon(c,x,y,p,t)),z-.35) if z>.7 else f;f=ruk(k,f,[((C[0]+.02,C[1]-.02,C[2]-.16),.1,1,.0012)],.45)
    if 18.35<t<22.6:                                                  # Австралия целится в бочки из базуки
        e=ss(t,18.35,18.7);P,r=T.mesto('au',t);C=(P[0]-.42,P[1]-.12,P[2]+.12-(1-e)*.9);x,y,z,p=k.P(C);cel=(-3.6,2.7,.6) if t>20.4 else (-5,12,1.);a,b,q,_=k.P(cel);an=max(-.7,min(.6,math.atan2(-(b-y),-(a-x))));fi=21.55
        if z>.7 and i!=8: f=k.za(f,lambda w:stvol(w,'bazuka',x,y,p*.92,an,-1,fi<=t<fi+.1,t,ruka=.0018*p)[0],z-.4)
    if 0:                                # свои отстреливаются: Австралия навскидку
        if t<18.2: P,r=T.mesto('au',t);sg=-1 if s_(t*1.7)>0 else 1;C=(P[0]+sg*.38,P[1]-.2,P[2]);x,y,z,p=k.P(C);fr_=stre(t,2,8);f=k.za(f,lambda w:stvol(w,'pistol',x,y,p*1.1,.05*s_(t*9),sg,fr_,t,9,ruka=.0017*p)[0],z-.35) if z>.7 else f
    for z,q in sorted(L,reverse=True):
        if z<=zh_: f=bandit(k,f,q)
    # искры и пыль
    if T.OG<t<21:
        for q in range(6): b=math.floor(t*10)/10-q/10.;r=np.random.default_rng(int(b*100)+3).uniform(-1,1,3);f=isk(k,f,(h[0]+r[0]*1.0,h[1]-2.2+r[1]*.6,.6+.3*r[2]),b,8,.5) if b>T.OG else f
        for a,P in HK_: f=dymm(k,f,(P[0],13.7,P[2]),a,4,.7,(.75,.6,.58),.5)
    f=isk(k,f,(0,13.6,1.5),.05,70,1.6);[f:=dymm(k,f,(x,13.4,.9),.05+.02*j,14,2.6,(.75,.6,.58),1.3) for j,x in enumerate((-2,0,2))]
    # бочка Польши течёт
    B0=T.BO[0]
    for j,(a,z,dx) in enumerate(((15.35,.75,-.5),(15.75,.45,-.7),(16.2,.95,.2))): f=struya(k,f,(B0[0]+dx*.5,B0[1]-.42,z),(dx*.9,-.8),a,B0[2],j);f=isk(k,f,(B0[0]+dx*.5,B0[1]-.42,z),a,18,.6)
    B1=T.BO[1]
    for j,(a,z,dx) in enumerate(((20.5,.75,.4),(20.8,.5,-.5))): f=struya(k,f,(B1[0]+dx*.5,B1[1]-.42,z),(dx*.9,-.8),a,B1[2],j)
    # взрывы
    for j,(x,y,t0) in enumerate(T.BO): f=babah(k,f,(x,y,1.1),t0,2.5 if j<2 else 2.2,j)
    f=babah(k,f,(*T.JP[:2],1.2),T.JB,3.4,3);f=babah(k,f,(-7.6,11.6,1.),T.DIV,2.6,2)
    if T.BAS<t<T.BAS+2.2:                                              # вода из бассейна столбом
        from s_I_2 import vspl
        for j,(x,y) in enumerate(((8,4),(10.4,5.4),(9.2,2.6))): f=vspl(k,f,(x,y,.1),T.BAS+.07*j,1.9)
    if T.BAS+1.0<t<27.6:                                               # вода льётся сверху дождём
        g=(1-ss(t,26.6,27.6));f=ov(f,lambda c:[(c.move_to(X,Y),c.line_to(X-6,Y+46),c.set_line_cap(1),c.set_source_rgba(.75,.93,1,.6*g),c.set_line_width(5),c.stroke()) for X,Y in[((q*137.3)%1960,((q*211.7+t*1500*(1+.3*(q%3)))%1240)-80) for q in range(70)]])
    if 24.9<t<27.4:                                                   # фламинго шлёпается на голову
        P,r,_,_=T.gang('mx',t);u=min(1,max(0,(t-26.45)/.28));X=(P[0]+.05,P[1]-.05,P[2]+.46+3.*(1-u)**1.);x,y,z,p=k.P(X)
        if t>26.45: f=ov(f,lambda c:(c.translate(x,y),c.rotate(.2*math.exp(-max(0,t-26.73)*5)*s_((t-26.73)*22)),c.scale(p*.55,p*.55),c.save(),c.scale(1.35,.8),c.new_path(),c.arc(0,-.35,.42,0,7),c.restore(),fs(c,'#ff5a9a',.05),c.move_to(-.45,-.35),c.curve_to(-1.05,-.6,-.5,-1.0,-.75,-1.25),c.set_source_rgb(*hx('#1a0a12')),c.set_line_width(.25),c.stroke_preserve(),c.set_source_rgb(*hx('#ff5a9a')),c.set_line_width(.16),c.stroke(),c.new_path(),c.arc(-.75,-1.25,.13,0,7),fs(c,'#ff5a9a',.05),poly(c,[(-.86,-1.27),(-1.08,-1.14),(-.84,-1.16)]),fs(c,'#17122a',.02)));f=isk(k,f,(P[0],P[1],P[2]+.5),26.73,14,.5)
    if t>T.UEZ: f=kopot(k,f,lambda q:(*T.jip2(q)[:2],.3),T.UEZ,29.8,1.,.07,(.8,.72,.7))
    return fin(f,k.f,4,778000+(180000*ss(t,23,24))+k.f*300,2030000+k.f*28000)
if __name__=='__main__': main(frame)
