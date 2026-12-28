# g6.py — танцевальный конкурс (между больницей и болотом)
from gl5 import *
R=plan([('c1',[1.0,103,.3,104,.25,105,.3]),('c2',[.25,106,.2,107,.15,108,.6]),('d1',[2.3]),('d2',[2.2]),('d3',[2.2]),('d4',[.5,109,1.4]),('d5',[.2,110,2.6]),('s1',[.7,111,.4]),('c3',[.15,112,.2]),('c4',[.2,113,.35]),('s2',[.3,114,.7]),('c5',[.05,115,.25,116,.15]),('dy',[2.0])])
S_={n:(a,b) for n,a,b in R};BPM=128/60.
bit=lambda t:abs(s_(math.pi*t*BPM))
def KL_(t,z=1.,cx=960,cy=540,li=1.):                                  # клуб мигает в такт, лучи крутятся
    f=M('klub',1.2,1.);b=1-abs((t*BPM)%1-.0);col=((1.1,.8,1.0),(.8,1.0,1.15),(1.1,1.0,.75),(.95,.8,1.2))[int(t*BPM)%4];f=zf(f,z,cx,cy)*np.array(col,np.float32)*(li*(.82+.30*b**2))
    def lu(c):
        for i in range(6): a=1.57+.75*s_(t*(.8+.13*i)+i*1.1);x=960+(i-2.5)*60;cl=((1,.2,.6),(.2,.8,1),(1,.8,.2),(.6,.3,1),(.2,1,.5),(1,.4,.2))[i];n=(-math.sin(a),math.cos(a));L=1500;g=cairo.LinearGradient(x,120,x+L*math.cos(a),120+L*math.sin(a));g.add_color_stop_rgba(0,*cl,.42);g.add_color_stop_rgba(1,*cl,0);poly(c,[(x-n[0]*8,120-n[1]*8),(x+n[0]*8,120+n[1]*8),(x+L*math.cos(a)+n[0]*120,120+L*math.sin(a)+n[1]*120),(x+L*math.cos(a)-n[0]*120,120+L*math.sin(a)-n[1]*120)]);c.set_source(g);c.fill()
    f=gl(f,lu,10,1.);R_=np.random.default_rng(3).uniform(0,1,(40,3))
    return gl(f,lambda c:[(c.new_path(),c.save(),c.translate((q[0]*W+t*70)%W,q[1]*H*.8),c.scale(1,.7),c.arc(0,0,9+8*q[2],0,7),c.restore(),c.set_source_rgba(1,1,1,.5),c.fill()) for q in R_],5,.5)
RK_=dict(rim=(255,90,220),rk=.9)
RK2=dict(rim=(90,200,255),rk=.9)
def konf(f,t,n=50):
    R_=np.random.default_rng(23).uniform(0,1,(n,5));C_=('#ff5f9c','#ffd23a','#3fb8ff','#7aff8a','#a85ad8')
    return ov(f,lambda c:[(c.save(),c.translate(q[0]*W+40*s_(t*2+q[1]*9),((q[1]+t*(.15+.2*q[2]))%1)*(H+60)-30),c.rotate(t*4*q[3]+q[4]*6),c.scale(1,abs(s_(t*5+q[4]*9))+.1),c.rectangle(-12,-7,24,14),c.set_source_rgb(*hx(C_[i%5])),c.fill(),c.restore()) for i,q in enumerate(R_)])
def ryd4(f,t,g,X=(430,780,1130,1480),y=975,r=155,st=0.):
    for n,x in zip(('au','in','br','us'),X): f=shad(f,[(x,y,r,r*.17,.6)]);f=B(f,n,g[n],t,x,y,r*(1.05 if n=='us' else 1),rot=.02*s_(t*2+x)+st*.12*s_(math.pi*t*BPM+x),h=(6+40*st)*bit(t+x*.001),S=ST(t+x,.7+st),**(RK2 if n in('au','in') else RK_))
    return f
def c1(t,a,b):
    u=t-a;f=KL_(t,mx(1.12,1.0,ss(u,0,2.5)),960,560);T_=lambda n:t>AT[n]-.1;us=tk(A(HA,yaw=-.15,mw=.30),104,t,.03,.38);br=tk(A(WORRY,U=.26,D=.23,px=.7*s_(t*2.6),mw=.18) if t<AT[105] else A(WORRY,yaw=-.1),105,t,.01,.28);g=dict(us=us,br=br,au=A(SMI,py=-.4));g['in']=tk(A(CALM,U=.19,by=-.40,yaw=.3,px=.6,mw=.2),103,t,.0,.26);return ryd4(f,t,g)
def c2(t,a,b):
    f=KL_(t,1.35,960,620);x0=mx(0,-90,ss(t,AT[108]-.1,AT[108]+.1));us=tk(A(HA,U=.24,D=.21,yaw=-.2,mw=.32),108,t,.05,.44) if t>end(107)-.1 else A(CALM,yaw=-.2,px=-.5);g_=tk(A(GRIN,yaw=-.3,px=-.6,mw=.24),107,t,.02,.32);f=B(f,'us',us,t,1500,1030,235,rot=.02*s_(t*3),S=ST(t,.7),**RK_);f=B(f,'au',tk(A(SMI,yaw=.3,px=.6),106,t,.02,.34),t,420,1030,230,S=ST(t,.7),**RK2);return B(f,'in',g_ if t<end(107)+.1 else A(GRIN,yaw=.3,px=.7),t,960,1030,225,rot=.02*s_(t*3),S=ST(t,.7),**RK2)
def tan(f,n,g,t,x,y,r,rot=0,h=0,sq=0,hands=(),**k): return B(shad(f,[(x,y,r*(1-.3*min(1,h/300)),r*.17,.6)]),n,g,t,x,y,r,rot=rot,h=h,sq=sq,S=ST(t,2.),hands=hands,**k)
def d1(t,a,b):                                                      # США: робот
    u=t-a;p=int(t*BPM*2);q=min(1,((t*BPM*2)%1)*5);an=lambda i:((i*7)%5-2)*.14;r_=mx(an(p-1),an(p),q);f=KL_(t,1.15,960,580);hy=lambda i,s:((i*3+s)%4-1.5)*.35;f=tan(f,'us',A(CALM,U=.20,D=.16,by=-.26,yaw=r_*2,px=r_*3,mc=.06),t,960+r_*300,1010,300,rot=r_,hands=((-1.0,mx(hy(p-1,0),hy(p,0),q),.2,1.,1),(1.0,mx(hy(p-1,2),hy(p,2),q),-.2,1.,-1)),**RK_);return konf(f,t,16)
def d2(t,a,b):                                                      # Индия: танец с плавными руками
    f=KL_(t,1.15,960,580);w=math.pi*t*BPM;f=tan(f,'in',A(GRIN,yaw=.5*s_(w),px=.7*s_(w),by=-.46),t,960+130*s_(w*.5),1010,280,rot=.16*s_(w),h=70*abs(s_(w)),hands=((-.80,-.55+.35*s_(w),.6+.4*s_(w),1.,1),(.80,-.55-.35*s_(w),-.6+.4*s_(w),1.,-1)),**RK2)
    for sg in(-1,1): f=B(f,'eg' if 0 else 'jp' if sg<0 else 'nz',A(LAUGH),t,960+sg*640,1000,120,h=60*abs(s_(w+1)),rot=.1*s_(w),S=ST(t,1.),**RK_)
    return konf(f,t,20)
HAT.pop('jp',None)
def d3(t,a,b):                                                      # Австралия крутится волчком
    u=t-a;f=KL_(t,1.15,960,580);q=ss(u,.2,.6);f=tan(f,'au',A(LAUGH,yaw=.0),t,960,1010-20*q,290,rot=(mx(0,1,q)*u*11)%6.2832,h=90*q*abs(s_(u*5)),**RK2);return konf(f,t,22)
def samba(f,t,x,y,r,g,k=1.):
    w=2*math.pi*t*BPM;f=tan(f,'br',g,t,x+70*k*s_(w*.5),y,r,rot=.24*k*s_(w),h=120*k*abs(s_(w*.5)),sq=.16*k*max(0,-math.cos(w)),hands=((-.95,-.6+.4*s_(w),.5+.5*s_(w*2),1.,1),(.95,-.6-.4*s_(w),-.5+.5*s_(w*2),1.,-1)),**RK_)
    return f
def ogon_(f,t,k=1.):                                                 # фонтаны искр по бокам сцены
    R_=np.random.default_rng(int(t*30));L=[(sg,R_.uniform(-.5,.5),R_.uniform(.3,1.)) for sg in(-1,1) for _ in range(34)]
    fn=lambda c:[(c.move_to(960+sg*760+v*260*q,980-q*q*0-820*q*(1-.35*q)),c.line_to(960+sg*760+v*290*q,955-820*q*(1-.35*q)),c.set_source_rgba(1,.75+.25*q,.3,k*(1-.6*q)),c.set_line_width(7),c.stroke()) for sg,v,q in L]
    return gl(ov(f,fn),fn,20,1.2)
def d4(t,a,b): u=t-a;f=KL_(t,1.12+.06*ss(u,0,2),960,580);f=samba(f,t,960,1020,285,tk(A(SCARE if u<.5 else GRIN,U=.27,D=.22,mw=.32),109,t,.06,.44),ss(u,.1,.5));return konf(linii(ogon_(f,t),t,960,560,24,.25),t,40)
def d5(t,a,b):
    f=KL_(t,1.0);w=2*math.pi*t*BPM
    for i,(n,x) in enumerate((('jp',160),('fr',330),('it',1590),('nz',1760),('eg',1420),('ru',500))): f=B(f,n,A(LAUGH if i%2 else GRIN,yaw=(960-x)/2400.),t,x,880,92,h=60*abs(s_(w*.5+i)),S=ST(t+i,1.),**RK_)
    f=B(f,'us',A(WIDE,yaw=.35,px=.7),t,560,1040,165,S=ST(t,.6),**RK_);f=B(f,'au',tk(A(LAUGH,yaw=-.3,mw=.3),110,t,.06,.44),t,1370,1040,165,h=40*bit(t),S=ST(t,1.5),hands=((-.95,-.6,.4,.9,1),(.95,-.6,-.4,.9,-1)),**RK2);f=samba(f,t,960,960,190,A(LAUGH));return konf(ogon_(f,t),t,60)
def sud(f,t,g,n,card,x=960):                                        # судейский стол
    f=B(f,'de',g,t,x,770,215,rot=.015*s_(t*2.4),S=ST(t,.3),**RK2);f=ov(f,lambda c:(rr(c,300,745,1320,360,24),fs(c,lin(0,745,0,1080,[(0,'#5a2a8a'),(1,'#1a0a34')]),14),nadpis(c,'JUDGE',960,960,150,(1,.85,.25),(.1,.03,.2),.12),[(c.new_path(),c.arc(350+i*76,790,10,0,7),c.set_source_rgb(*((1,.9,.4) if (i+int(t*6))%2 else (.6,.3,.2))),c.fill()) for i in range(17)]));q=ss(t,card,card+.2)
    if q>0: Y=mx(1000,520,q);f=ov(f,on(T(1420,Y,1.15,.08+.03*s_(t*4)),lambda c:(rr(c,-12,80,24,300,8),fs(c,'#e8dcc8',7),rr(c,-150,-105,300,210,24),fs(c,'#ffffff',11),nadpis(c,n,0,56,150,(.92,.12,.28),(1,1,1),.04))));f=comp(f,put(np.zeros((H,W,4),np.float32),KU,1420,Y+230,1.1,0),.4,8)
    return f
DE_=A(CALM,U=.155,D=.15,by=-.25,bt=.05,mc=-.04,mw=.18)
def s1(t,a,b): u=t-a;f=KL_(t,1.4,960,500,.8);return cam(sud(f,t,blink(tk(DE_,111,t,.02,.30),t,.3),'8.9',AT[111]+DL[111]*.25),mx(1,1.07,ss(u,0,3)),960,560)
def c3(t,a,b): f=razmyt(KL_(t,1.4,900,600,.8),3);return B(f,'us',tk(A(SCARE,U=.29,D=.26,mw=.24),112,t,.06,.46),t,960,1080,320,rot=.03*s_(t*17),S=ST(t,1.),**RK_)
def c4(t,a,b): f=razmyt(KL_(t,1.4,1000,600,.8),3);return B(f,'br',tk(A(WORRY,U=.27,D=.24,by=-.46,px=0,py=-.3,mw=.17),113,t,.0,.24),t,960,1080,310,rot=.03*s_(t*2),S=ST(t,.6),**RK_)
def s2(t,a,b): return sud(KL_(t,1.4,960,500,.8),t,tk(A(DE_,U=.14),114,t,.02,.28),'2nd',a+.1)
def c5(t,a,b):
    f=razmyt(KL_(t,1.4,960,600,.8),3);s=ss(t,AT[116]-.15,AT[116]+.05);z=mx(1,1.1,ss(t,a,a+.2))
    if s<1: f=B(f,'br',tk(A(SCARE,U=.27,D=.26,by=-.24,bt=.2,mw=.30),115,t,.09,.52),t,960-1100*s,1090,320*z,rot=.03*s_(t*31),S=ST(t,1.2),**RK_)
    if s>0: f=B(f,'in',tk(A(SCARE,by=-.30,bt=.12,mw=.26,yaw=.1),116,t,.07,.46),t,960+1100*(1-s),1080,300,rot=.04*s_(t*15),S=ST(t,1.2),**RK2)
    return f
def dy(t,a,b):                                                      # дым-машина: банда тихо уезжает, Германия машет веером
    u=t-a;f=KL_(t,1.05,960,540,.9);k=ss(u,0,.5)
    for i,(n,x) in enumerate((('au',500),('in',780),('br',1060),('us',1340))): X=x+ss(u,.5,1.7)*1500;f=B(f,n,A(WORRY if n!='us' else HA,yaw=.35,px=.7),t,X,960,130,h=24*abs(s_(t*14+i)),S=ST(t,1.),**RK_)
    def d_(c):
        for i in range(34): q=PES[i];x=((q[0]*1.3+t*.06*(q[1]-.3))%1.2-.1)*W;y=H-520*q[2]*k+60*s_(t*.8+i);r=(170+190*q[3])*k;g=cairo.RadialGradient(x,y,0,x,y,max(1,r));cl=(1,.75,.92) if i%2 else (.75,.9,1);g.add_color_stop_rgba(0,*cl,.62);g.add_color_stop_rgba(1,*cl,0);c.new_path();c.arc(x,y,max(1,r),0,7);c.set_source(g);c.fill()
    f=ov(f,d_);q=ss(u,.9,1.3);return B(f,'de',A(WIDE,U=.21,cl=.04,mw=.14,yaw=.35*s_(t*4),px=.7*s_(t*4)),t,330,mx(1500,1050,q),200,rot=.02*s_(t*3),S=ST(t,.4),**RK2) if q>0 else f
PES=np.random.default_rng(31).uniform(0,1,(60,5))
F={k:globals()[k] for k in S_};T2=R[-1][2]
hudf=lambda t:(2,-9,4431588,np.interp(t,[0,T2],[622000,640000]))
frame=kadr(R,F,hudf)
if __name__=='__main__':
    if len(ARZ)<3: print([(n,round(a,2),round(b,2)) for n,a,b in R])
    glav(frame,T2,0.)
