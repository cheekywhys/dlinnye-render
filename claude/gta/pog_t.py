# pog_t.py — ПОГОНЯ: где что находится в каждый миг. Общее для съёмки в Блендере (pog3d.py) и рисовки героев (pog2.py)
# мир: улица вдоль Y, герои едут в −Y; перекрёстки через каждые 70 м (y=−70k); x — поперёк, z — вверх; машина носом в −Y при повороте 0
import math
ss=lambda t,a,b:(lambda u:u*u*(3-2*u))(min(1,max(0,(t-a)/(b-a))))
mx=lambda a,b,u:a+(b-a)*u;S_=math.sin
FPS=30;KON=24.7;CUT=[0,6.6,11.5,14.8,17.2,KON]                       # сцены: спереди, сбоку, из-за руля, автобус, снова спереди
def mir(f):                                                           # время фильма → время мира (в сцене с автобусом — замедление)
    if f<14.8: return f
    if f<17.2: return 14.82+(f-14.8)*.42
    return 15.83+(f-17.2)
def shot(f): return max(i for i in range(5) if f>=CUT[i]) if f>0 else 0
def _int(v,t,n=60):                                                   # путь по скорости
    return sum(v(t*(i+.5)/n) for i in range(n))*t/n
VH=lambda t:mx(20,3.2,ss(t,15.9,17.8))
_C={}
def YH(t):
    if t<=15.9: return 20-20*t
    k=round(t,4)
    if k not in _C: _C[k]=20-20*15.9-_int(lambda u:VH(15.9+u),t-15.9)
    return _C[k]
UDAR=14.98                                                            # врезались в автобус (y=−280)
def hero(t):                                                          # x,y,z, поворот по z, тангаж, крен
    x=1.0*S_(t*1.25)*(1-ss(t,12.6,13.6))*(1-ss(t,6.2,7.0)*.6)+2.3*ss(t,6.0,7.2)*(1-ss(t,11.0,12.4))+2.5*ss(t,15.6,16.8)
    q=.05;dx=0 if t<.1 else (hero_x(t+q)-hero_x(t-q))/(2*q);yaw=math.atan2(dx,VH(t))*1.25
    z=.012*S_(t*31)+.010*S_(t*47);z+=.10*math.exp(-(t-UDAR)*5)*abs(S_((t-UDAR)*14))*(t>UDAR)+.06*math.exp(-abs(t-9.05)*6)
    return x,YH(t),z,yaw,.010*S_(t*23)+.05*math.exp(-(t-UDAR)*4)*S_((t-UDAR)*18)*(t>UDAR),.016*S_(t*17)-yaw*.12
def hero_x(t): return 1.0*S_(t*1.25)*(1-ss(t,12.6,13.6))*(1-ss(t,6.2,7.0)*.6)+2.3*ss(t,6.0,7.2)*(1-ss(t,11.0,12.4))+2.5*ss(t,15.6,16.8)
R_=9.
def vyezd(t,sg,ta,xl):                                                # полиция вылетает из боковой улицы sg и встаёт на полосу xl к мигу ta (y=−8)
    v=18.;d=R_*math.pi/2/v;t0=ta-d
    if t<t0: return sg*(sg*xl+R_)+sg*22*(t0-t),1.,0.,-sg*math.pi/2*1.0,0.,0.
    th=(t-t0)/d*math.pi/2;cx=sg*(sg*xl+R_);k=math.sin(min(1,(t-t0)/d)*math.pi)
    return cx-sg*R_*math.sin(th),-8+R_*math.cos(th),0.,-sg*(math.pi/2-th)+sg*.42*k,0.,sg*.05*k
def pogon(t,sg,ta,xl,gap,xf):                                         # после поворота — держит дистанцию gap(t) за героями
    if t<=ta: return vyezd(t,sg,ta,xl)
    g0=-8-YH(ta);u=ss(t,ta,ta+1.35);y=YH(t)+mx(g0+2*(t-ta)*(1-u),gap(t),u);q=.05
    x=lambda s:mx(xl,xf(s),ss(s,ta,ta+1.6));yaw=math.atan2((x(t+q)-x(t-q))/(2*q),VH(min(t,15)))*1.2
    return x(t),y,.012*S_(t*29+sg),yaw,.010*S_(t*21+sg),.014*S_(t*19)-yaw*.15
BUM1=9.02
def kuvyrok(t,P0,t0,v,w,ax=0,g=11.,hh=.85,vz=7.,kon=None):            # подброшена взрывом: летит, кувыркается, бьётся об асфальт и скользит
    d=t-t0;x,y,z,*_=P0;T1=2*vz/g;T2=T1+2*vz*.42/g;T3=T2+2*vz*.16/g
    if d<T1: h=vz*d-g*d*d/2
    elif d<T2: e=d-T1;h=vz*.42*e-g*e*e/2
    elif d<T3: e=d-T2;h=vz*.16*e-g*e*e/2
    else: h=0
    n=round(w*T3/math.pi)*math.pi or math.pi;a=n*min(1,d/T3)**.85     # заканчивает ровно на крыше или на колёсах
    dist=(v*(1-math.exp(-d*1.15))/1.15)
    c=abs(math.cos(a));low=.55*c+.0+abs(math.sin(a))*1.4               # чтобы не проваливалась
    return x+v*.05*d,y-dist,max(0,h),a,d
def cop1(t):
    f=lambda s:pogon(s,-1,1.95,-2.9,lambda q:mx(9.5,8.2,ss(q,5.5,7.5)),lambda q:-3.0+1.9*ss(q,6.0,7.4)+2.9*ss(q,7.2,8.2)+.3*S_(q*1.7))
    return f(t) if t<BUM1 else None
def cop2(t): return pogon(t,1,2.3,3.1,lambda q:mx(11.0,34.0,ss(q,9.3,14.2)) if q>7 else mx(11.,15.,ss(q,5.6,7.)),lambda q:3.2+.25*S_(q*1.5+1)-5.6*ss(q,9.35,10.3)*(1)+.0)
def cop3(t):                                                          # догоняет от перекрёстка −140
    y=YH(t)+mx(60,37,ss(t,8.5,14.));return 3.0+.2*S_(t*1.3),y,.012*S_(t*27),0.,.01*S_(t*20),.012*S_(t*18)
STOPB=-280+2.6                                                        # борт автобуса со стороны погони
def _tk(c):                                                           # миг, когда нос копа касается автобуса
    a,b=15.,20.
    for _ in range(40):
        m=(a+b)/2;(a,b)=(m,b) if c(m)[1]-2.5>STOPB else (a,m)
    return a
UD2=_tk(cop2);UD3=_tk(cop3)
def avtobus(t):                                                       # x центра, крен на рессорах; едет из −x в +x, носом в +x
    v=11.;ts=14.1;tb=1.35;d=v*tb/2
    if t<ts-tb: x=-d-v*(ts-tb-t)
    elif t<ts: e=ts-t;x=-v/tb*e*e/2
    else: x=0
    k=.05*math.exp(-(t-ts)*3)*S_((t-ts)*9)*(t>ts)+.035*ss(t,ts-tb,ts-.4)*(t<ts);j=.07*math.exp(-(t-UDAR)*3)*S_((t-UDAR)*13)*(t>UDAR)+sum(.05*math.exp(-(t-u)*3)*S_((t-u)*12) for u in(UD2,UD3) if t>u)
    return x+1.6*0,-280.-.35*ss(t,UDAR,UDAR+.4),0.,k,j
# поперечные машины: (перекрёсток k, знак направления по x, полоса y, время прохода x=0, скорость, цвет)
POPER=[(1,1,2.6,5.35,13,0),(1,-1,-2.6,5.0,12,1),(2,1,2.6,8.95,12,2),(2,-1,-2.6,7.05,14,3),(3,-1,-2.6,10.72,13,4),(3,1,2.6,12.5,13,5),(3,1,2.6,10.2,13,1),(0,-1,-2.6,-.3,12,2),(5,1,2.6,17.,10,3)]
def poper(i,t):
    k,s,yl,t0,v,c=POPER[i];return s*v*(t-t0),-70*k+yl*1.,0.,s*math.pi/2
VSTR=[(-4.7,11,-150,0),(-4.7,12,-215,3),(-4.7,12,-330,5),(-4.7,11,-90,1)]       # встречные: полоса, скорость, y в t=8, цвет (едут в +Y)
def vstr(i,t):
    x,v,y0,c=VSTR[i];return x,y0+v*(t-8),0.,math.pi
# --- посадочные места: x,y,z центра шара в координатах машины, радиус
MEST=dict(us=(.52,-.02,1.30,.40),br=(-.50,.02,1.28,.38),**{'in':(.02,.74,1.22,.31)},au=(-.60,1.50,1.33,.37))
def duck(t,n):                                                        # кто насколько пригнулся
    k=0.
    for a,b,e in PRI[n]: k=max(k,ss(t,a,a+.14)*(1-ss(t,b,b+.22))*e)
    return k
PRI=dict(us=[(3.55,4.25,.8),(6.45,6.9,.7),(8.3,8.8,.6),(9.0,9.7,.8),(14.50,15.62,1.)],br=[(1.9,2.45,.6),(3.45,4.6,1.),(4.8,5.5,.8),(5.9,7.6,1.),(7.9,9.9,1.),(10.6,11.2,.8),(14.45,15.62,1.)],**{'in':[(3.4,4.4,1.),(4.9,5.6,.9),(6.0,6.6,.8),(7.4,9.8,1.),(14.5,15.6,1.)]},au=[(14.58,15.62,1.)])
def lok(P,car):                                                       # точка машины → мир (поворот z, потом тангаж x, крен y — малые)
    x,y,z=P;X,Y,Z,a,p,r=(tuple(car)+(0.,)*6)[:6]
    x,z=x*math.cos(r)+z*math.sin(r),-x*math.sin(r)+z*math.cos(r);y,z=y*math.cos(p)-z*math.sin(p),y*math.sin(p)+z*math.cos(p)
    return X+x*math.cos(a)-y*math.sin(a),Y+x*math.sin(a)+y*math.cos(a),Z+z
def mesto(n,t):
    x,y,z,r=MEST[n];d=duck(t,n);z-=.42*d if n!='au' else .30*d;return lok((x,y,z),hero(t)),r
# --- камера: место, куда смотрит, фокус (мм при матрице 36)
def tr(t,*Q): a=sum(q*math.exp(-(t-b)*5) for b,q in Q if t>=b);return a*S_(t*61),a*S_(t*73+1)
KEY=lambda t,L:(lambda a,b:[mx(p,q,ss(t,a[0],b[0]) if b[0]>a[0] else 0) for p,q in zip(a[1:],b[1:])])(max([k for k in L if k[0]<=t] or [L[0]],key=lambda k:k[0]),min([k for k in L if k[0]>t] or [L[-1]],key=lambda k:k[0]))
def kam(f):
    t=mir(f);i=shot(f);h=hero(t);hx,hy=h[0],h[1]
    if i==0:                                                          # спереди: (t, dx, dy, z, цель x,y,z, фокус)
        q=KEY(t,[(0,-1.3,-5.6,1.15,0,3,1.45,24),(1.5,-.9,-5.7,1.5,0,6,1.45,24),(2.4,-.6,-5.6,1.65,-.5,8,1.35,25),(3.2,.2,-5.4,1.62,0,4,1.35,27),(4.0,.8,-5.2,1.55,0,2,1.30,28),(4.7,.9,-4.6,1.55,.35,0,1.32,34),(6.0,.8,-4.5,1.55,.35,0,1.32,35),(6.6,.8,-4.5,1.55,.3,0,1.3,34)])
        dx,dy=tr(t,(3.5,.03),(4.35,.04),(5.0,.03));return (.55*hx+q[0]+dx,hy+q[1],q[2]+dy),(.8*hx+q[3],hy+q[4],q[5]),q[6]
    if i==1:                                                          # сбоку, едем рядом по встречной
        q=KEY(t,[(6.6,-6.6,2.3,1.75,.4,.9,1.35,30),(7.4,-6.8,2.4,1.7,.4,1.2,1.3,28),(8.3,-8.1,4.4,1.55,0,4.2,1.15,21),(9.3,-8.4,5.9,1.65,0,5.6,1.5,19),(9.7,-8.3,5.6,1.65,0,5.0,1.45,20),(10.1,-6.8,2.6,1.7,.3,.9,1.3,27),(11.5,-5.9,1.4,1.65,.4,.5,1.3,33)])
        dx,dy=tr(t,(BUM1,.10));return (hx+q[0],hy+q[1]+dx,q[2]+dy),(hx+q[3],hy+q[4]+dx,q[5]),q[6]
    if i==2:                                                          # глазами экипажа, над лобовым
        p=lok((-.05,1.0,1.95),h);dx,dy=tr(t,(14.1,.02));z=mx(20,24,ss(t,12.6,14.7));return (p[0]+dx,p[1],p[2]+dy),(p[0]*.6,p[1]-20,-1.6+.2*S_(t*1.7)-.6*ss(t,14.4,14.8)),z
    if i==3:                                                          # с той стороны автобуса, у земли
        dx,dy=tr(t,(UDAR,.12));u=ss(t,14.82,15.75);return (-3.7+dx,-292.5,.95+dy),(mx(.2,.5,u),mx(-280,-287,ss(t,15.0,15.6)),1.45),24
    q=KEY(t,[(15.75,-1.6,-5.6,1.7,-2.6,6,1.6,22),(17.,-1.7,-5.6,1.85,-3.2,7,1.8,22),(18.4,-1.5,-5.2,1.75,-2.6,4,1.55,25),(19.0,-.5,-4.8,1.6,-.3,0,1.35,31),(21.2,-.5,-4.5,1.6,-.3,0,1.33,34)])
    dx,dy=tr(t,(UD2,.05),(UD3,.05));return (hx+q[0]+dx,hy+q[1],q[2]+dy),(hx+q[3],hy+q[4],q[5]),q[6]
def proj(P,K,W=1920,H=1080):                                          # мир → экран: x,y, глубина, пикселей на метр
    C,T,fl=K;f=[T[i]-C[i] for i in range(3)];n=math.sqrt(sum(q*q for q in f));f=[q/n for q in f];r=(f[1],-f[0],0.);n=math.hypot(*r[:2]);r=[q/n for q in r];u=(r[1]*f[2]-r[2]*f[1],r[2]*f[0]-r[0]*f[2],r[0]*f[1]-r[1]*f[0]);d=[P[i]-C[i] for i in range(3)]
    z=sum(a*b for a,b in zip(d,f));k=W*fl/36/max(z,.01);return W/2+sum(a*b for a,b in zip(d,r))*k,H/2-sum(a*b for a,b in zip(d,u))*k,z,k
if __name__=='__main__':
    print('UD2',UD2,'UD3',UD3)
    for f in range(0,int(KON*2)): t=mir(f/2);print(f/2,round(t,2),'hero',[round(q,2) for q in hero(t)[:4]],'c1',cop1(t) and [round(q,1) for q in cop1(t)[:4]],'c2',[round(q,1) for q in cop2(t)[:4]],'bus',round(avtobus(t)[0],1))
