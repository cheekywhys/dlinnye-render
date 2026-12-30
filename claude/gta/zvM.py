# zvM.py — звук миссий 5–12: автоматически из описаний сцен + особые удары
import sys,json,wave,glob
import plan3 as PP
AT_=PP.AT;DL_={k:(lambda w:w.getnframes()/w.getframerate())(wave.open(glob.glob('/home/claude/gta/v/%03d_*.wav'%k)[0])) for k in AT_}
S_=sorted((a,k,a+DL_[k]) for k,a in AT_.items());[print('НАХЛЁСТ',k,q,round(e-b,2)) for (a,k,e),(b,q,_) in zip(S_,S_[1:]) if b<e+.02]
json.dump(dict(AT=AT_,DL=DL_,R=[['x',0,PP.T]]),open('/home/claude/gta/vr_f3.json','w'))
_z=open('/home/claude/gta/zvG.py').read().replace("RUP={46,78}","RUP={46,241,3,239}");_z=_z.replace("95:1.2,36:1.1}","95:1.2,36:1.1,**{n:1.7 for n in(34,113,41,45,49,52,69,76,96)},**{n:1.35 for n in(35,40,43,46,93,238,262,253,244,121)}}").replace('TIH={39,45,36,34,38,40,57}','TIH={39,36,38,57}');_h=_z[:_z.index("if GL=='b1':")];_b=_z[_z.index("if GL=='b1':"):];_b=_b[_b.index('\n')+1:_b.index("    mu('G',24.")]
import re;_b=re.sub(r'^    ','',_b,flags=re.M);sys.argv=['zvG.py','f3'];exec(_h);exec(_b[:_b.index("s1,s2,s3,s4,s5,s6=")])
def steklo(a,g=.4): fx(rev(gls,.6,.25),a,g)
NN=G.N;OUTF=np.zeros(NN);CUR=[None]
def sc(n):
    if CUR[0]:
        q,a,b=CUR[0];x=G.FX;i0=int(a*SR);i1=int((b+.9)*SR);y=x[i0:i1].copy();m=min(int(.9*SR),len(y));y[-m:]*=np.linspace(1,0,m)**2;y[:240]*=np.linspace(0,1,240);i=int((PP.OF[q]+a)*SR);k=min(len(y),NN-i);OUTF[i:i+k]+=y[:k]
    CUR[0]=None
    if n: a,b=[(a/30,b/30) for q,_,a,b in PP.PL if q==n][0];CUR[0]=(n,a,b);G.N=int((b+3)*SR);G.FX=np.zeros(G.N)
def udar(a,g=1.): fx(rev(crash,.6,.3),a,.6*g);bum(a,.7*g,46,5,.9);fx(rev(met,.5,.3),a,.4*g)
def grud(a,g=1.): BUM(a,g);fx(rev(sto,.9,.35),a,.5*g)
MOT=dict(jip=(.12,84),avto=(.12,88),skor=(.12,78),limo=(.10,72),kater=(.15,112),tank=(.17,44),plane=(.14,120))
def avto_(n,ist=1,strel=1.):                                          # всё, что следует из описания сцены
    sc(n);t_=PP.M(n);f=lambda w:PP.F(t_,w);K=t_.KON;a0,b0=CUR[0][1:]
    if t_.geroj in MOT:                                               # мотор там, где едем
        g,h=MOT[t_.geroj];st=None
        for x in np.arange(0,K+.05,.1):
            e=abs(t_.VH(x))>2 and x<K
            if e and st is None: st=x
            if not e and st is not None:
                if x-st>.4: motor(f(st),f(x),g,h,.12)
                st=None
        if t_.geroj=='kater': fon_(nois(3,300,2600,3),0,K,.05)
        if t_.geroj=='plane': fon_(wind,0,K,.08)
        if t_.geroj=='tank': lap(.3,K-.3,.23,lambda x:fx(rev(met[:int(.10*SR)],.1,.05),x,.09))
    P_=[q for q in t_.VR if q['v'] in('police','katerp') and q['b']-q['a']>.8]
    if P_: sirena(max(0,min(q['a'] for q in P_)),min(K,max(q['b'] for q in P_)),.030)
    for q in t_.VR:
        a,b=max(0,q['a']),min(K,q['b'])
        if q['v']=='heli' and b-a>.6: a,b=f(a),f(b);vert(a,b,([a,a+1.2,b],[.2,1.,1.]),.16)
        if q['v']=='tank' and b-a>.6: motor(f(a),f(b),.07,40)
    if t_.VR and strel:
        for i,(a,b) in enumerate(t_.OG):
            a=max(a,min(q['a']+1. for q in t_.VR));b=min(b,K,max(q['b'] for q in t_.VR))
            if b-a>.4: OCH(f(a),f(b),.095*strel,.095,int(a*7)%50+3,.75);RIC(f(a),f(b),.10*strel,max(2,int((b-a)*.7)),int(a)+5)
    for a,b,n_,v in getattr(t_,'OR',()):
        if v=='minigan':
            for c,d in t_.OG:
                c,d=max(a,c),min(b,d,K)
                if d-c>.3: OCH(f(c),f(d),.085*strel,.05,int(c)+11,1.)
    for b,i in t_.BV: grud(f(b),.95);svist(f(b)+.1,.8,.05,900,280);udar(min(K,f(b)+.75),.35)
    for a,_,R_ in t_.VZ: BUM(f(a),min(1.3,.30*R_)) if a<b0 and a>=a0-.1 else None
    for q in t_.ST:
        if q['sm']!='net': udar(f(q['t']),.65 if q['sm']!='razdav' else .5);fx(rev(crash,.4,.2),f(q['t'])+.03,.3)
    for a,D,h in t_.PR: wh(f(a),.6,.35);udar(f(a+D),.8);fx(skid,f(a+D)+.1,.35)
    for a,*_ in (() if callable(getattr(t_,'VY',())) else getattr(t_,'VY',())): BUM(f(a),1.5);bum(f(a),1.1,38,3.6,1.3)
    for a,n_,j in getattr(t_,'RK',()): a=f(a);svist(a,max(.2,f(t_.VR[j]['b'])-a),.12,500,1900);wh(a,.3,.5,200,2600)
    return t_,f
def plyuh(a,g=1.): fx(rev(splash,1.,.4),a,.9*g);bum(a,.7*g,46,4,1.)
def shag(a,b,dt=.5,g=.25): lap(a,b,dt,lambda x:fx(bnc,x,g))
tolpa=lambda a,b,g: fon_(nois(4,420,1500,9)*(1+.4*np.sin(np.arange(int(4*SR))/SR*7.85)),a,b,g)
