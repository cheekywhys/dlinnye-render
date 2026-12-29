from dv2 import *
T=init('L');AT.update({225:2.35,226:10.55})
from s_K_2 import telefon
AT.clear();AT.update({225:2.35,226:10.55});P2.T=T
def frame(n):
    k=Kadr(n);t=k.t;f=k.img;h=T.hero(t);i=k.i
    for j,(x,g,a,b) in enumerate(T.KP):
        P=T.kp(j,t)
        if P is None: continue
        if t<b:
            f=kopbal(k,f,P,t,j)
            for sg in(-1,1):
                if stre(t,j*2+sg,8): f=pal(k,f,lok_((sg*1.12,-1.2,1.15),P),(h[0]+sg*.6,h[1]-3,1.4),.36,j*5+sg)
            f=puli_m(k,f,ocher(t,lok_((1.1,-1.4,1.15),P),(h[0]+.8*(-1)**j,h[1]-6,1.4),j*.13,4.,1,1.4))
        else:
            d=t-b;Q0=T.kp(j,b-.001)
            for sg in(-1,1):
                C=lok_((sg*1.,-.3,1.26),Q0);X=(C[0]+sg*3.*d,C[1]-9*d,C[2]+(7+sg)*d-6*d*d)
                if X[2]>0: f=sh2(k,f,('fr','it','jp','gb')[(j*2+(sg>0))%4],A(WOW,cl=.35),X,.26,rot=d*9*sg,S=ST(t,2.),**RIC)
            f=babah(k,f,(Q0[0],Q0[1]-1.-6*0,1.3),b,2.5,j);f=kopot(k,f,lambda q:(lambda w:tuple(w[:3,3]+np.array([0,0,1.])))(P2M(T.kp(j,q))),b,b+1.6,1.1,.09,(.18,.15,.2)) if d<2.2 else f
    og=T.OG(t);dro=.06*s_(t*63)*og
    # Бразилия: пулемёт сам её возит
    ug=math.sin(t*1.9)*.55+.25*math.sin(t*4.3) if og else 0
    br=A(WOW,cl=.20+.16*abs(s_(t*13)),yaw=.3*math.sin(t*1.9),px=.6*math.sin(t*1.9)) if og else A(CALM,U=.29,D=.27,cl=.03,mw=.13)
    if t<.9: br=A(WOW,cl=.06,yaw=-.2,px=-.3)
    br=tk(br,225,k.f,.06,.46) if 2.3<t<3.85 else br
    us=blink(A(HA,yaw=.15*s_(t*.8),px=.3*s_(t*.8)),t) if t<9.8 else blink(A(SMI,yaw=-.25,px=-.5),t)
    inn=A(SCARE,cl=.12,yaw=.2,py=-.4) if t<8.9 else A(CALM,yaw=.15,px=.4) if t<10.4 else tk(blink(A(HA,yaw=-.05,px=-.1),t),226,k.f,.03,.36)
    au=A(GRIN,mw=.36,yaw=-.15,px=-.3);G=dict(us=us,br=br,au=au);G['in']=inn
    mesto=lambda n_,q:(lambda P,r:((P[0]+dro+(.10*math.sin(t*1.9) if n_=='br' else 0),P[1],P[2]+abs(dro)*.6),r) if n_=='br' else (P,r))(*T.mesto(n_,q))
    f=ekip(k,f,dict(br=br),h,mesto,capj=.10*og)
    # пулемёт на дуге
    C=lok_((-.02+dro,.90,2.62),h);A_=(C[0]+math.sin(ug)*30,C[1]+30,2.4);x,y,z,p=k.P(C)
    if z>.7:
        sg=1 if math.sin(ug)>=0 else -1;an=.10+.25*(1-abs(math.sin(ug)));f=k.za(f,lambda w:stvol(w,'minigan',x,y,p*(.62+.35*abs(math.sin(ug))),an,sg,og and int(t*30)%2==0,t,3,ruka=.0016*p)[0],z-.2)
        if og:
            f=glow(f,x+sg*p*.7,y-.2*p,p*.9,(255,170,60),.35*(int(t*30)%2));f=puli_m(k,f,ocher(t,(C[0]+sg*.7,C[1]+.4,2.4),(C[0]+math.sin(ug)*14,C[1]+24,1.4),.3,6.,6,1.6),.035)
            for q in range(5):                                         # гильзы
                u=((t*5+q/5)%1)*.5;X=(C[0]-sg*(.3+2.*u),C[1]-.3-1.5*u,C[2]+1.8*u-5.5*u*u);a,b_,c_,pp=k.P(X);f=ov(f,lambda c:(c.translate(a,b_),c.rotate(u*30+q),rr(c,-.05*pp,-.018*pp,.10*pp,.036*pp,.012*pp),fs(c,'#ffc93a',max(1,.008*pp)))) if c_>.7 else f
        elif t<11: f=dymm(k,f,(C[0]+.6,C[1],2.6),9.75,8,.7,(.9,.88,.92),1.)
    f=ekip(k,f,{q:G[q] for q in('us','in','au')},h,mesto)
    f=ruk(k,f,[(lok_((.40+sg*.18,-.72,1.40),h),sg*.4,-sg,.0012) for sg in(-1,1)],.35)
    if t>9.3: P,r=T.mesto('in',t);e=ss(t,9.3,9.8);C=(P[0]-.34,P[1]-.14,P[2]+.05-(1-e)*.8);x,y,z,p=k.P(C);f=k.za(f,lambda w:ov(w,lambda c:telefon(c,x,y,p,t)),z-.35);f=ruk(k,f,[((C[0]-.02,C[1]-.02,C[2]-.16),-.1,-1,.0012)],.45)
    return fin(f,k.f,4,968000+k.f*4500,2860000+k.f*38000)
if __name__=='__main__': main(frame)
