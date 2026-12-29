# s_G_t.py — М2-5: по набережной через прохожих, глазами экипажа
from ct import *
KON=7.4;CUT=[0,KON];shot=shot_(CUT);mir=lambda f:f;V=17.
def hx(t): return mx(3.,12.4,ss(t,0,.75))+1.5*S_((t-.8)*1.9)*ss(t,.6,1.2)
def Yh(t): return -12-V*t
def hero(t): q=.05;return hx(t),Yh(t),(.18 if hx(t)>7 else 0)+.012*S_(t*31)+.01*S_(t*47)+.22*math.exp(-((t-.42)/.09)**2),math.atan2((hx(t+q)-hx(t-q))/(2*q),V)*1.1,.01*S_(t*23)+.06*math.exp(-((t-.36)/.08)**2),.016*S_(t*17)
# прохожие: миг удара, кто, x относительно машины, скорость навстречу
PRO=[(1.15,'fr',-.5,2.),(1.75,'jp',.55,3.),(2.35,'ca',-.1,2.),(2.95,'eg',.6,3.),(4.55,'gb',-.55,2.),(5.2,'fr',.45,3.),(5.75,'jp',-.5,2.),(6.35,'ca',.3,3.),(6.95,'eg',-.3,2.)]
SP=3.45                                                                # Италия-купальщик шлёпается на капот
def prok_(i,t):
    a,n,dx,v=PRO[i];x=hx(a)+dx;y=Yh(a)-2.6-v*0
    if t<a: w=.5*S_(t*7+i)*(a-t<1.6);return (x+w,y-v*(a-t),.18+.40+.25*abs(S_(t*11+i))),.40,0
    d=t-a;return (x+(3.5 if dx>0 else -3.5)*d,y-13*d,.6+(8.5+i%3)*d-6.5*d*d),.42,d*(9 if dx>0 else -9)
def ital(t):
    if t<SP: a=SP-t;return (hx(SP)+.1,Yh(SP)-3.2-2*a,.58+.25*abs(S_(t*9))),.42,0
    if t<4.75: w=ss(t,4.25,4.75);return lok((.0-1.9*w,-1.15-.25*ss(t,3.6,4.3),1.02-.25*w),hero(t)),.44,.12*S_((t-SP)*3)-1.4*w
    d=t-4.75;return (hx(4.75)-2-3*d,Yh(4.75)-6*d,max(.5,.9+2*d-6*d*d)),.44,-1.4-6*d
def akt(t):
    a={}
    for i in range(4): x=(14.9,9.9,14.6,10.3)[i];t0=(1.5,2.6,4.1,5.5)[i];x=hx(t0)+(-.2,.3,.1,-.4)[i];y=Yh(t0)-2.4;P=(x,y,.18,i*1.3);a['l%d'%i]=P if t<t0 else kuv(t-t0,P,((-4,5,4,-5)[i],-11.),0,2.,(7,8,6.5,7.5)[i],.35,polov=5) if t<t0+1.5 else None
    for i,(x,v,y0) in enumerate(((-4.7,11,-60),(-4.7,12,-130),(1.5,-9,-60))): a['v%d'%i]=(x,y0+v*t,0,math.pi if v>0 else 0)
    return a
def mesto(n,t): x,y,z,r=MEST0[n];return lok((x,y,z),hero(t)),r
def shary(t):
    o={n:mesto(n,t) for n in('us','br','in','au')};o['it']=ital(t)[:2]
    for i in range(len(PRO)):
        P,r,_=prok_(i,t)
        if abs(P[1]-Yh(t))<40: o['mx_%d'%i]=(P,r)
    return o
VSP=[]
def kam(f):
    t=mir(f);h=hero(t);p=lok((-.05,1.05,2.0),h);q=mx(20,22,ss(t,0,5));dx,dy=tr(t,(.36,.05),(SP,.07),*[(a,.03) for a,*_ in PRO],*[(b,.05) for b in(1.5,2.6,4.1,5.5)]);return (p[0]+dx,p[1],p[2]+dy),(hx(t+.5)*.7+p[0]*.3+dx,p[1]-20,-1.5+.15*S_(t*1.7)),q
