from dv2 import *
T=init('I');AT.update({207:.5,208:1.75,209:4.6})
def vspl(k,f,P,t0,q=1.):                                               # столб воды
    d=k.t-t0
    if not 0<=d<1.5: return f
    x,y,z,p=k.P(P)
    if z<1: return f
    r=np.random.default_rng(int(t0*100));L=[(r.uniform(-1,1),r.uniform(.5,1),r.uniform(.5,1.2)) for _ in range(26)]
    def fn(c):
        for e,cl in((.10,'#2a6a9a'),(0,'#bfeaff')):
            for a,b,s in L:
                v=9*b*q;Z=v*d-5.2*d*d;X=a*3.2*d*q
                if Z>0: c.new_path();c.arc(x+X*p,y-Z*p,p*(.42*s*(1-d/1.6)+e)*q,0,7);c.set_source_rgb(*hx(cl));c.fill()
            c.new_path();c.save();c.translate(x,y);c.scale(1,.25);c.arc(0,0,p*(1.+3.5*d)*q+e*p,0,7);c.restore();c.set_source_rgba(*hx(cl),.7*(1-d/1.5));c.set_line_width(max(2,.35*p*(1-d/1.5)));c.stroke()
    return k.za(f,lambda w:ov(w,fn),z-1.,2)
def frame(n):
    k=Kadr(n);t=k.t;f=k.img;h=T.hero(t);i=k.i;d=t-T.TK
    for j in range(3):
        P=T.kop_(j,t);a,W_=T.VT[j]
        if P is not None:
            M_=P2M(P)
            for sg in(-1,1):
                C=tuple((M_@np.array([sg*1.0,-.3,1.26,1]))[:3]);n_=('fr','it','jp','gb')[(j+(sg>0)*2)%4]
                with policaj(n_): f=sh2(k,f,n_,ZLO if t<T.TK+.6+j*.4 else A(WOW,cl=.35),C,.26,rot=.06*s_(t*7+j),S=ST(t,1.5),**RIC)
        f=vspl(k,f,(W_[0],W_[1],-6.75),a,1.4)
    vz=T.ss(d,0,.2)*(1-T.ss(d,T.TP,T.TP+.2))
    us=tk(blink(A(HA,yaw=.1*s_(t)),t),208,k.f,.04,.42) if t<T.TK else A(HA,cl=.18)
    inn=tk(A(WOW,U=.28,D=.26,yaw=.1,py=-.3),207,k.f,.05,.44) if t<1.7 else A(WOW,cl=.2+.1*abs(s_(t*8)))
    br=KR(t) if t<T.TK else tk(A(WOW,U=.29,D=.27,yaw=-.3,px=-.7),209,k.f,.05,.44)
    au=A(GRIN,mw=.36,yaw=.1*s_(t*2));G=dict(us=us,br=br,au=au);G['in']=inn
    f=ekip(k,f,G,h,T.mesto,capj=.45*vz) if vz>.02 else ekip(k,f,G,h,T.mesto)
    f=rul_(k,f,h,1.06) if vz<.3 else f
    if vz>.3 and i==1:
        P,r=T.mesto('br',t);f=ruk(k,f,[((P[0]+sg*.50,P[1]-.2,P[2]+.28+.08*s_(t*17)),sg*.6,sg,.0012) for sg in(-1,1)],.4)
    if d>0: f=baks(k,f,(h[0],T.Yh(T.TK+.35),T.HK+3.),T.TK+.1,70,3.4,3.,5,-15.)
    f=isk(k,f,(0,-T.VK,T.HK+.1),T.TK,40,1.);L=T.hero(T.TK+T.TP);f=isk(k,f,(L[0]-.7,L[1]-1,L[2]+.1),T.TK+T.TP,70,1.5);f=isk(k,f,(L[0]+.7,L[1]+1,L[2]+.1),T.TK+T.TP+.03,50,1.4);f=dymm(k,f,(L[0],L[1],L[2]+.2),T.TK+T.TP,12,1.8,(.85,.8,.86),.9)
    if i==1 and vz>.3: f=linii(f,t,960,540,24,.12)
    return fin(f,k.f,4,690000+k.f*9000,1540000+k.f*32000)
KR=lambda t:A(WOW,cl=.20+.18*abs(s_(t*9)),yaw=.25*s_(t*3),px=.4*s_(t*3))
if __name__=="__main__": main(frame)
