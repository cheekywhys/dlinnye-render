# g8.py — платный проезд (перед мостом)
from gl5 import *
import g4 as G4
AT.clear();R=plan([('t1',[.9,121,.2,122,.3]),('t2',[.35,123,.5]),('t3',[.1,124,.25]),('t4',[.2,125,.4]),('t5',[.2,126,.6]),('t6',[.1,127,.3]),('t7',[.5,128,.5]),('t8',[.2,129,.6]),('t9',[.3,130,.7]),('t10',[.15,131,.35]),('t11',[.05,132,1.6])])
S_={n:(a,b) for n,a,b in R};KS=lambda z=1.,cx=960,cy=540:zf(M('kassa',1.12,1.0),z,cx,cy)
HAT['gb']=('kotelok',280,310,.90,-.70);OD['kotelok']=ldo('kotelok');OD['babochka']=ldo('babochka')
edut=G4.edut
def shl(f,op=0.,z=1.):                                               # шлагбаум: стойка и стрела
    def fn(c):
        c.rectangle(1286,560,34,190);fs(c,'#d9d6ee',8);c.save();c.translate(1300,585);c.rotate(1.35*op);c.rectangle(-660,-15,680,30);fs(c,'#ffffff',8);[(c.rectangle(-650+i*110,-11,55,22),c.set_source_rgb(*hx('#e8323a')),c.fill()) for i in range(6)];c.restore()
    return ov(f,fn)
def t1(t,a,b):
    u=t-a;q=ss(u,0,.8);f=shl(KS(1.02));us=tk(A(CALM,U=.18,by=-.26,bt=.08,mc=-.06,yaw=.2,px=.5,mw=.22),121,t,.02,.32);br=tk(A(SCARE,U=.29,D=.26,mw=.26,yaw=.2),122,t,.06,.46);return edut(f,t,(900,1420,390),mx(1250,1095,q),.86,GB_(us,br,A(WORRY,px=.6*s_(t*3))),0,.2)
GB_=G4.GB
def budka(f,t,g,x=1080,r=205,p=None,y=832):                                 # окошко кассы крупно
    def z_(c): rr(c,560,120,1040,980,30);fs(c,lin(0,120,0,1080,[(0,'#5ab0e0'),(1,'#1c4a72')]),14);rr(c,650,210,860,640,16);fs(c,lin(0,210,0,850,[(0,'#ffe2a8'),(1,'#d08a4a')]),12);nadpis(c,'TOLL  $2',1080,185,60,(.4,1,.5),(.04,.12,.08),.14);[(c.rectangle(690+i*170,240,130,70),fs(c,('#fff6dc','#ffd0d8','#d8ecff')[i%3],6)) for i in range(5)]
    f=ov(f,z_);f=B(f,'gb',g,t,x,y,r,rot=.012*s_(t*1.6),S=ST(t,.3),rim=(255,240,200),rk=.6)
    return ov(f,lambda c:(rr(c,600,820,960,90,18),fs(c,lin(0,820,0,910,[(0,'#ffffff'),(1,'#b8bcd0')]),12)))
GBF=A(CALM,U=.16,D=.17,by=-.36,bt=-.02,mc=-.05,mw=.17,lid=0)
def fk(t): return razmyt(KS(1.6,1150,560),4)
def t2(t,a,b): return budka(fk(t),t,blink(tk(GBF,123,t,.0,.22),t,.2))
def t3(t,a,b): f=razmyt(KS(1.5,900,600),4);f=B(f,'in',tk(A(SCARE,U=.24,D=.22,yaw=.30,px=.6,mw=.26),124,t,.05,.42),t,700,1070,290,rot=.03*s_(t*17),S=ST(t,1.2),**RAU_);q=ss(t,a,a+.25);f=ov(f,on(T(mx(1000,1360,q),620,1.0,.10+.05*s_(t*13)),lambda c:(bill(c,0,0,2.0,0,.95),nadpis(c,'100',0,26,72,(.1,.5,.22),(.85,1,.8),.10))));return comp(f,put(np.zeros((H,W,4),np.float32),KU,mx(860,1200,q),690,1.15,.2),.4,8)
RAU_=dict(rim=(255,150,170),rk=.9)
def stopka(c,x,n):                                                   # стопки монет
    for i in range(n): c.save();c.translate(x+3*math.sin(i*2.1),808-i*9);c.scale(1,.34);c.new_path();c.arc(0,0,42,0,7);c.restore();fs(c,lin(x-42,0,x+42,0,[(0,'#fff0a8'),(.5,'#ffc93a'),(1,'#b87412')]),5)
def t4(t,a,b): f=budka(fk(t),t,tk(A(GBF,by=-.24,bt=.12,mc=-.10),125,t,.0,.24));return ov(f,on(T(1460,760,.75,-.1),lambda c:bill(c,0,0,1.6,0,.9)))
def schitaet(f,t,n):
    f=ov(f,lambda c:[stopka(c,690+i*96,min(10,max(0,n-i*10))) for i in range(10) if n>i*10]);x=690+min(9,(n//10))*96;y=790-(n%10)*9;return comp(f,put(np.zeros((H,W,4),np.float32),KU,x+30,y-50-30*abs(s_(t*6)),.9,.4),.35,6)
def t5(t,a,b): n=1+int(min(3,max(0,(t-AT[126])/DL[126]*4)));return schitaet(budka(fk(t),t,tk(A(GBF,py=.6),126,t,.0,.22)),t,n)
def t6(t,a,b): f=razmyt(KS(1.4,1100,640),4);f=cop(f,t,480,760,.55,wob=0);f=cop(f,t+.2,1480,770,.58,wob=0);f=B(f,'br',tk(A(SCARE,U=.31,D=.29,mw=.28,yaw=-.2,px=-.4),127,t,.08,.48),t,960,1080,300,rot=.04*s_(t*19),S=ST(t,1.6),**RAU_);return shlyapa(f,960,1080-1.72*300,300/280,.05+.05*s_(t*19))
def ocher(f,t,x0):                                                   # ровная очередь полиции
    for i in range(6): k=.95-.13*i;f=f
    return f
def t7(t,a,b):
    u=t-a;f=KS(1.04)
    for i in range(4,-1,-1): k=.30+.17*(4-i)*.55;f=cop(f,t+i*.13,1330+0*i-(4-i)*-60,650+(4-i)*52,k,wob=0)
    T_=T(620,1110,1.55,0);f=gl_chief(f,t,T_,tk(A(CALM,U=.16,D=.15,by=-.28,mc=.02,mw=.18,yaw=.15,px=.2),128,t,.02,.28));return f
def gl_chief(f,t,T_,g): return g1.chief(f,t,T_,g)
def t8(t,a,b): f=razmyt(KS(1.5,900,600),4);return B(f,'us',tk(A(SMI,U=.22,D=.15,by=-.44,bt=-.12,yaw=-.15,px=-.3,mw=.24,mc=.14),129,t,.01,.28),t,960,1080,315,rot=.02*s_(t*1.7),S=ST(t,.5),**RAU_)
def t9(t,a,b): n=97 if t<AT[130]+DL[130]*.3 else 98;f=schitaet(budka(fk(t),t,tk(A(GBF if t<AT[130]+DL[130]*.5 else SMI,U=.17,py=.4*(t<AT[130]+DL[130]*.5),mw=.2),130,t,.0,.24),y=770),t,n);return f
def t10(t,a,b): f=budka(fk(t),t,A(SMI,U=.17,mw=.2,yaw=-.3,px=-.6),y=770);f=ov(f,lambda c:[stopka(c,690+i*96,10) for i in range(10)]);f=B(f,'de',tk(A(CALM,U=.17,D=.14,by=-.32,mc=.08,mw=.2,yaw=.3,px=.6),131,t,.02,.30),t,330,1080,235,S=ST(t,.3),**RAU_);f=ov(f,lambda c:[(c.new_path(),c.arc(x,700+6*s_(t*4),36,0,7),fs(c,'#ffc93a',7),nadpis(c,'1',x,716+6*s_(t*4),44,(.55,.3,.02),(1,.9,.5),.06)) for x in(610,690)]);return comp(f,put(np.zeros((H,W,4),np.float32),KU,650,770,.9,.2),.35,6)
def t11(t,a,b):
    u=t-a;f=shl(KS(1.02),ss(u,.0,.35));us=tk(A(HA,by=-.30,bt=.1,mw=.32),132,t,.08,.48);q=ss(u,.5,b-a);f=edut(f,t,(900+60*q,1420+300*q,390-300*q),1095+520*q**2,.86+.7*q**2,GB_(us,A(SCARE),A(SCARE,cl=.3)),0,1.);return linii(f,t,960,520,30,.28*ss(u,.4,.8))
F={k:globals()[k] for k in S_};T2=R[-1][2]
hudf=lambda t:(4,-9,3400588-(100 if t>AT[124] else 0)+98*(t>end(130)),np.interp(t,[0,T2],[7082000,7598000]))
frame=kadr(R,F,hudf)
if __name__=='__main__':
    if len(ARZ)<3: print([(n,round(a,2),round(b,2)) for n,a,b in R])
    glav(frame,T2,0.)
