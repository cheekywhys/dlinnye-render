from dvig2 import *
S=scena('R5')
from dvig2 import T
from gl import T as TT,on
from gl4 import kevin
def pas(t):
    if t<T.TK+.8: return .3*abs(s_(t*3))
    o=.18*abs(s_(t*5)) if t<11 else 0
    if 17.2<t<T.TBAG+3: o=max(o,.75*abs(s_(t*6)))
    return o
def kv(k,f):
    t=k.t;h=T.hero(t);L,j=T.kev(t);C=lok_((L[0],L[1],L[2]+j),h);x,y,z,p=k.P(C);S_=1.5 if L[1]<1 else 1.9
    return k.za(f,lambda w:ov(w,on(TT(x,y,S_*p/620,h[5]+.04*s_(t*4)),kevin,pas(t),t,.4*s_(t*1.2),1 if t>T.TBAG else 0)),z-.35) if z>.7 else f
MSH=((-.35,2.1,1.25),(.35,2.3,1.25))
def meh(k,f):
    t=k.t;h=T.hero(t)
    for i,L in enumerate(MSH):
        if t>T.TBAG+.2*i: continue
        P=(L[0]-.0,L[1],L[2]+(.10*abs(s_(t*12)) if t>17.3 else 0));x,y,z,p=k.P(lok_(P,h));f=k.za(f,lambda w:ov(w,on(TT(x,y,p*.0032,h[5]+(.2*s_(t*14) if t>17.3 else 0)),meshok,t)),z-.2) if z>.7 else f
    return f
RN=np.random.default_rng(4).uniform(0,1,(420,6))
def dengi(k,f,far):                                                       # деньги шлейфом за самолётом, кружась вниз
    t=k.t
    if t<T.TBAG: return f
    L=[]
    for i,q in enumerate(RN):
        a=T.TBAG+q[0]*7.4*(q[1]**.35 if 0 else 1);d=t-a
        if not 0<d<5: continue
        h=T.hero(a);L.append((h[0]+(q[2]-.5)*(1.2+3.2*d)+.8*s_(d*3+q[3]*6),h[1]+2.4-30*.80*min(d,.5)-3*d*0+(q[4]-.5)*2.5*d,h[2]+1.7+2.4*d*math.exp(-d*1.5)-1.9*d+.4*s_(d*4+q[5]*6),i,d))
    S_=[]
    for X,Y,Z,i,d in L:
        x,y,z,p=k.P((X,Y,Z))
        if z>.8 and (z>k.P(T.hero(t)[:3])[2]-.6)==far and -100<x<2020 and -100<y<1180: S_.append((z,x,y,p,i,d))
    def fn(c):
        for z,x,y,p,i,d in sorted(S_,reverse=True):
            s=p*.34
            if s<2: s=2
            c.save();c.translate(x,y);c.rotate(RN[i][3]*6.3+d*2);c.scale(max(.15,abs(math.cos(d*5+i))),1);c.rectangle(-s*.5,-s*.24,s,s*.48);c.set_source_rgb(*((.40,.82,.42) if i%2 else (.55,.90,.50)));c.fill_preserve();c.set_source_rgb(.06,.22,.10);c.set_line_width(max(1,s*.06));c.stroke()
            if s>16: c.arc(0,0,s*.13,0,7);c.set_source_rgb(.12,.45,.20);c.fill()
            c.restore()
    return k.za(f,lambda w:ov(w,fn),min([q[0] for q in S_])+1.5) if S_ else f
def do(k,f):
    import cv2;k.z=cv2.medianBlur(k.z.astype(np.float32),5);f=dengi(k,f,True);h=T.hero(k.t);zad=k.K[0][1]>h[1]+1.5;f=meh(k,f);return kv(k,f) if T.kev(k.t)[0][1]>1 and not zad else f
def posle(k,f):
    t=k.t;h=T.hero(t);zad=k.K[0][1]>h[1]+1.5
    if zad or T.kev(t)[0][1]<=1: f=kv(k,f)
    return dengi(k,f,False)
frame=risuj(do=do,posle=posle)
if __name__=='__main__': main(frame)
