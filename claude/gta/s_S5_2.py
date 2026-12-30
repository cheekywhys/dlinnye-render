from dvig2 import *
import s_S4_2 as S4
S=scena('S5')
from dvig2 import T
S4.T=S;T=S
from gl import T as TT,on
from gl4 import kevin
def kv(k,f):
    t=k.t;P=(-4.15,-2.,.72);x,y,z,p=k.P(P)
    return k.za(f,lambda w:ov(w,on(TT(x,y,3.3*p/620,.03*s_(t*3)),kevin,.10*abs(s_(t*2.4))+(.5*abs(s_(t*6)) if t>31 else 0),t,.4*s_(t*1.2),0)),z-.4) if z>.7 else f
STR=('ROADS','BRIDGE','1 TANK','42 CARS','HOTEL POOL','CAR WASH','PALM TREES','DONUT','ONE CASTLE')
def schet(k,f):                                                       # длинный счёт: от Германии по асфальту к камере
    t=k.t;A_=T.de(t)
    if A_ is None or t>TH_: return f
    u=ss(t,T.TB-.3,T.TB+1.5);top=(A_[0]+.0,A_[1]-.42,A_[2]-.27);N=26;L=[]
    for i in range(N+1):
        s=i/N*(.18+.82*u)*4.6;z_=max(.03,top[2]-s) if s<top[2] else .03;y_=top[1]-.05-(max(0,s-top[2]));L.append((s,(top[0]+.10*s_(s*2+t)*(s/4.6),y_,z_)))
    W_=.34;Q=[(k.P((P[0]-W_,P[1],P[2])),k.P((P[0]+W_,P[1],P[2])),s) for s,P in L]
    if min(q[0][2] for q in Q)<.5: Q=[q for q in Q if q[0][2]>.5]
    if len(Q)<3: return f
    def fn(c):
        c.move_to(*Q[0][0][:2]);[c.line_to(*q[0][:2]) for q in Q[1:]];[c.line_to(*q[1][:2]) for q in Q[::-1]];c.close_path();c.set_source_rgb(.99,.98,.94);c.fill_preserve();c.set_source_rgb(.10,.08,.16);c.set_line_width(4);c.stroke()
        j=0
        for i in range(1,len(Q)-1,2):
            a,b,s=Q[i];w=b[0]-a[0];h=w/7.5
            if i>1 and Q[i][0][1]-Q[i-2][0][1]<h*.95: continue
            if i==1: nadpis(c,'BILL',(a[0]+b[0])/2,(a[1]+b[1])/2,h*1.9,(.85,.1,.12),(1,1,1),.04);continue
            m=STR[j%len(STR)];j+=1;c.save();c.translate(a[0]+w*.08,(a[1]+b[1])/2+h*.3);c.select_font_face('Anton');c.set_font_size(max(4,h*1.05));c.set_source_rgb(.15,.13,.22);c.move_to(0,0);c.show_text(m);c.restore();c.save();c.translate(a[0]+w*.70,(a[1]+b[1])/2+h*.3);c.select_font_face('Anton');c.set_font_size(max(4,h*1.05));c.set_source_rgb(.75,.10,.12);c.move_to(0,0);c.show_text('$$$');c.restore()
    f=ov(f,fn);return ruk(k,f,[((top[0]+sg*.36,top[1]-.05,top[2]-.02),sg*.3,-sg,.0013) for sg in(-1,1)],.35)
TH_=11.
def monetka(k,f):
    t=k.t
    if not 13.8<t<20.5: return f
    A_=T.de(t);B_=T.our('us')(t);u=ss(t,16.8,17.7);a=(A_[0]-.0+.62,A_[1]-.4,A_[2]);b=(B_[0]-.55,B_[1]-.4,B_[2]-.05);C=(mx(a[0],b[0],u),mx(a[1],b[1],u),mx(a[2],b[2],u)+.15*math.sin(math.pi*u));x,y,z,p=k.P(C)
    f=k.za(f,lambda w:ov(w,lambda c:(c.save(),c.translate(x,y),c.rotate(.12*s_(t*3)),c.rectangle(-.21*p,-.105*p,.42*p,.21*p),c.set_source_rgb(.52,.88,.50),c.fill_preserve(),c.set_source_rgb(.06,.22,.10),c.set_line_width(.016*p),c.stroke(),nadpis(c,'$1',0,.035*p,.13*p,(.08,.35,.14),(.8,1,.8),.03),c.restore())),z-.4)
    return ruk(k,f,[((C[0]+(-.16 if t<17.7 else .16),C[1]-.05,C[2]-.10),-.2 if t<17.7 else .2,-1 if t<17.7 else 1,.0013)],.3)
def salyut(k,f):                                                      # салют над улицей
    t=k.t
    if t<30.4: return f
    for j in range(16):
        a=30.5+j*.45;d=t-a
        if not 0<=d<1.5: continue
        r=np.random.default_rng(j+3);X,Y,Z=r.uniform(-9,9),r.uniform(16,34),r.uniform(9,17);x,y,z,p=k.P((X,Y,Z));cl=((1,.35,.55),(.4,.9,1),(1,.85,.3),(.6,1,.5),(.8,.5,1))[j%5]
        def fn(c):
            for i in range(26):
                an=i*.2417;q=1-math.exp(-d*3.2);R=(4.8+1.1*(i%2))*p*q;X2,Y2=x+R*math.cos(an),y+R*math.sin(an)+1.6*p*d*d*.5;c.move_to(x+R*.72*math.cos(an),y+R*.72*math.sin(an)+1.6*p*d*d*.3);c.line_to(X2,Y2);c.set_source_rgba(*cl,max(0,1-d/1.4));c.set_line_width(max(3,.20*p));c.set_line_cap(1);c.stroke()
        if z>1: f=k.za(f,lambda w:ov(w,fn),z,.6);f=glow(f,x,y,p*2.2,tuple(int(255*q) for q in cl),.5*math.exp(-d*5))
    return f
def do(k,f): f=salyut(k,f);return S4.dozhd3(k,f,True,m=.5)
def posle(k,f):
    t=k.t;f=kv(k,f);f=schet(k,f);f=monetka(k,f)
    if t<1.4: f=isk(k,f,(.4,-2.,1.2),math.floor(t*2)/2,30,1.6,cols=((1,.85,.3),(.5,1,.6),(1,.5,.8)))
    if t>T.TH+.5: 
        A_=T.de(t);f=ruk(k,f,[((A_[0]+sg*.62,A_[1]-.25,A_[2]-.05+.05*s_(t*6)),sg*.6,sg,.0014) for sg in(-1,1)],.4)
    return S4.dozhd3(k,f,False,m=.4)
G=dict(de=lambda t:A(CALM,U=.20,D=.19) if t<21.5 else A(WORRY,U=.23,D=.21,by=-.36,mw=.2,yaw=-.15,py=.25) if t<26 else A(LAUGH),us=lambda t:A(LAUGH) if t<1.2 or t>26.6 else A(WOW,cl=.05,py=.5) if 5.<t<13 else A(SUS,U=.2,D=.2,yaw=-.3,px=-.6) if 18.5<t<22.4 else A(WOW,cl=.06,yaw=-.2,px=-.5) if t>24.6 else HAR['us'](t),
 br=lambda t:A(LAUGH) if t<1.2 or t>26.6 else A(WORRY,U=.27,D=.25,by=-.32) if t<17 else A(WOW,cl=.05,yaw=-.2,px=-.5),au=lambda t:A(LAUGH) if t>26.6 else HAR['au'](t),mx=lambda t:A(SUS,U=.18,D=.18) if t<30 else A(HA),**{'in':lambda t:A(LAUGH) if t<1.2 or t>26.6 else A(SCARE,cl=.05,yaw=.2,px=.5)})
for i,e in enumerate(T.EX):
    n=e['n']
    if i<len(T.CR): e['g']=lambda t,i=i:A(LAUGH,yaw=.2*s_(t*2+i));e['ro']=lambda t,i=i:.18*s_(t*6.2+i)
    else: e['g']=G[n]
    if n in GN: e['post']=lambda c,X,Y,R:tsep(c,X,Y,R)
frame=risuj(do=do,posle=posle)
if __name__=='__main__': main(frame)
