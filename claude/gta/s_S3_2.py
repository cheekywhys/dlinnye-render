from dvig2 import *
S=scena('S3')
from dvig2 import T
from s_R4_2 import kev_sam
import dvig2 as D2
S=scena('S3');T=D2.T
from gl import T as TT,on
def kup(c,x,y,p,a,s=1.):                                              # купюра
    c.save();c.translate(x,y);c.rotate(a);c.rectangle(-.17*p*s,-.085*p*s,.34*p*s,.17*p*s);c.set_source_rgb(.48,.85,.48);c.fill_preserve();c.set_source_rgb(.06,.22,.10);c.set_line_width(.014*p);c.stroke();c.arc(0,0,.045*p*s,0,7);c.set_source_rgb(.12,.45,.20);c.fill();c.restore()
def do(k,f):
    for sg in(-1,1):
        x,y,z,p=k.P(lok_((sg*.45,1.75,1.25),T.hero(k.t)))
        if z>.7: f=k.za(f,lambda w:ov(w,on(TT(x,y,p*.0030,.1*sg),meshok,k.t)),z+.2)
    return f
def posle(k,f):
    t=k.t;G=T.EX[0]['P'](t)
    if 7.4<t<9.6:                                                     # Индия суёт сотню
        A_=T.mesto('in',t)[0];u=ss(t,7.4,8.2);C=(mx(A_[0]+.3,G[0]-.55,u),mx(A_[1]-.4,G[1]-.45,u),mx(A_[2]+.2,G[2]-.15,u));x,y,z,p=k.P(C);f=k.za(f,lambda w:ov(w,lambda c:kup(c,x,y,p,.2*s_(t*5),1.2)),z-.4);f=ruk(k,f,[((C[0]-.18,C[1]-.05,C[2]-.06),-.3,1,.0013)],.3) if t<8.6 else f
    if 9.6<t<27.4:                                                    # считает сдачу: стопка растёт
        q=min(1,max(0,(t-12.6)/14.));N=int(2+q*24)
        x,y,z,p=k.P((G[0]-.55,G[1]-.62,1.10))
        def st(c):
            for i in range(N): kup(c,x+.012*p*s_(i*2.3),y-.013*p*i,p,.05*s_(i*3.1),1.)
        f=k.za(f,lambda w:ov(w,st),z-.4) if t>12.6 else f
        b=(t*1.6)%1;C=(mx(G[0]-.05,G[0]-.62,b),G[1]-.62,mx(G[2]-.16,1.12+.013*N,b)+.18*math.sin(math.pi*b));x2,y2,z2,p2=k.P(C)
        if t>12.6: f=k.za(f,lambda w:ov(w,lambda c:kup(c,x2,y2,p2,.3*(1-b),1.)),z2-.4)
        f=ruk(k,f,[((C[0]+.10,C[1]-.05,C[2]-.03),.2,-1,.0012),((G[0]+.30,G[1]-.5,G[2]-.22),.2,1,.0012)],.3)
    if t>T.TD+.3:                                                     # Германия платит монетами
        P=T.vr(0,t);A_=lok_((1.0,-.30,1.24),P);u=ss(t,30.2,31.);C=(mx(A_[0]+.15,G[0]-.62,u),A_[1]-.4,mx(A_[2]+.05,G[2]-.2,u));x,y,z,p=k.P(C)
        f=k.za(f,lambda w:ov(w,lambda c:[(c.new_path(),c.arc(x+i*.11*p,y-.03*p*i,.075*p,0,7),fs(c,'#ffcf3a',.014*p),nadpis(c,'1',x+i*.11*p,y-.03*p*i,.09*p,(.5,.3,.02),(1,.85,.3),.02)) for i in(0,1)]),z-.4) if z>.7 else f
        f=ruk(k,f,[((C[0]-.05,C[1]-.05,C[2]-.13),.1,1,.0013)],.3)
    return f
from g8 import ldo
HAT['gb']=('kotelok',280,310,.90,-.70);OD['kotelok']=ldo('kotelok')
T.EX[0]['g']=lambda t:A(CALM,U=.15,D=.16,lid=.30,by=-.40,mw=.14,yaw=-.15,px=-.4)
frame=risuj(do=do,posle=posle)
if __name__=='__main__': main(frame)
