# dvig.py — движок погони: описание сцены → движение (без Блендера). В s_X_t.py: from dvig import *; make(globals(),KON=…,…)
from ct import *
import bisect
GAB=dict(jip=dict(us=(.40,-.24,1.64,.40),br=(-.02,1.45,2.62,.40),au=(-1.12,.35,1.35,.37),**{'in':(-.40,-.22,1.58,.31)}),
 avto=MEST0,
 skor=dict(us=(.52,-1.35,1.62,.42),au=(-.15,1.6,2.78,.40),br=(.62,.2,2.80,.38),**{'in':(-.52,-1.32,1.55,.33)}),
 limo=dict(us=(.50,-1.35,1.30,.40),au=(-.48,1.75,1.42,.38),br=(.10,.55,1.36,.38),**{'in':(-.50,-1.30,1.22,.32)}),
 kater=dict(us=(.48,-.35,1.35,.42),br=(-.50,-.32,1.33,.40),au=(-.35,1.35,1.72,.42),**{'in':(.12,.62,1.42,.33)}),
 tank=dict(us=(.62,.30,2.62,.44),br=(-.76,-.20,2.52,.40),au=(-.08,1.25,3.02,.42),**{'in':(-.06,-.78,2.38,.33)}),
 kat=dict(us=(0.,.55,1.26,.42),br=(1.35,.65,1.22,.38),au=(-1.40,1.05,1.26,.40),**{'in':(-.05,1.75,1.18,.32)}),
 lift=dict(us=(1.02,.10,.50,.44),br=(-.18,-.55,.46,.40),au=(-1.0,.25,.50,.44),**{'in':(.32,-.95,.40,.33)}),
 plane=dict(us=(-.42,.55,1.30,.38),br=(.42,.60,1.26,.36),au=(0,-.55,1.42,.42),**{'in':(0.,1.55,1.24,.31)}))
RAZ=dict(jip=1.,avto=.92,skor=1.12,limo=1.05,kater=1.05,tank=1.35,kat=1.05,plane=1.1,lift=.92)
def KEYL_(t,L):                                                       # гладкая ломаная [(t,v)]
    return KEY(t,L) if len(L)>1 else L[0][1:]
def slots(L,a,b,n0):                                                  # раздать номера так, чтобы живущие вместе не совпали
    F=[];o=[]
    for q in L:
        for i,e in enumerate(F):
            if e<a(q)-.05: F[i]=b(q);o.append(i);break
        else: F.append(b(q));o.append(len(F)-1)
    return o,len(F)
def make(g,KON,V=17.,X=None,kach=1.5,karta=('centr',-1,6),geroj='jip',VR=(),VZ=(),ST=(),KAM=(),VYS=None,PR=(),TR=(),DUK=None,VST=True,OG=((0,99),),Y0=30.,MJ=None,mir=None,shake=1.,kach_w=1.25,JUMP=None,**dop):
    """VR — враги: dict(v,x,g,a,b,sm): вид, полоса, дистанция сзади(+)/спереди(−), появился, подбит, чем кончил
       VZ — взрывы [(t,dx,dy,R)] относительно героя; ST — стоящее на дороге: dict(v,x,dy,a,t,sm) t — миг наезда, sm: kuv|razdav|net
       KAM — [(t0,ключи|('имя',…))]; PR — прыжки [(t0,длит,h)]; TR — толчки [(t,сила)]"""
    Vl=[(0,V),(KON,V)] if not isinstance(V,(list,tuple)) else list(V);tt=np.arange(-2,KON+3,1/120.);vv=np.array([KEY(max(0,min(KON,t)),[(a,b) for a,b in Vl])[0] if len(Vl)>1 else Vl[0][1] for t in tt]);yy=Y0-np.concatenate([[0],np.cumsum((vv[1:]+vv[:-1])/240)]);yy+=Y0-np.interp(0,tt,yy)
    Yh=lambda t:float(np.interp(t,tt,yy));VH=lambda t:float(np.interp(t,tt,vv))
    Xk=X if X else [(0,0),(KON,0)];hx=lambda t:KEY(t,Xk)[0]+kach*S_(t*kach_w)
    def hero(t):
        d=.02;vx=(hx(t+d)-hx(t-d))/(2*d);v=max(4,VH(t));z=.02*S_(t*31)*min(1,v/12);p=.014*S_(t*23)*min(1,v/12);r=.022*S_(t*17)*min(1,v/12)-.04*max(-1,min(1,vx/3))
        for a,D,h in PR:
            u=(t-a)/D
            if 0<u<1: z+=4*h*u*(1-u);p+=-.22*(1-2*u)*min(1.5,h)
            if 0<=t-a-D<.8: e=t-a-D;z-=.10*math.exp(-e*7)*S_(e*18);p+=.05*math.exp(-e*5)*S_(e*16)
        for a,k_ in TR:
            if 0<=t-a<1: e=t-a;z+=.10*k_*abs(S_(e*13))*math.exp(-e*4);p+=.05*k_*math.exp(-e*4)*S_(e*17);r+=.04*k_*math.exp(-e*4)*S_(e*14)
        return hx(t),Yh(t),z+(VYS(t) if VYS else 0),max(-.5,min(.5,vx/v*1.3)),p+(dop['TANG'](t) if 'TANG' in dop else 0),r+(dop['KREN'](t) if 'KREN' in dop else 0)
    M=dict(GAB.get(geroj,GAB['avto']),**(MJ or {}));DK=DUK or {}
    def duck(n,t): return max([ss(t,a,a+.15)*(1-ss(t,b,b+.2)) for a,b in DK.get(n,())]+[0])
    def mesto(n,t):
        x,y,z,r=M[n];q=.05*abs(S_(t*9+x*3))
        if 'BASH' in dop: a_=dop['BASH'](t);x,y=x*math.cos(a_)-(y-.2)*math.sin(a_),.2+x*math.sin(a_)+(y-.2)*math.cos(a_)
        P=lok((x,y,z+q-.36*duck(n,t)),hero(t))
        if JUMP and n in JUMP: P=JUMP[n](t,P)
        return P,r
    VR=[dict(dict(v='police',sm='kuv',x=0,g=10,a=-1,b=99,V=None,wz=1.),**q) for q in VR];sl,ns=slots(VR,lambda q:q['a'],lambda q:min(KON+1,q['b']+2.4),0)
    for q,i in zip(VR,sl): q['s']='k%d'%i
    def vr(i,t):
        q=VR[i];a,b=q['a'],q['b'];ya=q.get('yaw',0.);vz_=(VYS(t if t<b else b) if VYS and q.get('rel') else 0)
        if t<a or t>b+(2.4 if q['sm']!='uhod' else 1.8): return None
        x,gg=q['x'],q['g'];far=34 if gg>0 else -60;zz=q.get('z',0)
        def f(t): 
            w=ss(t,a,a+1.5) if a>0 else 1;G_=mx(far,gg,w)+.6*S_(t*1.1+i)
            if q['sm']=='uhod' and t>b: G_+=(t-b)**2*14
            xx=x+.35*S_(t*1.5+i)
            if 'X' in q: xx+=KEY(t,q['X'])[0]
            if X and not q.get('rel') and max(abs(a_[1]) for a_ in X)>8: xx+=KEY(max(0,t-gg/18.),X)[0]
            return (xx,Yh(min(t,q.get('stoy',99)))+G_+(q['Yd'](t) if 'Yd' in q else 0),(VYS(t) if VYS and q.get('rel') else 0)+zz+.012*S_(t*29+i)+(.25*S_(t*1.7+i) if zz else 0),q.get('yaw',0.)+(.12*S_(t*.9+i) if zz else 0),.01*S_(t*21)-(.12 if zz else 0),.012*S_(t*19+i)+(.06*S_(t*1.3) if zz else 0))
        if t<b or q['sm']=='uhod': return f(t)
        if q['sm']=='sedn': return None
        d=t-b;v=VH(b);P=f(b)
        if q['sm']=='pad':                                            # вертолёт падает, крутясь
            return (P[0]+d*2*(-1)**i,P[1]-v*.6*d,max(q.get('dno',.4),P[2]+1.5*d-7*d*d),d*7,-.3*min(1,d),.4*S_(d*6))
        return kuv(d,P,((-1)**i*2.2,-v*.55),0,(-1)**i*1.1*q['wz'],(9,7.5,10,8.5,11,8,9.5)[i%7],polov=(3,2,3,4,3,2,3)[i%7],tr_=.8)
    ST=[dict(dict(v='t0',x=0,dy=0,a=0,t=1,sm='kuv',vz=9,vx=0,z=0),**q) for q in ST]
    def st(i,t):
        q=ST[i];tb=q['t'];Y=Yh(tb)+q['dy']-(0 if q['dy'] else 2.6);P=(q['x'],Y,q['z'],q['a'])
        if abs(Yh(t)-Y)>150: return None
        if t<tb or q['sm']=='net': return P
        d=t-tb
        if q['sm']=='sboy': return None
        if q['sm']=='razdav': k=1-.72*ss(d,0,.16);return Tr(*P[:3])@Rz(P[3])@np.diag([1.10,1.06,k,1.])
        return kuv(d,P,(q['vx'] or (3. if i%2 else -3.),-VH(tb)*.7),0,1.2*(-1)**i,q['vz'],polov=2+i%3) if d<3 else None
    tr_n=4 if VST else 0
    def vst(i,t):                                                     # встречные: бегут по кругу, пока героя не проедут
        v=(11,13,10,12)[i];per=170.;Y=Yh(t);p=(i*47.+v*t-(Y-Yh(0))*1.)%per;return (-4.9 if i!=3 else -5.0,Y-120+p,0,math.pi)
    def akt(t):
        o={'k%d'%i:None for i in range(ns)}
        for i,q in enumerate(VR):
            P=vr(i,t)
            if P is not None: o[q['s']]=P
        for i in range(len(ST)): o['s%d'%i]=st(i,t)
        for i in range(tr_n): o['v%d'%i]=vst(i,t)
        if 'AKT' in dop: o.update(dop['AKT'](t))
        return o
    ek=dop.get('EKIP',('us','br','in','au'))
    EX=dop.get('EX',())
    def shary(t):
        o={n:mesto(n,t) for n in ek if not(n in dop.get('NET',{}) and dop['NET'][n](t))}
        for j,e in enumerate(EX):
            P=e['P'](t)
            if P is not None: o['%s_%d'%(e['n'],j)]=(P,e.get('r',.42))
        return o
    VZ_=[(t0,(hero(t0)[0]+dx,Yh(t0)+dy,1.2 if len(q)<2 else q[1]),R) for t0,dx,dy,R,*q in VZ];BV=[(q['b'],i) for i,q in enumerate(VR) if q['b']<KON and q['sm'] in('kuv','pad')]
    def cen(i): P=P2M(vr(i,VR[i]['b']-.001));return tuple(P[:3,3]+np.array([0,-1,1.4]))
    VSP=sorted([(b,cen(i),.55) for b,i in BV]+[(a,P,.16*R) for a,P,R in VZ_])
    k_=RAZ.get(geroj,1.)
    def pres(a,b,q):
        n=q[0];w=dict(zip(q[1::2],q[2::2])) if len(q)>1 else {}
        sg=w.get('sg',1);z=w.get('z',0.);D=w.get('d',1.)*k_
        if n=='pered': K=[(a,-2.0*sg,-6.4*D,1.75+z,.3*sg,6,1.9,23),(b,-1.3*sg,-5.4*D,2.0+z,.1*sg,4,2.1,25)]
        elif n=='blizh': K=[(a,-.9*sg,-4.9*D,2.2+z,0,3,2.1+z*.7,26),(b,-.6*sg,-4.3*D,2.1+z,0,2.5,2.0+z*.7,28)]
        elif n=='nizko': K=[(a,2.9*sg,-5.0*D,.75,-.6*sg,7,2.2,21),(b,2.6*sg,-5.8*D,1.0,-.6*sg,8,2.2,22)]
        elif n=='bok': K=[(a,6.6*sg*D,-2.4,1.5+z,-.4*sg,1.4,1.45+z*.6,24),(b,6.2*sg*D,.6,1.55+z,-.4*sg,1.0,1.45+z*.6,25)]
        elif n=='zad': K=[(a,1.0*sg,7.6*D,3.3+z,-.2*sg,-10,1.3,24),(b,.6*sg,6.8*D,3.1+z,0,-12,1.4,25)]
        elif n=='dron': K=[(a,-5.5*sg,-9*D,8.5+z,.5*sg,5,.8,24),(b,-3.*sg,-8*D,6.5+z,.3*sg,5,1.,26)]
        elif n=='shir': K=[(a,3.4*sg,-9.5*D,2.6+z,-.5*sg,8,1.9,21),(b,2.4*sg,-8.6*D,2.4+z,-.4*sg,8,1.9,22)]
        elif n=='lico':
            x,y,zz,r=M[w['n']];l=w.get('l',40);K=[(a,x*.55-.5*sg,y-3.1,zz+r+.18,x*.92,y,zz+r*.92,l),(b,x*.6-.35*sg,y-2.85,zz+r+.14,x*.92,y,zz+r*.95,l+3)]
        elif n=='vrag':                                               # на врага i через плечо
            i=w['i'];gg=VR[i]['g'];xx=VR[i]['x'];K=[(a,xx*.5-1.2*sg,gg-6.2,1.7+z+VR[i].get('z',0),xx,gg,1.25+VR[i].get('z',0),30),(b,xx*.6-.9*sg,gg-5.2,1.6+z+VR[i].get('z',0),xx,gg,1.3+VR[i].get('z',0),33)]
        return K
    KS=[]
    for i,(a,q) in enumerate(KAM): b=KAM[i+1][0] if i+1<len(KAM) else KON;KS.append((a,q if callable(q) else pres(a,b,q) if isinstance(q[0],str) else q))
    CUT=[a for a,_ in KS]+[KON];shot=shot_(CUT);TRY=[(b,.07) for b,_ in BV]+[(a,.022*R) for a,_,R in VZ_]+[(a,.05*w) for a,w in TR]+[(q['t'],.05) for q in ST if q['sm']!='net']+[(a+D,.06*h) for a,D,h in PR]
    mir_=mir or (lambda f:f)
    def ogn(t): return any(a<t<b for a,b in OG)
    def kam(f):
        t=mir_(f);i=shot(f);Y=Yh(t);Xx=hx(t);dx,dy=tr(t,*TRY) if TRY else (0,0);r=.008*ogn(t)*shake;zh=(hero(t)[2]-(VYS(t) if VYS else 0))*.55+(VYS(t) if VYS else 0)
        if callable(KS[i][1]): a_,b_,l_=KS[i][1](t);return (a_[0]+dx,a_[1],a_[2]+dy),(b_[0]+dx,b_[1],b_[2]),l_
        q=KEY(t,KS[i][1])
        return (.7*Xx+q[0]+dx+r*S_(t*71),Y+q[1],q[2]+dy+zh+r*S_(t*83)),(.85*Xx+q[3],Y+q[4],q[5]+zh),q[6]
    sv=dop.get('svet',lambda t:(hx(t),Yh(t),.35 if geroj in('tank','skor') else 0))
    def zhiv(n,t): return any(q['s']==n and q['a']<=t<q['b']+.3 and q['v']=='police' for q in VR)
    dop.pop('svet',None)
    g.update(dict(VYS_=VYS or (lambda t:0.),KON=KON,CUT=CUT,shot=shot,mir=mir_,hero=hero,Yh=Yh,VH=VH,hx=hx,mesto=mesto,duck=duck,akt=akt,shary=shary,VSP=VSP,svet=sv,kam=kam,zhiv=zhiv,VR=VR,vr=vr,ST=ST,st=st,VZ=VZ_,BV=BV,cen=cen,ns=ns,tr_n=tr_n,karta=karta,geroj=geroj,ogn=ogn,OG=OG,PR=PR,TR=TR,EKIP=ek,rul=lambda t:-.3*(hx(t+.05)-hx(t-.05))*2))
    g.update(dop)
