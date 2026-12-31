# verb.py — верблюд: лепка полем расстояний, скелет, веса, шерсть. python3.12 verb.py → verb.npz. x — вперёд, z — вверх
import numpy as np
try: from skimage import measure
except ImportError: measure=None
A=np.array
# кости: имя, родитель, начало, конец
KOST=[('tors',None,(-.60,0,1.62),(.55,0,1.58)),('shea1','tors',(.72,0,1.50),(1.22,0,1.42)),('shea2','shea1',(1.22,0,1.42),(1.52,0,1.92)),('shea3','shea2',(1.52,0,1.92),(1.60,0,2.42)),('golova','shea3',(1.60,0,2.52),(2.22,0,2.44)),('chel','golova',(1.72,0,2.38),(2.12,0,2.25)),('hvost1','tors',(-1.00,0,1.72),(-1.17,0,1.30)),('hvost2','hvost1',(-1.17,0,1.30),(-1.18,0,.86))]
for s,q in((1,'L'),(-1,'P')):
    KOST+=[('uho'+q,'golova',(1.55,s*.16,2.70),(1.46,s*.30,2.84)),
     ('pp1'+q,'tors',(.52,s*.27,1.45),(.56,s*.27,.84)),('pp2'+q,'pp1'+q,(.56,s*.27,.84),(.54,s*.27,.22)),('pp3'+q,'pp2'+q,(.54,s*.27,.22),(.62,s*.27,.07)),
     ('zz1'+q,'tors',(-.62,s*.27,1.52),(-.50,s*.28,1.02)),('zz2'+q,'zz1'+q,(-.50,s*.28,1.02),(-.76,s*.27,.66)),('zz3'+q,'zz2'+q,(-.76,s*.27,.66),(-.68,s*.27,.20)),('zz4'+q,'zz3'+q,(-.68,s*.27,.20),(-.60,s*.27,.07))]
IM=[k[0] for k in KOST]
def kaps(P,a,b,r0,r1,sy=1.):
    a,b=A(a,float),A(b,float);Q=P.copy();ba=b-a;pa=Q-a
    h=np.clip((pa@ba)/(ba@ba),0,1);d=pa-h[:,None]*ba;d[:,1]/=sy;return np.linalg.norm(d,axis=1)-(r0+(r1-r0)*h)
def ell(P,c,r): r=A(r,float);q=(P-A(c,float))/r;k=np.linalg.norm(q,axis=1);g=np.linalg.norm(q/r,axis=1)+1e-9;return k*(k-1)/g
def sm(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def vych(a,b,k): h=np.clip(.5-.5*(a+b)/k,0,1);return a*(1-h)-b*h+k*h*(1-h)
def telo(P):
    d=ell(P,(-.02,0,1.58),(.92,.43,.44));d=sm(d,ell(P,(.52,0,1.50),(.42,.38,.50)),.14);d=sm(d,ell(P,(-.62,0,1.62),(.42,.37,.40)),.14)
    d=sm(d,ell(P,(-.08,0,1.98),(.46,.25,.26)),.16);d=sm(d,ell(P,(-.10,0,2.22),(.25,.17,.24)),.16)                    # горб
    d=sm(d,kaps(P,(.66,0,1.50),(1.20,0,1.40),.33,.235,.85),.12);d=sm(d,kaps(P,(1.20,0,1.40),(1.50,0,1.90),.235,.175,.85),.10);d=sm(d,kaps(P,(1.50,0,1.90),(1.58,0,2.45),.175,.15,.9),.08)
    d=sm(d,ell(P,(1.62,0,2.56),(.27,.215,.215)),.08);d=sm(d,kaps(P,(1.72,0,2.55),(2.12,0,2.475),.165,.145,.95),.07);d=sm(d,ell(P,(2.20,0,2.47),(.155,.165,.135)),.05)   # голова, морда
    for s in(1,-1):
        d=sm(d,ell(P,(2.24,s*.075,2.40),(.12,.085,.085)),.025)                                                       # раздвоенная губа
        d=sm(d,ell(P,(1.72,s*.155,2.68),(.13,.07,.055)),.05)                                                         # надбровье
        d=vych(d,ell(P,(2.315,s*.075,2.525),(.055,.022,.035)),.02);d=vych(d,ell(P,(1.80,s*.215,2.60),(.115,.075,.095)),.04)
    d=vych(d,kaps(P,(2.36,0,2.36),(2.30,0,2.50),.012,.012),.02)
    return d
def chelust(P): d=kaps(P,(1.76,0,2.37),(2.12,0,2.285),.10,.095,1.15);d=sm(d,ell(P,(2.19,0,2.29),(.105,.105,.075)),.05);return sm(d,ell(P,(2.14,0,2.20),(.07,.06,.07)),.05)
def nogi(P):
    D=None
    for s in(1,-1):
        d=kaps(P,(.50,s*.25,1.42),(.55,s*.27,.98),.215,.115);d=sm(d,kaps(P,(.55,s*.27,.98),(.56,s*.27,.80),.105,.115),.05);d=sm(d,ell(P,(.585,s*.27,.83),(.115,.12,.13)),.05);d=sm(d,kaps(P,(.56,s*.27,.80),(.54,s*.27,.24),.098,.075),.05);d=sm(d,ell(P,(.545,s*.27,.20),(.095,.10,.09)),.04)
        for q in(-1,1): d=sm(d,ell(P,(.63,s*.27+q*.068,.075),(.18,.082,.082)),.03)
        e=kaps(P,(-.62,s*.24,1.55),(-.50,s*.28,1.04),.30,.17,.8);e=sm(e,kaps(P,(-.50,s*.28,1.04),(-.75,s*.27,.68),.165,.10),.07);e=sm(e,ell(P,(-.78,s*.27,.68),(.11,.095,.12)),.05);e=sm(e,kaps(P,(-.76,s*.27,.66),(-.68,s*.27,.22),.09,.072),.05);e=sm(e,ell(P,(-.68,s*.27,.20),(.095,.095,.09)),.04)
        for q in(-1,1): e=sm(e,ell(P,(-.59,s*.27+q*.066,.075),(.17,.078,.08)),.03)
        q=np.minimum(d,e);D=q if D is None else np.minimum(D,q)
    return D
def vse(P):
    d=sm(telo(P),nogi(P),.09);d=sm(d,kaps(P,(-.98,0,1.75),(-1.17,0,1.30),.065,.035),.05);d=sm(d,kaps(P,(-1.17,0,1.30),(-1.18,0,.98),.035,.03),.02);d=sm(d,ell(P,(-1.18,0,.86),(.06,.055,.17)),.03)
    for s in(1,-1): e=kaps(P,(1.55,s*.16,2.70),(1.46,s*.29,2.84),.055,.035);e=vych(e,kaps(P,(1.60,s*.18,2.73),(1.51,s*.29,2.86),.03,.018),.02);d=sm(d,e,.03)
    return d
def setka(f,lo,hi,h):
    n=[int((b-a)/h)+1 for a,b in zip(lo,hi)];G=np.meshgrid(*[a+h*np.arange(k) for a,k in zip(lo,n)],indexing='ij');P=np.stack(G,-1).reshape(-1,3);D=np.concatenate([f(p) for p in np.array_split(P,40)]).reshape(n);v,F,N,_=measure.marching_cubes(D,0,spacing=(h,)*3);v+=A(lo);return v,F[:,::-1]
def norm_(f,v,e=.004): g=np.stack([f(v+A(q)*e)-f(v-A(q)*e) for q in np.eye(3)],1);return g/(np.linalg.norm(g,axis=1)[:,None]+1e-9)
RAD=dict(tors=.42,shea1=.27,shea2=.20,shea3=.16,golova=.18,chel=.09,hvost1=.05,hvost2=.05)
def vesa(v,tolko=None):
    D=[]
    for n,_,a,b in KOST:
        r=RAD[n] if n in RAD else .05 if n[0]=='u' else {'1':.18,'2':.11,'3':.085,'4':.08}[n[2]];d=np.maximum(kaps(v,a,b,r,r),-.02)
        if n=='chel': d=d+9
        if n[:2] in('pp','zz'): d=np.where((v[:,1]>0)==(n[-1]=='L'),d,9)
        if n[:3]=='uho': d=np.where(((v[:,1]>0)==(n[-1]=='L'))&(v[:,2]>2.70),d-.05,9)
        D.append(d)
    D=np.stack(D,1);W=np.exp(-(D-D.min(1)[:,None])/.045);W[W<.02]=0;return W/W.sum(1)[:,None]
if __name__=='__main__':
    v,F=setka(vse,(-1.35,-.62,-.06),(2.46,.62,3.0),.022);n=norm_(vse,v);W=vesa(v);v2,F2=setka(chelust,(1.55,-.25,2.05),(2.40,.25,2.55),.016);W2=np.zeros((len(v2),len(IM)));W2[:,IM.index('chel')]=1;n2=norm_(chelust,v2);print(len(v),len(v2))
    # шерсть: корни на поверхности, длина и наклон по месту
    r=np.random.default_rng(4);T=v[F];ar=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1);k=r.choice(len(F),70000,p=ar/ar.sum());u=r.random((70000,2));m=u.sum(1)>1;u[m]=1-u[m];w=np.c_[1-u.sum(1),u];K=(T[k]*w[...,None]).sum(1);Nk=(n[F[k]]*w[...,None]).sum(1);Nk/=np.linalg.norm(Nk,axis=1)[:,None];Wk=(W[F[k]]*w[...,None]).sum(1)
    x,y,z=K.T;L=np.full(len(K),.030);L+=.085*np.exp(-((x+.10)/.30)**2)*np.clip((z-2.05)/.25,0,1);L+=.10*np.clip((1.95-z)/.5,0,1)*(x>.75)*(x<1.55)*np.clip((1.50-z)/.3+.4,0,1);L+=.085*((x>1.38)&(x<1.72)&(z>2.70)&(np.abs(y)<.13));L+=.12*((x<-1.1)&(z<1.02));L+=.035*((np.abs(y)>.2)&(z>1.0)&(z<1.45)&(x>.3));L*=np.where((x>1.95)|(z<.30),.35,1)
    L*=np.where(np.hypot(np.hypot(x-1.80,np.abs(y)-.20),z-2.60)<.13,0,1)*r.uniform(.7,1.25,len(K));g=A((-.55,0,-.75));g=np.where((x>1.3)[:,None],A((-.45,0,-.6)),g);D=Nk*.75+g*.8+r.normal(0,.22,K.shape);D/=np.linalg.norm(D,axis=1)[:,None];ok=L>.004;print('волос',ok.sum())
    np.savez_compressed('verb.npz',v=v.astype(np.float32),f=F.astype(np.int32),n=n.astype(np.float32),w=W.astype(np.float32),v2=v2.astype(np.float32),f2=F2.astype(np.int32),w2=W2.astype(np.float32),hk=K[ok].astype(np.float32),hn=Nk[ok].astype(np.float32),hd=D[ok].astype(np.float32),hl=L[ok].astype(np.float32),hw=Wk[ok].astype(np.float32))
