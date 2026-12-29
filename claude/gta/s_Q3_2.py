from dvig2 import *
S=scena('Q3')
def bumaga(k,f,P,n,L=1.):                                             # длинный счёт в руке врача / талон
    x,y,z,p=k.P(P)
    if z<.7: return f
    def fn(c):
        c.translate(x,y);c.rotate(.04*s_(k.t*5));w=.30*p
        rr(c,-w/2,0,w,L*p,.02*p);fs(c,'#fbf8ee',.018*p)
        if n=='bill':
            for i in range(int(L*11)): c.move_to(-w*.36,(.10+i*.085)*p);c.line_to(w*(.36 if i%3 else .1),(.10+i*.085)*p);c.set_source_rgb(.35,.32,.40);c.set_line_width(.012*p);c.stroke()
        else: nadpis(c,'47',0,.27*p,.26*p,(.86,.10,.12),(1,1,1),.05)
    return k.za(f,lambda w:ov(w,fn),z-.2)
def posle(k,f):
    t=k.t
    if t<16.6:                                                        # счёт в руке, докатился до пола
        C=(1.00,28.35,.98);L=.2+.6*ss(t,4.6,6.6);f=bumaga(k,f,C,'bill',L);f=ruk(k,f,[((C[0],C[1]-.05,C[2]),.1,1,.0013)],.3)
        if 14.0<t: f=baks(k,f,(.4,29.6,1.6),14.3,26,2.4,2.4,3)
    if 24.2<t<29.5: C=(3.74,T.Yd-.45,1.28+.05*s_(t*2));f=bumaga(k,f,(C[0],C[1],C[2]+.18),'tal',.42);f=ruk(k,f,[((C[0],C[1]-.05,C[2]-.12),.1,-1,.0013)],.3)
    if 37.9<t<42.4: P=T.de2(t);C=(P[0]-.42,P[1]-.3,P[2]+.9);f=bumaga(k,f,(C[0],C[1],C[2]+.2),'tal',.42);f=ruk(k,f,[((C[0],C[1]-.05,C[2]-.10),.1,-1,.0013)],.3)
    if 18.5<t<22.: f=puli_m(k,f,ocher(t,(-1.5,34,1.5),(-2.8,12,1.3),.1,4.,3,1.2));f=isk(k,f,(-4.6,26.2,1.2),19.3,20,.8);f=isk(k,f,(-4.6,25.2,1.5),20.4,20,.8);f=isk(k,f,(-4.5,26.0,.9),21.3,20,.8)
    if t<16.6: f=ruk(k,f,[((T.mesto('us',t)[0][0]+sg*.30,28.95,1.28),sg*.4,-sg,.0012) for sg in(-1,1)],.4) if 7<t<10.3 else f
    return f
from dvig2 import T
def bint(c,X,Y,R):                                                    # один бинт за полмиллиона
    c.save();c.new_path();c.arc(X,Y-R,R*.99,0,7);c.clip();c.translate(X-R*.1,Y-R*1.42);c.rotate(-.12);rr(c,-R*1.2,-R*.11,R*2.4,R*.24,R*.04);fs(c,'#f6f1e6',R*.02);c.restore()
T.POST={'us':bint}
frame=risuj(posle=posle)
main(frame)
