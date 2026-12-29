from dv2 import *
T=init('B');AT.update({201:.7,202:2.75,10:5.7,11:9.75,12:12.75,203:14.7,204:16.4})
KRIK=lambda t:A(WOW,cl=.20+.18*abs(s_(t*9)),yaw=.25*s_(t*3),px=.4*s_(t*3))
def megaf(c,x,y,s,a): c.save();c.translate(x,y);c.rotate(a);poly(c,[(-s*.5,-s*.22),(s*.6,-s*.6),(s*.6,s*.6),(-s*.5,s*.22)]);fs(c,'#f4f4f8',s*.06);poly(c,[(s*.6,-s*.6),(s*.78,-s*.62),(s*.78,s*.62),(s*.6,s*.6)]);fs(c,'#e8323c',s*.06);rr(c,-s*.35,s*.1,s*.2,s*.5,s*.05);fs(c,'#2a2d48',s*.05);c.restore()
def frame(n):
    k=Kadr(n);t=k.t;f=k.img;h=T.hero(t);s=T.sejf(t);b=T.bra(t);i=k.i;ob=T.OB(t)
    for j in(0,1):
        P=T.zasl(j,t)
        if t<T.ZAS: f=kopbal(k,f,P,t,j,g=A(SCARE) if t>18.6 else ZLO)
        else:
            for sg in(-1,1): d=t-T.ZAS;C=(P2M(T.zasl(j,T.ZAS-.01))@np.array([sg,-.3,1.3,1]))[:3];n_=('fr','it','jp','gb')[j*2+(sg>0)];f=sh2(k,f,n_,A(WOW,cl=.35),(C[0]+sg*3.*d+(-1,1)[j]*1.5*d,C[1]-6*d,C[2]+(6.5+sg)*d-6*d*d),.27,rot=d*9*sg,S=ST(t,2.)) if C[2]+(6.5+sg)*d-6*d*d>0 else f
    # Германия
    P=T.kopD(t);C=lok_((-1.0,-.35,1.26),P);g=blink(tk(A(SUS,U=.16,D=.17,bt=0,yaw=-.15,px=-.3),11,k.f,0,.26),k.f,.3);f=sh2(k,f,'de',g,C,.33,rot=.03*s_(t*5),S=ST(t,.5),**RIC)
    if 9.3<t<12.7: x,y,z,p=k.P((C[0]-.30,C[1]-.42,C[2]-.02));e=ss(t,9.4,9.7)*(1-ss(t,12.5,12.7));f=k.za(f,lambda q:ov(q,lambda c:megaf(c,x,y+(1-e)*.5*p,.30*p,-.05+math.pi*0)),z-.5);f=ruk(k,f,[((C[0]-.34,C[1]-.28,C[2]-.16),0,1,.0011)],.6)
    # трос
    zad=lok_((0,2.45,.75),h);per=lok_((0,-2.5,.7),h);sj=tm(s,(0,-1.0 if ob<.5 else 1.0,1.05))
    if t<T.ZAS+.1:
        f=trosik(k,f,(b[0],b[1],b[2]+.25),sj,.12);f=trosik(k,f,zad if ob<.5 else per,(b[0],b[1],b[2]+.25),.18)
    f=isk(k,f,(s[0]+.7,s[1]-.6,.05),math.floor(t*7)/7,9,.5);f=isk(k,f,(b[0],b[1],.05),math.floor(t*6)/6,7,.4) if t<T.ZAS else f
    def ek_(f):
        # экипаж
        us=blink(A(HA,yaw=.15*s_(t*.9),px=.3*s_(t*.9)),t,.4);us=tk(us,202,k.f,.03,.38);us=tk(us,10,k.f,.03,.38)
        if i==1: us=tk(A(HA,yaw=.25,px=.5),10,k.f,.03,.38)
        if 11.2<t<14.3: us=A(WOW,yaw=-.3,px=-.7,cl=.06)
        if t>16: us=A(WOW,yaw=.3,px=.6,cl=.10)
        inn=A(CALM,yaw=.1,px=.2) if t<14.4 else tk(A(WOW,yaw=.35,px=.7),203,k.f,.04,.42) if t<16.4 else A(WOW,cl=.2,yaw=-.2)
        au=A(GRIN,mw=.36,yaw=.2*s_(t)) if t<16.2 else tk(A(HA,yaw=-.2,px=-.5),204,k.f,.03,.36)
        if t>18.6: us,inn=A(HA),A(WOW,cl=.25)
        G=dict(us=us,au=au);G['in']=inn;f=ekip(k,f,G,h,T.mesto);f=rul_(k,f,h) if i in(0,3,4) else f
        return f
    def br_(f):
        # Бразилия
        if i==0: g=tk(A(WOW,U=.27,yaw=-.15,px=-.2,py=.2),201,k.f,.05,.44) if t<2.7 else KRIK(t) if t>4.4 else A(SUS,yaw=-.2,px=-.4)
        elif i==1: g=KRIK(t)
        elif i==2: g=A(WOW,U=.28,D=.26,yaw=.3,px=.6,cl=.10) if t<12.6 else tk(A(WOW,U=.29,D=.27,py=.1),12,k.f,.05,.44)
        else: g=KRIK(t)
        f=sh2(k,f,'br',g,b,.42,rot=.25*s_(t*6.2)+(9*(t-T.ZAS) if T.ZAS<t<T.ZAS+.85 else 0),S=ST(t,1.8),capj=.15*abs(s_(t*6.2)),**RIM)
        if t<T.ZAS:
            up=(1,-1) if ob<.5 else (-1,1);f=ruk(k,f,[((b[0]-.30,b[1]-.30,b[2]+.30),-.4,-1,.0013),((b[0]+.30,b[1]+.10,b[2]+.32),.4,1,.0013)],.55)
            if i==1 and 7.65<t<9.2: x,y,z,p=k.P((b[0],b[1],b[2]-.12));f=k.za(f,lambda q:ov(q,lambda c:(c.translate(x+.12*p,y+.02*p),c.rotate(-.2),rr(c,-.26*p,-.07*p,.52*p,.14*p,.07*p),fs(c,'#d9964a',.02*p),rr(c,-.29*p,-.045*p,.58*p,.09*p,.045*p),fs(c,'#b8401a',.018*p))),z-.6)
        return f
    far=k.P(b)[2]>k.P(h[:3])[2]
    for q in((br_,ek_) if far and t<T.ZAS else (ek_,br_)): f=q(f)
    # тележка
    f=isk(k,f,(T.LAR[0],T.LAR[1],1.2),T.TL,60,1.2);d=t-T.TL
    if 0<=d<1.6:
        Q=np.random.default_rng(2).uniform(-1,1,(18,5));L=[]
        for q in Q: L.append((k.P((T.LAR[0]+q[0]*3*d,T.LAR[1]-(9+4*q[1])*d,max(.05,1.3+(4+2*q[2])*d-5*d*d))),q))
        def sos(c):
            for (x,y,z,p),q in L:
                if z>.7: c.save();c.translate(x,y);c.rotate(q[3]*3+d*8*q[4]);rr(c,-.26*p,-.08*p,.52*p,.16*p,.08*p);fs(c,'#d9964a',.015*p);rr(c,-.30*p,-.05*p,.60*p,.10*p,.05*p);fs(c,'#b8401a',.012*p);c.restore()
        f=ov(f,sos)
    # заслон
    f=babah(k,f,(0,T.ZY+.3,1.2),T.ZAS,2.6,1);f=isk(k,f,(0,T.ZY-1,1.),T.ZAS,70,1.4);f=baks(k,f,(0,T.ZY-1.5,1.6),T.ZAS+.05,80,7.,2.4,2);f=dymm(k,f,(0,T.ZY,.6),T.ZAS+.1,12,2.,(.8,.72,.8),1.2)
    zv=1 if t<9 else 2;return fin(f,k.f,zv,240000+(0 if t<T.ZAS else 260000*ss(t,T.ZAS,T.ZAS+1.2)),60+t**3*11,new=-9 if t<9 else 9.0)
main(frame)
