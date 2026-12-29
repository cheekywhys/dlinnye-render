# s_N_t.py — М4-2: Бразилию уносит базукой сквозь три стены
from ct import *
KON=3.9;CUT=[0,KON];shot=shot_(CUT);mir=lambda f:f*.85
W_=(-9.,-21.,-33.);LY=-43.;V=17.;XB=9.6
UD=[.18+(-9.-y)/V for y in W_];TL=.18+(-9.-LY)/V
def bra(t):
    y=-9-V*(t-.18)
    if t<TL: return (XB,y,1.75+.12*S_(t*9)),t*-12.
    d=t-TL;return (XB,LY+.42,mx(2.3,.60,ss(d,.35,1.3)**1.6)),0.
def akt(t):
    a={}
    for i in range(3): a['w%d'%i]=(XB,W_[i],0) if t<UD[i] else None;a['d%d'%i]=(XB,W_[i],0) if t>=UD[i] else None
    a['v0']=(-2.6,-60+11*t,0,math.pi);a['v1']=(2.8,-2-12*t,0,0);a['v2']=(-4.9,-95+11*t,0,math.pi);return a
def shary(t): return dict(br=(bra(t)[0],.42))
svet=lambda t:(XB-1.5,min(max(bra(t)[0][1],LY),0),0)
VSP=[]
def kam(f):
    t=mir(f);y=bra(min(t,TL))[0][1];dx,dy=tr(t,*[(u,.07) for u in UD],(TL,.10));u=ss(t,TL-.5,TL+.3);yy=mx(y-5.0,LY-5.4,u)
    return (mx(2.6,5.4,u)+dx,yy,1.7+dy),(XB-.3,mx(y+2.2,LY+.3,u),mx(1.8,1.25,u)),mx(22,30,u)
