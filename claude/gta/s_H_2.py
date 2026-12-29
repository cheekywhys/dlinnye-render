from dv2 import *
T=init('H');AT.update({47:.75,48:3.2})
def frame(n):
    k=Kadr(n);t=k.t;f=k.img;h=T.hero(t);H_=T.heli(t);i=k.i
    f=kopbal(k,f,T.kd(0,t),t,0);f=kopbal(k,f,T.kd(1,t),t,1)
    for j in(0,1):
        P=T.kd(j,t)
        for sg in(-1,1):
            if stre(t,j*2+sg,8) and .6<t<6.3: f=pal(k,f,lok_((sg*1.12,-1.2,1.15),P),(h[0],h[1]-3,1.),.38,j*5+sg)
    if t<T.POP:                                                       # луч и очередь с вертолёта
        A0=tm(H_,(0,-1.9,.35));a=k.P(A0);b=k.P((h[0]+.8*s_(t*2.1),h[1]+.5*s_(t*1.7),.4));p=b[3]*1.35
        if min(a[2],b[2])>.7:
            an=math.atan2(b[1]-a[1],b[0]-a[0]);nx_,ny_=-math.sin(an),math.cos(an);g=min(1,max(0,(t-.6)*3));f=k.za(f,lambda q:ov(q,lambda c:(c.move_to(a[0]+nx_*6,a[1]+ny_*6),c.line_to(b[0]+nx_*p,b[1]+ny_*p),c.line_to(b[0]-nx_*p,b[1]-ny_*p),c.line_to(a[0]-nx_*6,a[1]-ny_*6),c.close_path(),c.set_source_rgba(1,.98,.85,.16*g),c.fill())),h[1]-k.K[0][1]+1.2);f=glow(f,a[0],a[1],.6*a[3],(255,250,225),.9*g)
        if t>1.6:
            M_=tm(H_,(1.22,-2.1,.62));X=(h[0]+1.8*s_(t*2.7),h[1]+1.5*s_(t*3.9),.1);f=puli_m(k,f,ocher(t,M_,X,.2,5.,4,1.1));f=pal(k,f,M_,X,.7,3) if stre(t,1,13) else f
            for q in range(5): b_=math.floor(t*9)/9-q/9.;r=np.random.default_rng(int(b_*90)+7).uniform(-1,1,2);f=isk(k,f,(T.hx(b_)+1.8*s_(b_*2.7)+r[0]*.9,T.Yh(b_)+1.5*s_(b_*3.9)+r[1],.06),b_,9,.6)
    for j,(x,t0,dy) in enumerate(T.BO): f=babah(k,f,(x*.96,T.Yh(t0)+dy+2,1.1),t0,1.9,j)
    sp=max(math.exp(-((t*4)%1)*4),0)*(1.6<t<6.2)
    us=A(HA,yaw=-.1,px=-.3,py=-.5) if t<2.9 else tk(A(WOW,U=.25,D=.22,by=-.25,yaw=-.35 if 4.4<t<5.6 else .05,px=-.7 if 4.4<t<5.6 else 0),48,k.f,.05,.44)
    br=tk(A(WOW,U=.29,D=.27,yaw=-.1,px=-.2,py=-.7),47,k.f,.05,.44) if t<2.8 else A(WOW,cl=.25+.12*abs(s_(t*9)),yaw=.45,px=.6)
    au=A(SMI,py=-.6,px=-.3) if t<5.2 else dict(A(HA,yaw=.1,py=-.5,px=-.2),**(dict(U=.05,lid=1.) if 5.8<t<6.1 else {})) if t<T.POP else A(GRIN,mw=.36)
    G=dict(us=zhmur(us,sp*.5),br=br,au=au);G['in']=zhmur(A(SCARE,cl=.12,py=-.4),sp*.8)
    if 5.35<t<8.3:                                                    # базука вверх
        e=ss(t,5.35,5.7);P,r=T.mesto('au',t);C=(P[0]-.42,P[1]-.05,P[2]+.20-(1-e)*.9+.12*math.exp(-max(0,t-T.PUSK)*7)*(t>T.PUSK));x,y,z,p=k.P(C);H2=T.heli(min(t,T.POP));a,b,q,_=k.P((H2[0],H2[1],H2[2]+1.4));an=math.atan2(-(b-y),a-x) if t<T.PUSK+.1 else 2.2;fl=-1 if math.cos(an)<0 else 1;f=k.za(f,lambda w:stvol(w,'bazuka',x,y,p*.92,(an if fl>0 else math.pi-an),fl,T.PUSK<=t<T.PUSK+.1,t,ruka=.0018*p)[0],z-.4)
        if T.PUSK<=t<T.POP: u=(t-T.PUSK)/(T.POP-T.PUSK);X=[mx(m,n_,u) for m,n_ in zip(C,(H2[0],H2[1],H2[2]+1.4))];x2,y2,z2,p2=k.P(X);f=kopot(k,f,lambda q:[mx(m,n_,(q-T.PUSK)/(T.POP-T.PUSK)) for m,n_ in zip(C,(H2[0],H2[1],H2[2]+1.4))],T.PUSK,T.POP,.7,.05,(.95,.9,.95));f=vspyh(f,x2,y2,-an+math.pi,.7*p2,t);f=spr(f,'raketa',x2,y2,p2*1.3,90,an=-an)
    f=ekip(k,f,G,h,T.mesto);f=rul_(k,f,h)
    if 3.0<t<5.5: P,r=T.mesto('br',t);U,_=T.mesto('us',t);f=ruk(k,f,[((U[0]-.10,U[1]-.42,U[2]+.10),.5,1,.0013),((U[0]-.22,U[1]-.42,U[2]-.18),.3,1,.0013)],.5)
    # подбили
    Q=T.heli(T.POP);f=babah(k,f,(Q[0],Q[1],Q[2]+1.6),T.POP,2.6,0,0)
    if t>T.POP: f=kopot(k,f,lambda q:(lambda w:(w[0],w[1],w[2]+2.))(T.heli(q)),T.POP,9.,1.5,.07,(.16,.13,.18));f=glow(f,*k.P(tm(H_,(0,1.5,2.5)))[:2],.8*k.P(tm(H_,(0,1.5,2.5)))[3],(255,130,40),.6) if t<T.ZEM else f
    Z=T.heli(T.ZEM);f=babah(k,f,(Z[0],Z[1]-.5,1.6),T.ZEM,5.0,2);f=babah(k,f,(Z[0]+2.2,Z[1]-3,1.6),T.ZEM+.22,3.4,1);f=babah(k,f,(Z[0]-1.5,Z[1]+2,1.6),T.ZEM+.38,3.,4)
    return fin(f,k.f,4,659000+k.f*3000,1280000+k.f*26000)
main(frame)
