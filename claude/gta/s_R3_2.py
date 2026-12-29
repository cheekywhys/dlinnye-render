from dvig2 import *
from gl import furazhka
S=scena('R3')
from dvig2 import T
G=dict(mx=lambda t:A(ZLO,mw=.24) if t<T.TB else A(WOW,cl=.3) if t<T.TB+1.2 else A(CALM,U=.12,D=.12,lid=.55,mw=.12),de=lambda t:A(CALM,U=.20,D=.19),
 br=lambda t:A(WOW,cl=.1,py=.5) if 12.5<t<17.4 else A(WORRY,U=.24,D=.22,by=-.36) if 20<t<29.4 else A(WOW,cl=.05,py=-.6) if 29.4<t<33 else HAR['br'](t),us=lambda t:A(SUS,U=.2,D=.2) if 9<t<12.5 else A(SCARE,cl=.1) if 12.5<t<19 else A(CALM,U=.2,D=.2,by=-.38) if 20<t<30 else A(WOW,cl=.05) if 33<t<36.4 else HAR['us'](t),**{'in':lambda t:A(SCARE,cl=.1) if t<19 else A(SUS,U=.18,D=.18,yaw=.3,px=.6) if t<29 else HAR['in'](t)})
for e in T.EX:
    e['g']=G[e['n']]
    if e['n']=='mx': e['post']=lambda c,X,Y,R:tsep(c,X,Y,R);e['ro']=lambda t:.05*s_(t*5) if t<T.TB else (t-T.TB)*7 if t<T.TB+.9 else .35
def mini(k,f):                                                        # два миниган у главаря
    t=k.t;P=T.mxx(t)
    if not P or t>T.TB: return f
    og=9.3<t
    for sg in(-1,1):
        C=(P[0]+sg*.62,P[1]-.35,P[2]-.05);x,y,z,p=k.P(C);X=k.P((sg*2.,-2,.5));an=-.35 if og else .5+.05*s_(t*3)
        if z>.7: f=k.za(f,lambda w:stvol(w,'minigan',x,y,p*.62,an,sg,og and int(t*30+sg)%2==0,t,sg+2,ruka=.0016*p)[0],z-.5)
        if og: ce=(sg*1.8+1.6*s_(t*2.3+sg),.3+1.5*s_(t*1.7),.5);f=puli_m(k,f,ocher(t,(C[0]+sg*.5,C[1]-.6,C[2]-.1),ce,.3*sg+.4,5.,4,1.2),.05);f=isk(k,f,ce,math.floor(t*6)/6.,12,.9);f=dymm(k,f,ce,math.floor(t*3)/3.,3,.5,(.85,.8,.75),.6)
    return f
def granata_(k,f):
    P=T.gran(k.t)
    if P is None: return f
    x,y,z,p=k.P(P);f=k.za(f,lambda w:spr(w,'granata',x,y,p*.75,90,an=.3*s_(k.t*5) if k.t<16.5 else k.t*9),z-.35) if z>.7 else f
    if k.t<16.5: f=ruk(k,f,[((P[0]+.16,P[1]-.05,P[2]-.10),-.3,1,.0013)],.45)
    if 12.6<k.t<13.0 or k.t>13: f=glow(f,x,y,p*.25,(255,60,40),.4*(int(k.t*(4+2*(k.t-12.6)))%2))
    return f
def meshki(k,f):                                                      # мешки главаря в его машине
    from gl import T as TT,on
    if k.t<38: return f
    S_=T.SUP(k.t)
    for sg in(-1,1):
        x,y,z,p=k.P(lok_((sg*.42,1.55,1.15),S_));f=k.za(f,lambda w:ov(w,on(TT(x,y,p*.0032,.1*sg),meshok,k.t)),z+.3) if z>.7 else f
    return f
def posle(k,f):
    t=k.t;f=meshki(k,f);f=mini(k,f)
    if 9.6<t<12.4 and int(t*8)%8<5:                                   # США отстреливается
        P=T.our('us')(t);C=(P[0]+.1,P[1]-.4,P[2]);x,y,z,p=k.P(C);f=k.za(f,lambda w:stvol(w,'avtomat',x+.2*p,y,p*.95,.5,-1,int(t*9)%2==0,t,3,ruka=.0016*p)[0],z-.4);f=puli_m(k,f,ocher(t,(C[0]-.4,C[1]+.6,C[2]+.3),(.5*s_(t*5),10,5.),.2,5.,2,.8),.04)
    f=granata_(k,f)
    if t>T.TB+.7: f=dymm(k,f,(0,8.6,.6),T.TB+.75,16,2.4,(.82,.74,.70),1.6)
    if t>T.TB+.9 and t<41: f=kopot(k,f,lambda u:tuple(np.array(T.mxx(u))+np.array([0,0,.5])),T.TB+1,30.,.35,.22,(.2,.18,.2)) if t<31 else f
    b=T.our('br')(t)
    if b and (20.<t<29.4 or 38.4<t<41.5): C=(b[0]+.05,b[1]-.45,b[2]-.42);f=shl3(k,f,C,.40,.05*s_(t*2));f=ruk(k,f,[((C[0]+sg*.30,C[1]-.05,C[2]-.05),sg*.3,-sg,.0012) for sg in(-1,1)],.35)
    if t<T.TO:                                                        # фуражка на замке
        x,y,z,p=k.P((0,1.3,3.22+(.05*abs(s_(t*7)) if t>32.4 else 0)));r=p*.40;f=k.za(f,lambda w:ov(w,lambda c:(c.translate(x,y+r*.6),c.scale(r,r),furazhka(c,0))),z-.6) if z>.7 else f
        if t>32.2: f=isk(k,f,(0,1.2,2.6),32.3,10,.4)
    else: f=dymm(k,f,(0,1.2,2.2),T.TO,12,1.4,(.88,.70,.45),1.)
    if t>T.TD+.8:                                                     # очереди полиции
        for i in range(4):
            P=T.KOPY(i,t)
            if P:
                for sg in(-1,1):
                    n=BLZ[i%4][sg>0]
                    with policaj(n): f=sh2(k,f,n,ZLO,lok_((sg*1.0,-.30,1.24+.08*s_(t*4+i+sg)),P),.27,rot=.06*s_(t*7+i),S=ST(t,1.),**RIC)
            if P and t<T.TF+1.5: f=puli_m(k,f,ocher(t,(P[0],P[1]-.5,1.1),(T.SUP(t)[0],T.SUP(t)[1],.8),i*.23,4.,2,1.4))
        f=isk(k,f,(T.SUP(t)[0]-.8,T.SUP(t)[1],.7),math.floor(t*6)/6,10,.8)
    if t>T.TF: f=kopot(k,f,lambda u:(T.SUP(u)[0],T.SUP(u)[1]+1.6,.2),T.TF,46.2,.9,.06,(.85,.8,.85))
    return f
frame=risuj(posle=posle)
if __name__=='__main__': main(frame)
