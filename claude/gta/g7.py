# g7.py — Австралия и Кевин в пустыне (после расставания)
from gl5 import *
import g3 as G3
AT.clear();R=plan([('k1',[1.6,117,1.9]),('k2',[1.6,118,.6]),('k3',[.4,119,.6]),('k4',[.3,120,2.0])])
S_={n:(a,b) for n,a,b in R};HT=np.array([.62,.66,1.02],np.float32)
def noch(z,cx=960,cy=540,t=0.):                                       # та же заправка ночью
    f=zf(M('zapravka',1.2,.9,1.05),z,cx,cy)*HT*.62;R_=np.random.default_rng(5).uniform(0,1,(110,3));return ov(f,lambda c:[(c.new_path(),c.arc(q[0]*W,q[1]*330,1.2+2*q[2],0,7),c.set_source_rgba(1,1,1,.5+.5*s_(t*2+q[0]*30)),c.fill()) for q in R_])
RN=dict(rim=(150,180,255),rk=.9,tn=(.86,.90,1.08))
def AU(f,g,t,x,y,r,**k):
    with bez('au'): return B(f,'au',g,t,x,y,r,h=.075*r*abs(s_(t*2.6)),S=ST(t,0.),**dict(RN,**k))
def lap(c,t,x,y,k,op=0.,bl_=0,ey=0.,go=0.):                           # Кевин целиком, вразвалочку, нос влево
    c.save();c.translate(x,y+6*s_(t*8)*go);c.scale(k,k)
    c.move_to(150,-150);c.curve_to(420,-190,700,-120,1010,-30);c.curve_to(760,10,460,20,160,0);c.close_path();fs(c,lin(0,-190,0,20,[(0,'#8ecb4c'),(.6,'#4f9a34'),(1,'#d8d484')]),12);[(c.move_to(230+i*92,-160+i*16),c.line_to(262+i*92,-214+i*20),c.line_to(300+i*92,-146+i*16),c.close_path(),fs(c,'#3a7a2c',7)) for i in range(7)]
    for i,x_ in enumerate((230,560)): a_=.35*s_(t*8+i*2)*go;c.save();c.translate(x_,-30);c.rotate(a_);rr(c,-34,-10,68,90,26);fs(c,'#4f9a34',10);c.restore()
    c.translate(60,-100);kevin(c,op,t,ey,0);
    if bl_: bill(c,-330,18,.62,.2+.1*s_(t*3),.9)
    c.restore()
def k1(t,a,b):
    u=t-a;q=ss(t,AT[117]-.3,end(117));f=noch(mx(1.05,1.25,ss(u,0,4)),960,600,t);f=shad(f,[(1000,960,170,24,.5)]);return AU(f,tk(A(SMI if q>0 else WORRY,U=.21,D=.14,by=-.42,bt=-.18,mc=.02,mw=.18,px=-.4*s_(t*.7),py=-.3*(1-q)),117,t,.0,.24),t,1000,960,175,rot=.02*s_(t*1.4))
def k2(t,a,b):
    u=t-a;f=noch(1.25,960,600,t);x=mx(2150,1330,ss(u,0,1.6));f=shad(f,[(x+300,965,480,30,.5)]);f=ov(f,lambda c:lap(c,t,x,960,.80,0.,1,-.3,1-ss(u,1.5,1.7)));e=ss(u,.7,1.0);return AU(shad(f,[(560,960,180,24,.5)]),tk(A(WIDE if t<AT[118]+.7 else SMI,U=.25,D=.20,yaw=.38*e,px=.8*e,cl=.05,mw=.18),118,t,.01,.30),t,560,960,185,rot=.03*e)
def k3(t,a,b): f=noch(1.45+.05*(t-a),900,620,t);f=ov(f,lambda c:lap(c,t,1500,1010,1.15,.10+.10*s_(t*7),1,-.6,.7));return AU(f,tk(A(SMI,U=.20,D=.14,by=-.42,bt=-.06,yaw=.18,px=.4,mw=.24,mc=.12),119,t,.02,.30),t,620,1050,275,rot=.06*s_(t*2.6))
def k4(t,a,b):
    p=ss(t,end(120)+.15,end(120)+.35);f=noch(1.45,900,620,t)
    if p<1: f=ov(f,lambda c:lap(c,t,1500,1010,1.15,.10+.10*s_(t*7),1,-.6,.7));f=AU(f,tk(A(CALM,U=.20,D=.18,by=-.34,yaw=.36,px=.8,mw=.2),120,t,.0,.26),t,620,1050,275)
    if p>0:
        g=noch(1.8,1100,640,t);bk=(t-end(120))%1.1;g=ov(g,on(T(1130,700,2.0,.03*s_(t*2)),kevin,0.,t,.0,0))
        if .85<bk<1.0 or .62<bk<.72: g=ov(g,on(T(1130,700,2.0,.03*s_(t*2)),lambda c:(c.translate(120,0),c.arc(-6,-132,52,0,7),fs(c,'#5aa83a',9),c.move_to(-54,-126),c.line_to(42,-126),c.set_source_rgb(.08,.2,.08),c.set_line_width(9),c.stroke())))
        f=f*(1-p)+g*p
    return f
F={k:globals()[k] for k in S_};T2=R[-1][2]
hudf=lambda t:(3,-9,3431588,np.interp(t,[0,T2],[3140000,3240000]))
frame=kadr(R,F,hudf)
if __name__=='__main__':
    if len(ARZ)<3: print([(n,round(a,2),round(b,2)) for n,a,b in R])
    glav(frame,T2,0.)
