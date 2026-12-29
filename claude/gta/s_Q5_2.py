from dvig2 import *
S=scena('Q5')
from dvig2 import T
# позы: кто как танцует
rob=lambda t:[-.22,.22,0,.25][int(t/T.BT)%4]
RO=dict(us=lambda t:rob(t) if t<T.T2 else .03*s_(t*3),br=lambda t:(.10*s_(t*3) if t<T.T2+1.2 else .55*math.sin(math.pi*t/T.BT/2) if t<T.T3+.4 else .03*s_(t*3)),au=lambda t:t*2.6 if 18.2<t<21.4 else .16*s_(t*6.28),**{'in':lambda t:.14*math.sin(math.pi*t/T.BT)})
GG=dict(us=lambda t:A(CALM,U=.17,D=.17,lid=.25,mw=.2) if 16<t<T.T2 else A(SCARE,cl=.1) if T.T2<t<T.T3 else A(CALM,U=.27,D=.25,cl=.02,yaw=.1,py=-.2) if t>35.5 and t<41 else HAR['us'](t),
 br=lambda t:A(WORRY,U=.25,D=.23,yaw=.2*s_(t*2),px=.4*s_(t*2)) if t<T.T2+1.2 else A(LAUGH,U=.24,D=.18,mw=.34) if t<T.T3+.3 else A(CALM,U=.27,D=.25,by=-.42,cl=.02,mw=.15) if t<47.6 else A(WOW,cl=.05),
 au=lambda t:A(GRIN,yaw=.3 if t>T.T2 and t<T.T3 else .15*s_(t*2),px=.6 if t>T.T2 and t<T.T3 else 0,mw=.34),**{'in':lambda t:A(SUS,U=.18,D=.18,yaw=.2*s_(t*1.3),px=.5*s_(t*1.3)) if t<T.T2 else A(SCARE,cl=.08) if t<T.T3 else HAR['in'](t)},
 de=lambda t:A(CALM,U=.20,D=.19),mx=lambda t:dict(SUS,U=.16,D=.17,bt=.2,mw=.2,yaw=.35*s_(t*1.5),px=.7*s_(t*1.5)) if t<T.T2 else A(ZLO,mw=.22) if t<T.T3+.3 else A(WOW,cl=.3),
 tr=lambda t:A(CALM,U=.28,D=.26,cl=.03,yaw=-.2,px=-.5) if 23<t<T.T3 else A(ZLO) if t<T.T3 else A(WOW,cl=.3),pl=lambda t:A(ZLO) if t<T.T3 else A(WOW,cl=.3),za=lambda t:A(ZLO) if t<T.T3 else A(WOW,cl=.3))
for e in T.EX:
    n=e['n']
    if n in GG: e['g']=GG[n]
    if n in RO: e['ro']=RO[n]
    elif e.get('gang'): e['post']=(lambda c,X,Y,R:tsep(c,X,Y,R));e['ro']=lambda t,n=n:(.05*s_(t*4+ord(n[0])) if t<T.T3+.55 else 1.35*min(1,(t-T.T3-.55)*4)*(1 if T.G0[n][0]>0 else -1))
    elif n not in GG: e['g']=lambda t,n=n:A(LAUGH if t<T.T1 else WOW,yaw=.2*s_(t*3+ord(n[0])));e['ro']=lambda t,n=n:.2*math.sin(math.pi*t/T.BT+ord(n[0]))
def stol(k,f): return f
def posle(k,f):
    t=k.t
    # оружие банды: выстрел на каждую долю
    if T.T1+1.2<t<T.T3+.5:
        for j,n in enumerate(('pl','za','tr','mx')):
            P=T.gg(n)(t);br=T.our('br')(t)
            fire=t>T.T2 and int(t/T.BT*2)%4==j and (t/T.BT*2)%1<.5
            cel=(br[0]*(-.9)+(.9 if j%2 else -.9),br[1]-1.2,.7+.5*(j%2)) if t>T.T2+1.2 else (P[0]*.6,3.,.8)
            C=(P[0]+.12,P[1]-.45,P[2]-.06);x,y,z,p=k.P(C);X=k.P(cel)
            if z<.7: continue
            sg=1 if X[0]>x else -1;an=max(-.9,min(.5,math.atan2(-(X[1]-y),abs(X[0]-x)))) if X[2]>.5 else -.3
            f=k.za(f,lambda w:stvol(w,'avtomat',x+sg*.2*p,y,p*.95,an,sg,fire,t,j,ruka=.0016*p)[0],z-.4)
            if t>T.T2: u=(t/T.BT*2)%4-j;f=puli_m(k,f,[((C[0]+sg*.5,C[1]-.3,C[2]+.1),(cel[0],cel[1]-3,cel[2]),u*1.7)],.035) if 0<=u<.6 else f
            if fire and t>T.T2+1.2: f=isk(k,f,(cel[0],cel[1],.1),math.floor(t/T.BT*2)/2*T.BT+.08,14,.7)
    if 24<t<T.T3+.3: P=T.our('br')(t);w=t*math.pi/T.BT;f=ruk(k,f,[((P[0]-.52,P[1]-.1,P[2]+.12+.28*math.sin(w)),.6,-1,.0014),((P[0]+.52,P[1]-.1,P[2]+.12-.28*math.sin(w)),-.6,1,.0014)],.5)
    if 16.<t<T.T2:
        for n in('us','in'): P=T.our(n)(t);q=int(t/T.BT)%2;f=ruk(k,f,[((P[0]-.5,P[1]-.1,P[2]+(.42 if q else -.12)),.5,-1,.0013),((P[0]+.5,P[1]-.1,P[2]+(-.12 if q else .42)),-.5,1,.0013)],.5)
    if t>T.T3: f=isk(k,f,(0,7.6,.6),T.T3+.8,90,1.6,cols=((1,1,1),(1,.5,.8),(.5,.9,1)));f=dymm(k,f,(0,7.4,.5),T.T3+.8,14,1.8,(.85,.8,.95),1.2)
    # табличка судьи
    if 37.4<t<41.1 or 46.2<t<47.65:
        C=(-.85,11.9,2.75+.02*s_(t*3));x,y,z,p=k.P(C);tx='8.9' if t<42 else '2nd'
        f=k.za(f,lambda w:ov(w,lambda c:(c.translate(x,y),c.rotate(-.05),rr(c,-.03*p,0,.06*p,.5*p,.01*p),fs(c,'#e8dcc8',.012*p),rr(c,-.34*p,-.44*p,.68*p,.5*p,.05*p),fs(c,'#ffffff',.025*p),nadpis(c,tx,0,-.08*p,.36*p,(.92,.12,.28),(1,1,1),.04))),z-.2);f=ruk(k,f,[((C[0],C[1]-.05,C[2]-.30),.1,1,.0014)],.3)
    # дым-машина
    if t>T.T4-.1:
        for i in range(7): f=dymm(k,f,((-1)**i*(1+i*.8),2.6+i*.6,.4),T.T4+i*.10,16,1.5+.2*i,(.80,.55,.85) if i%2 else (.55,.70,.90),3.2)
        q=ss(t,T.T4,T.T4+1.8)*.93;f=f*(1-q)+np.array([190,150,205],np.float32)*q
        for sg in(-1,1): f=glow(f,960+sg*mx(60,420,ss(t,T.T4+1.9,53.6)),610,mx(20,260,ss(t,T.T4+1.9,53.6)),(255,245,220),.9*ss(t,T.T4+1.9,T.T4+2.3))
    return f
frame=risuj(posle=posle)
main(frame)
