# shop2.py — ОРУЖЕЙНЫЙ: рисованные герои поверх 3D. запуск как у pog2.py
import sys;_A=sys.argv[:];sys.argv=['x',_A[1],'net']
import pog2 as P2
from pog2 import *
from gm4 import babochka
import shop_t as T
D3=_A[1];AT.clear();AT.update({227:.85,228:4.75,229:7.62,230:9.75,231:13.85,232:17.35,233:19.5,234:23.2,235:27.0,236:29.35})
TC=json.load(open(GD+'shop_dyr.json')) if os.path.exists(GD+'shop_dyr.json') else []
HAT['gb']=('kotelok',280,310,.90,-.70);OK_=OD['kotelok']
class Kd(P2.Kadr):
    def __init__(s,n):
        s.n=n;s.f=s.t=n/30;s.K=T.kam(s.t);s.i=T.shot(s.t);p='%s/%05d'%(D3,n);im=cv2.imread(p+'.jpg')[...,::-1];s.img=(cv2.resize(im,(W,H),interpolation=cv2.INTER_LANCZOS4) if im.shape[1]!=W else im).astype(np.float32);z=np.load(p+'.npz')['z'].astype(np.float32)/50;s.z=cv2.resize(z,(W,H),interpolation=cv2.INTER_NEAREST) if z.shape[1]!=W else z
TEP=dict(rim=(255,190,120),tn=(1.03,.99,.95))
def dyrk(c,x,y,r): c.new_path();c.arc(x,y,r*1.5,0,7);c.set_source_rgb(.55,.5,.5);c.fill();c.new_path();c.arc(x,y,r,0,7);c.set_source_rgb(.02,.02,.03);c.fill()
def pyl(c,X,Y,R,q=.75):                                                # побелка после обвала
    c.new_path();c.arc(X,Y-R,R*.985,0,7);c.clip();r=np.random.default_rng(4)
    for i in range(34):                                                # мелкие крошки по краям, лицо чистое
        w=r.uniform(0,2*math.pi);d=r.uniform(.74,.97);s=r.uniform(.025,.075)
        c.save();c.translate(X+math.cos(w)*d*R,Y-R+math.sin(w)*d*R);c.rotate(w*3);c.scale(s*R,s*R*.7);c.new_path();c.arc(0,0,1,0,7);c.restore();c.set_source_rgba(.95,.93,.90,.55+.4*q);c.fill()
def shary(k,f,n,g,P,r,**kw):
    x,y,z,p=k.P(P)
    return k.za(f,lambda q:B(q,n,g,k.t,x,y+r*p,r*p,**{**TEP,**kw}),z-(1.3 if n=='de' and k.t>18 else r*.12)) if z>.7 else f
BL_=[a for a,*_ in TC]
def ryad(t,x,y,z,R=2.): return max([math.exp(-(t-a)*9)*(1 if sum((q-w)**2 for q,w in zip(p,(x,y,z)))<R*R else 0) for a,p in TC if 0<=t-a<.4] or [0])
SHG=8.95;SHA=10.42                                                     # слетают шляпы продавца и Австралии
def prodavec(k,f):
    t=k.t;x,y,z,r,d=T.prod(t);hit=ryad(t,x,11,2.4,2.2)
    if t<2.2: g=dict(tk(A(CALM,lid=.30),227,t,0,.26),lid=.28)
    elif t<7.6: g=A(SCARE,cl=.1)
    elif t<SHG: g=tk(A(SCARE if t<7.62 else CALM,U=.24,D=.2,lid=.05,by=-.3,px=.2*s_(t*6)),229,t,.02,.30);g=zhmur(g,hit*.8)
    elif t<13.3: g=A(SCARE)
    elif t>17: g=dict(blink(tk(tk(A(CALM,lid=.30,yaw=-.15 if t<29 else -.1,px=-.35),233,t,0,.27),236,t,0,.27),t),lid=.30) if t<33.2 else A(CALM,lid=.02,U=.27,D=.25,py=.6,px=.3,cl=.02)
    else: g=dict(blink(tk(A(CALM,lid=.30,yaw=.12,px=.3),231,t,0,.27),t),lid=.30)
    if t<.85: g=A(CALM,lid=.45,py=.7)
    if 14.9<t<15.2 or 16.4<t<16.6: g=dict(g,lid=1.)
    def post(c,X,Y,R):
        babochka(c,X,Y,R)
        if t>T.KRY: pyl(c,X,Y,R)
    bz=bez('gb') if t>SHG else None
    if bz: bz.__enter__()
    tr_=.05*s_(t*43)*(2.2<t<11.5)
    f=shary(k,f,'gb',g,(x+.03*s_(t*47)*(2.3<t<11.5),y,z),r,rot=tr_,S=ST(t,.5+1.5*(d>.5)),post=post)
    if bz: bz.__exit__()
    if 1.92<t<SHG:                                                     # дырка в котелке
        X,Y,Z,p=k.P((x+.10,y,z+r*1.12));f=k.za(f,lambda q:ov(q,lambda c:dyrk(c,X,Y,.030*p)),Z-.4);f=iskry(f,X,Y,t,1.92,16,.45)
    if SHG<=t<SHG+.8:
        u=t-SHG;x0,y0,z0,*_=T.prod(SHG-.01);X,Y,Z,p=k.P((x0+.5*u,y0+3.2*u,z0+.45+3.*u-5*u*u));b=put(np.zeros((H,W,4),np.float32),OK_,X,Y,r*p*.9/280*1.1,u*13,(280,310));f=k.za(f,lambda q:comp(q,b,.35,8),Z);f=iskry(f,X,Y,t,SHG,18,.5)
    if 7.5<t<9.05:                                                    # рука с пакетом из-под стойки
        e=ss(t,7.5,7.8)*(1-ss(t,8.9,9.05));X,Y,Z,p=k.P((x-.80,y-.15,.95+.72*e+.02*s_(t*40)));w=.24*p
        def pak(c):
            c.save();c.translate(X,Y);c.rotate(.06*s_(t*9));c.move_to(-w,-w*1.5);[c.line_to(-w+2*w*i/8,-w*(1.5+.13*(i%2))) for i in range(1,9)];c.line_to(w*.92,w*1.2);c.line_to(-w*.92,w*1.2);c.close_path();fs(c,lin(0,-w*1.5,0,w*1.2,[(0,'#d9a566'),(1,'#a06a34')]),6);c.move_to(-w*.3,-w*1.4);c.line_to(-w*.22,w*1.1);c.set_source_rgba(.3,.15,.05,.4);c.set_line_width(4);c.stroke()
            c.new_path();c.arc(0,0,w*.42,0,7);fs(c,'#c9853e',5);[(c.new_path(),c.arc(a*w,b*w,w*.07,0,7),c.set_source_rgb(.25,.12,.05),c.fill()) for a,b in((-.15,-.12),(.16,-.05),(-.03,.18))]
            [dyrk(c,a*w,b*w,w*.10) for q,a,b in((8.15,-.55,-.8),(8.4,.6,.6),(8.62,.45,-.9),(8.78,-.6,.7)) if t>q];c.restore()
        f=k.za(f,lambda q:ruki(ov(q,pak),[(X-w*.95,Y+w*.2,.0021*p,-.3,1)]),Z-.2)
        for q in(8.15,8.4,8.62,8.78): f=iskry(f,X,Y,t,q,10,.4,((.8,.6,.35),))
    return f
def geroi(k,f):
    t=k.t;o={n:T.geroy(n,t) for n in T.POL};z_={n:k.P(o[n][:3])[2] for n in o};pop=T.KRY<t<14.
    for n in sorted(o,key=lambda n:-z_[n]):
        x,y,z,r,d=o[n];i=dict(us=0,br=1,au=2).get(n,3);e=ss(t,.02+.06*i,.52+.06*i);rt=(1-e)*(-7 if n in('us','br') else 7);hit=ryad(t,x,y,z,1.3);sh=.035*s_(t*41+i*2)*(1.5<t<11.9)*(n!='au')
        if n=='us': g=A(SCARE,cl=.05) if t<4.7 else tk(A(WOW,U=.25,D=.22,by=-.2,yaw=-.1),228,t,.05,.44) if t<7.3 else A(SCARE)
        elif n=='br': g=A(WOW,cl=.30+.12*abs(s_(t*9)),yaw=.2,px=.4*s_(t*5))
        elif n=='in': g=A(SCARE,lid=.0,cl=.10+.08*abs(s_(t*7)),yaw=-.2,px=-.5)
        else:
            g=A(CALM,mw=.07,cl=.05,yaw=.2*s_(t*1.1),px=.4*s_(t*1.1)) if t<9.7 else tk(A(HA,yaw=-.25,px=-.5),230,t,.03,.38) if t<10.8 else A(GRIN,py=-.6,mw=.3) if t<11.1 else A(HA,py=-.5,cl=.02,mw=.32)
        if n!='au': g=zhmur(g,max(hit,.55*(math.sin(t*3.1+i*2.2)>.55)) if 1.5<t<11.9 else 0)
        if t>T.KRY+.5: g=A(CALM,U=.27,D=.25,cl=.02)
        bz=bez('au') if n=='au' and SHA<t else None
        if bz: bz.__enter__()
        f=shary(k,f,n,g,(x+sh,y,z),r,rot=rt+.05*s_(t*8+i)+sh,S=ST(t,1.4),capj=.25*hit,post=(lambda c,X,Y,R:pyl(c,X,Y,R)) if t>T.KRY+.4 else None)
        if bz: bz.__exit__()
        if k.i==2: X,Y,Z,p=k.P((x,y+r,z));f=ruki(f,[(X+sg*r*p*.70,Y-r*p*.72,.0015*p,sg*.5,-sg) for sg in(-1,1)]) if n!='us' else ruki(f,[(X-r*p*1.0,Y-r*p*.2,.0015*p,-.8+.2*s_(t*9),1)])
    x,y,z,r,_=o['au']
    if SHA<=t<SHA+.9: u=t-SHA;X,Y,Z,p=k.P((x+.9*u,y+2.2*u,z+r*1.05+3.2*u-4.9*u*u));f=k.za(f,lambda q:shlyapa(q,X,Y,r*p/290,u*11),Z);f=iskry(f,X,Y,t,SHA,18,.6)
    if 10.95<t<T.KRY+.1:                                               # дёргает цепь
        Q=[k.P((x+sg*.03,y-.15,1.05+.22*(sg>0)-.10*abs(s_(t*22)))) for sg in(-1,1)];f=ruki(f,[(a[0],a[1],.0016*a[3],0,sg) for a,sg in zip(Q,(-1,1))])
    return f
MESTA=[(-6.2,-7.6),(-3.6,-7.2),(-.9,-7.9),(1.6,-7.9),(4.4,-7.1),(6.8,-7.4)]
def kopy_(k,f):                                                       # полиция палит из-за машин
    t=k.t
    if k.i!=2: return f
    for i,(x,y) in enumerate(MESTA):
        n=('fr','it','jp','gb')[i%4]
        with policaj(n): f=shary(k,f,n,ZLO,(x,y,1.62+.10*s_(t*4+i*2)),.36,rim=(255,60,70),S=ST(t,1.))
        if T.ogon(t) and stre(t,i*1.7,8): X,Y,Z,p=k.P((x+.35,y+.5,1.55));f=k.za(f,lambda q:vspyh(q,X,Y,1.5,p*.7,t,i),Z-.2)
    return f
def puli3(k,f):
    t=k.t;L=[]
    for i,(a,P) in enumerate(TC):
        u=(t-a)/.11+1
        if -.3<u<=1.0:
            s0=MESTA[i%6];S=(s0[0]*.55+P[0]*.45,-5.,1.7) if k.i!=2 else (s0[0],s0[1]+.5,1.55);v0,v1=max(0,u-.35),max(0,u);pt=lambda v:[mx(m,n,v) for m,n in zip(S,P)];A0,A1=k.P(pt(v0)),k.P(pt(v1))
            if A0[2]>.6 and A1[2]>.6: L.append((A0,A1))
    if T.ogon(t):                                                      # ещё шальные
        for j in range(8):
            u=t*6.5+j*.27;q=int(u);u-=q;r=np.random.default_rng(q*11+j).uniform(-1,1,4);S=(r[0]*5,-4.6,1.7+.3*r[1]);P=(r[2]*7,11.3,2.6+r[3]*1.8)
            pt=lambda v:[mx(m,n,v) for m,n in zip(S,P)];A0,A1=k.P(pt(max(0,u-.2))),k.P(pt(u))
            if A0[2]>.8 and A1[2]>.8: L.append((A0,A1))
    for A0,A1 in L:
        w=max(2.2,min(10,.03*A1[3]))
        def fn(c): c.move_to(A0[0],A0[1]);c.line_to(A1[0],A1[1]);c.set_line_cap(1);c.set_source_rgba(1,.80,.30,.55);c.set_line_width(w*2.);c.stroke_preserve();c.set_source_rgba(1,1,.88,1);c.set_line_width(w*.7);c.stroke()
        f=k.za(f,lambda q:gl(ov(q,fn),fn,10,.7),min(A0[2],A1[2]))
    for i,(a,P) in enumerate(TC):
        if 0<=t-a<.45:
            X,Y,Z,p=k.P(P)
            if Z<.7: continue
            f=k.za(f,lambda q:iskry(dym(q,X,Y,t,a,3,p/420,(.85,.80,.74),.45),X,Y,t,a,9,p/420),Z-.3)
    return f
def oskolki(k,f):                                                     # разлетаются лампы, печенье крошится
    t=k.t
    for a,P in((1.75,(4.4,4.6,4.3)),(2.9,(-4.4,4.6,4.3)),(2.75,(-2.6,5.4,1.4)),(8.25,(3.3,5.4,1.4)),(8.6,(1.9,5.4,1.7)),(3.75,(4,11,5.2))):
        if 0<=t-a<1: X,Y,Z,p=k.P(P);f=iskry(f,X,Y,t,a,34,p/190) if Z>.7 else f
    for a,i in((q,j) for j,q in T.PAD.items()):
        if 0<=t-a<.6: n,x,z,_=T.ORU[i];X,Y,Z,p=k.P((x,11,z));f=iskry(f,X,Y,t,a,16,p/200) if Z>.7 else f
    if .1<t<1.3:                                                      # стёкла с боков, откуда влетели
        for sg in(-1,1):
            d=t-.12;Q=np.random.default_rng(5+sg).uniform(0,1,(26,5))
            def fn(c):
                for q in Q:
                    P=(sg*(7.6-(2.+5*q[0])*d),1.0+(q[1]-.5)*3,1.6+1.6*q[2]+1.5*(q[3]-.3)*d-4.9*d*d)
                    X,Y,Z,p=k.P((P[0],P[1],max(.03,P[2])))
                    if Z>.6: s=p*.05*(1+q[4]);c.save();c.translate(X,Y);c.rotate(q[0]*6+d*9);poly(c,[(-s,-s*.6),(s,-s*.2),(s*.2,s)]);fs(c,'#dff4ff',2);c.restore()
            f=ov(f,fn)
    return f
def obval(k,f):
    t=k.t
    if t<T.KRY: 
        for i in range(8): a=11.05+i*.12;X,Y,Z,p=k.P((-5+i*1.5,3+i%3*2,5.5));f=dym(f,X,Y,t,a,3,.7,(.8,.72,.62),.8) if Z>1 and k.i>=4 else f
        return f
    for i in range(12): X,Y,Z,p=k.P((-6+i*1.1,1.+(i*3)%8,.6));f=k.za(f,lambda q:dym(q,X,Y,t,T.KRY+.45+(i%4)*.06,11,2.0*p/220,(.82,.74,.66),2.6),Z-1.) if Z>1 else f
    return FL(f,max(0,.25-(t-T.KRY-.55)/2)) if t>T.KRY+.55 else f
RCH=lambda t:1.4+7.5*ss(t,20.2,22.6)
def chek3(k,f):                                                       # чек из кассы: через стойку на пол и дальше
    t=k.t
    if not 20.1<t<31.6: return f
    L_=.2+6.6*ss(t,20.2,22.8);P=[(1.72,5.25,1.50),(1.45,4.95,1.62),(1.05,4.82,1.30),(.95,4.80,.6),(.85,4.65,.06),(.4,4.2,.03),(-.1,3.3,.03),(.2,2.5,.03),(-.4,1.8,.03),(-1.,.8,.03)];S_=[0]
    for a,b in zip(P,P[1:]): S_.append(S_[-1]+math.dist(a,b))
    pts=[]
    for u in np.arange(0,min(L_,S_[-1]),.09): j=max(i for i in range(len(S_)) if S_[i]<=u);j=min(j,len(P)-2);w=(u-S_[j])/(S_[j+1]-S_[j]);pts.append(k.P([mx(a,b,w) for a,b in zip(P[j],P[j+1])]))
    pts=[q for q in pts if q[2]>.7]
    if len(pts)<3: return f
    def fn(c):
        for e,cl in((1.22,'#1a0a12'),(1.,'#fffdf4')):
            for a,b in zip(pts,pts[1:]): c.move_to(a[0],a[1]);c.line_to(b[0],b[1]);c.set_line_cap(1);c.set_source_rgb(*hx(cl));c.set_line_width(.20*a[3]*e);c.stroke()
        for i,a in enumerate(pts[2::2]): c.move_to(a[0]-.06*a[3],a[1]);c.line_to(a[0]+(.02+.04*(i%3))*a[3],a[1]);c.set_source_rgb(.3,.3,.4);c.set_line_width(max(1.5,.012*a[3]));c.stroke()
    return k.za(f,lambda q:ov(q,fn),pts[len(pts)//2][2]-1.2)
def hvost2(k,f):
    t=k.t;L={n:T.pozdno(n,t) for n in T.POL};L['de']=(*T.DE_(t),0);f=chek3(k,f)
    gl_=(.95,5.0,1.35)                                                 # куда светит фонарь
    aim=ss(t,31.6,31.9);sv=ss(t,32.5,32.95)
    for n in sorted([q for q in L if L[q]],key=lambda q:-k.P(L[q][:3])[2]):
        x,y,z,r,_=L[n];pw=t>32.95
        if n=='de': g=blink(tk(A(SUS,U=.17,D=.18,bt=0,yaw=.25,px=.45,py=-.15),234,t,0,.27),t,.4) if t<31.6 else A(SUS,U=.19,D=.18,bt=0,yaw=.3,px=.6) if t<33 else A(CALM,U=.25,D=.23,yaw=.3,px=.6,cl=.02)
        elif n=='us': g=blink(A(CALM,yaw=.3,px=.6,py=-.1),t) if t<21 else A(CALM,U=.27,D=.25,yaw=.35,px=.6,py=.4,cl=.02) if t<23 else tk(A(WOW,U=.27,D=.25,yaw=-.35 if t<28.4 else .3,px=-.75 if t<28.4 else .5,cl=.03),235,t,.03,.40) if t<31.6 else A(WOW,yaw=.35,px=.8,cl=.04) if t<34.0 else A(WOW,cl=.35)
        elif n=='br': g=tk(A(CALM,U=.28,D=.25,yaw=-.25,px=-.5,py=.1),232,t,.05,.46) if t<T.VY else A(WOW,cl=.38)
        elif n=='in': g=A(CALM,yaw=-.35,px=-.6,cl=.05+.05*abs(s_(t*13)),mw=.15) if t<32.6 else A(CALM,U=.29,D=.27,yaw=-.35,px=-.8,cl=.02) if t<34 else A(WOW,cl=.35)
        else: g=blink(A(SMI,yaw=-.3,px=-.6),t) if t<32.6 else A(CALM,U=.26,yaw=-.35,px=-.8) if t<34 else A(GRIN,cl=.3)
        if n in T.PRY and t>T.PRY[n]: rt=(t-T.PRY[n])*9
        elif n=='br' and t>T.VY: rt=(t-T.VY)*14
        else: rt=.04*s_(t*4+len(n)*2)
        bz=bez('au') if n=='au' else None
        if bz: bz.__enter__()
        f=shary(k,f,n,g,(x,y,z),r,rot=rt,S=ST(t,1.),post=(lambda c,X,Y,R:pyl(c,X,Y,R,.45)) if n!='de' else None,capj=.4*(n=='br' and t>T.VY))
        if bz: bz.__exit__()
        if n=='br':                                                    # базука: смотрит в дуло, крутит
            e=ss(t,17.0,17.2);dn=1. if t<T.VY else 0;C=(x-.52,y-.38,z+.10) if t<T.VY else (x-.6,y-.2,z+.1);X,Y,Z,p=k.P(C);f=k.za(f,lambda q:stvol(q,'bazuka',X,Y,p*1.0,.05*s_(t*7)+(.10*s_(t*23) if t<T.VY else (t-T.VY)*9),-1,T.VY<=t<T.VY+.09,t,ruka=.0018*p)[0],Z-.35) if Z>.7 else f
        if n=='de' and t>23.0:                                         # фонарик и квитанция
            q=ss(t,31.55,31.85);X,Y,Z,p=k.P((x+.50,y-.18,.55+.18*q-(1-ss(t,31.4,31.6))*0))
            if t>31.5:
                a,b,_,pp=k.P([mx(m,n_,sv) for m,n_ in zip((3.4,5.0,.7),gl_)]);an=math.atan2(b-Y,a-X)
                if t>31.95:
                    w=.42*pp;nx_,ny_=-math.sin(an),math.cos(an);f=ov(f,lambda c:(c.move_to(X+.18*p*math.cos(an),Y+.18*p*math.sin(an)),c.line_to(a+nx_*w,b+ny_*w),c.line_to(a-nx_*w,b-ny_*w),c.close_path(),c.set_source_rgba(1,.96,.7,.24),c.fill()));f=glow(f,a,b,w*.9,(255,240,180),.22)
                f=k.za(f,lambda q_:ov(q_,lambda c:(c.translate(X,Y),c.rotate(an),rr(c,-.22*p,-.055*p,.32*p,.11*p,.03*p),fs(c,'#2a2d48',.02*p),poly(c,[(.10*p,-.055*p),(.21*p,-.10*p),(.21*p,.10*p),(.10*p,.055*p)]),fs(c,'#ffcf3a',.02*p))),Z-.4);f=ruki(f,[(X-.08*p,Y+.02*p,.0013*p,-.3,1)])
    # выстрел
    for u,P_ in((T.VY,(-3.2,2.4,.75)),):
        if 0<=t-u<.14: X,Y,Z,p=k.P(P_);f=vspyh(f,X,Y,math.pi,1.5*p,t,1) if Z>.7 else f
    if T.VY<=t<T.VY+.06: X,Y,Z,p=k.P((mx(-3.4,-8,(t-T.VY)/.06),2.4,.85));f=spr(f,'raketa',X,Y,p*1.3,270)
    if T.VY+.06<=t<21:
        X,Y,Z,p=k.P((-7.9,2.4,1.));f=k.za(f,lambda q:vzryv(q,X,Y,t,T.VY+.06,2.4*p,1,2),Z-1.5) if Z>.7 else f;X,Y,Z,p=k.P((7.9,2.4,1.6));f=iskry(dym(f,X,Y,t,T.VY+.47,12,1.6*p/200,(.8,.7,.65),1.2),X,Y,t,T.VY+.47,50,p/200) if Z>.7 else f
        X,Y,Z,p=k.P((-2.3,2.4,.8));f=dym(f,X,Y,t,T.VY,14,1.8*p/250,(.95,.9,.95),1.1)
    if t>34.4:                                                        # чека выскочила, все в окно
        f=linii(f,t,960,560,30,.16);X,Y,Z,p=k.P((1.06,5.0,1.3));f=glow(f,X,Y,.5*p,(255,120,40),.5*(int(t*18)%2))
    if t>35.9: f=FL(f,ss(t,35.9,36.25))
    return f
def frame(n):
    k=Kd(n);t=k.t;f=k.img;f=kopy_(k,f)
    f=prodavec(k,f) if k.i!=2 else f
    f=geroi(k,f) if t<13.15 else f
    if t>=17: f=hvost2(k,f)
    f=oskolki(k,f);f=puli3(k,f);f=obval(k,f)
    f=bloom(np.clip(f,0,400),.25,200);f=tablo(f,t+30,4,-9,1035000+t*700,3370000+t*21000,0,1.);return np.clip(f,0,255).astype(np.uint8)
if __name__=='__main__':
    if _A[2]=='list':
        w=int(_A[4]);I=[]
        for q in _A[5:]: im=cv2.resize(frame(int(q)),(w,w*9//16),interpolation=cv2.INTER_AREA);cv2.putText(im,q,(8,w*9//16-10),0,.7,(255,255,0),2);I.append(im)
        nc=3;I+=[I[0]*0]*(-len(I)%nc);Image.fromarray(np.vstack([np.hstack(I[i:i+nc]) for i in range(0,len(I),nc)])).save(_A[3],quality=88)
    elif _A[2]=='r':
        cv2.setNumThreads(2);os.makedirs(_A[5],exist_ok=True)
        for n in range(int(_A[3]),int(_A[4])):
            if os.path.exists('%s/%05d.npz'%(D3,n)) and not os.path.exists('%s/%05d.jpg'%(_A[5],n)): cv2.imwrite('%s/%05d.jpg'%(_A[5],n),frame(n)[...,::-1],[1,95])
    elif _A[2]=='spisok': cv2.setNumThreads(1);[cv2.imwrite('%s/%s.jpg'%(_A[4],q.strip()),frame(int(q))[...,::-1],[1,95]) for q in open(_A[3])]
