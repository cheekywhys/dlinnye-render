from dvig2 import *
S=scena('S6')
from dvig2 import T
from gl import furazhka
import cv2
YW=.42;TVC=(-2.35,1.55);
def tvp(x,z): c,s=math.cos(YW),math.sin(YW);X,Y=x,-.045;return (TVC[0]+X*c-Y*s,TVC[1]+X*s+Y*c,z)
def tv(k,f):                                                          # на экране — первые секунды этого же ролика
    i=min(int(k.t*30)+20,KD[-1]);j=min(KD,key=lambda q:abs(q-i));im=cv2.imread('%s/%03d.jpg'%(PT,j))[...,::-1].astype(np.float32)
    h,w=im.shape[:2];Q=[k.P(tvp(x,z)) for x,z in((-1.14,2.14),(1.14,2.14),(1.14,.86),(-1.14,.86))]
    if min(q[2] for q in Q)<.3: return f
    M=cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),np.float32([q[:2] for q in Q]));A_=cv2.warpPerspective(im,M,(W,H),flags=cv2.INTER_AREA);m=cv2.warpPerspective(np.ones((h,w),np.float32),M,(W,H))[...,None]
    g=f*(1-m)+np.clip(A_*1.08+6,0,255)*m;return k.za(f,lambda w_:g,min(q[2] for q in Q)-.12)
PT='/home/claude/gta/ekran';import glob
KD=sorted(int(os.path.basename(p)[:3]) for p in glob.glob(PT+'/*.jpg'))
def fur(k,f):                                                         # фуражка висит на крючке, потом на голове
    t=k.t;P=T.de(t)
    if t<T.TK+.35:
        u=ss(t,T.TK-.1,T.TK+.35);C=(mx(4.55,P[0],u),mx(3.15,P[1]-.1,u),mx(2.05,P[2]-.0,u)+.7*math.sin(math.pi*u));x,y,z,p=k.P(C);r=p*.52;f=k.za(f,lambda w:ov(w,lambda c:(c.translate(x,y),c.rotate(6.28*u),c.scale(r,r),furazhka(c,0))),z-.5) if z>.7 else f
    return f
def posle(k,f):
    t=k.t;P=T.de(t);f=fur(k,f)
    if t<T.TK-.2:                                                     # плед, кружка
        x,y,z,p=k.P((P[0],P[1]-.45,P[2]-.47))
        def pl(c):
            c.move_to(x-.62*p,y+.02*p);c.curve_to(x-.3*p,y-.10*p,x+.3*p,y-.10*p,x+.62*p,y+.02*p);c.line_to(x+.74*p,y+.42*p);c.curve_to(x+.3*p,y+.50*p,x-.3*p,y+.50*p,x-.74*p,y+.42*p);c.close_path();c.clip_preserve();c.set_source_rgb(.72,.10,.14);c.paint()
            for i in range(-6,7): c.move_to(x+i*.13*p,y-.2*p);c.line_to(x+i*.15*p,y+.6*p);c.set_source_rgba(1,.9,.75,.55 if i%2 else .25);c.set_line_width(.035*p);c.stroke()
            for i in range(4): c.move_to(x-p,y+(.05+i*.12)*p);c.curve_to(x-.3*p,y+(-.02+i*.12)*p,x+.3*p,y+(-.02+i*.12)*p,x+p,y+(.05+i*.12)*p);c.set_source_rgba(.2,.02,.10,.45);c.set_line_width(.04*p);c.stroke()
            c.reset_clip();c.move_to(x-.62*p,y+.02*p);c.curve_to(x-.3*p,y-.10*p,x+.3*p,y-.10*p,x+.62*p,y+.02*p);c.line_to(x+.74*p,y+.42*p);c.curve_to(x+.3*p,y+.50*p,x-.3*p,y+.50*p,x-.74*p,y+.42*p);c.close_path();c.set_source_rgb(.12,.05,.12);c.set_line_width(.022*p);c.stroke()
        f=k.za(f,lambda w:ov(w,pl),z-.4)
        u=ss(t,8.9,9.4)*(1-ss(t,9.9,10.2));C=(P[0]+.52-.25*u,P[1]-.60,P[2]-.28+.26*u);x2,y2,z2,p2=k.P(C)
        def kr(c): rr(c,x2-.11*p2,y2-.13*p2,.22*p2,.25*p2,.03*p2);fs(c,'#ffd23a',.014*p2);c.arc(x2+.14*p2,y2,.06*p2,-1.4,1.4);c.set_source_rgb(.10,.07,.14);c.set_line_width(.03*p2);c.stroke();[(c.move_to(x2+(q-.5)*.12*p2,y2-.17*p2),c.curve_to(x2+(q-.5)*.12*p2+.05*p2*s_(t*3+q*4),y2-.24*p2,x2+(q-.5)*.12*p2-.05*p2*s_(t*3+q*4),y2-.31*p2,x2+(q-.5)*.12*p2,y2-.38*p2),c.set_source_rgba(1,1,1,.35),c.set_line_width(.02*p2),c.stroke()) for q in(.2,.8)]
        f=k.za(f,lambda w:ov(w,kr),z2-.3);f=ruk(k,f,[((C[0]+.02,C[1]-.06,C[2]-.06),.1,1,.0013)],.3)
    elif t>T.TK+.4: f=ruk(k,f,[((P[0]+sg*.60,P[1]-.2,P[2]+.12+.12*abs(s_(t*7))),sg*.5,-sg,.0014) for sg in(-1,1)],.4)
    return f
T.EX[0]['g']=lambda t:A(CALM,U=.23,D=.21,yaw=-.35,px=-.75) if t<6.2 else A(CALM,U=.22,D=.20,yaw=-.05,mw=.24) if t<9.2 else A(CALM,U=.16,D=.17,lid=.2) if t<T.TK else A(HA,U=.26,D=.23,mw=.32)
frame=risuj(do=tv,posle=posle)
if __name__=='__main__': main(frame)
