# dvv.py — съёмка вертикальных сцен шортса. python3.13 dvv.py СЦЕНА масштаб проб папка от до [шаг]
import sys,os,time
AR_=sys.argv[:];SCN=AR_[1];AK=AR_[2:5];exec(open('/home/claude/gta/kino3d.py').read());exec(open(GDR+'dvlib.py').read())
import v_t;T=v_t.S[SCN];from ct import kuv
_setup=setup
def setup(*a,**k): _setup(*a,**k);s.render.resolution_x,s.render.resolution_y=1080,1920
EKSP=(.62,.7);VI=[]
SVM={k:mat('svv_'+k,(.02,.02,.02),.3,em=c,es=0) for k,c in(('r',(1,.02,.02)),('y',(1,.62,.02)),('g',(.05,1,.35)))}
def svetofor(x,y,sg,krasn=True):                                       # светофор, у которого меняется свет
    tube([(x,y,0),(x,y,5.9),(x-sg*.4,y,6.2),(x-sg*6.4,y,6.35)],.10,dark);DZ=1.95
    for q in(2.6,6.0):
        X=x-sg*q;box(X,y,5.45-DZ,.62,.30,1.75,dark,.06);tube([(X,y,6.3),(X,y,5.1)],.05,dark)
        for k,n in enumerate('ryg'):
            for f_ in(-1,1): ball(X,y+f_*.16,6.0-DZ-k*.55,.21,SVM[n],(1,.4,1));box(X,y+f_*.26,6.0-DZ-k*.55+.23,.50,.22,.05,dark,0)
def ver():                                                            # вертолёт с крутящимися винтами
    was=set(s.collection.objects);_NS['heli']();bpy.context.view_layer.update();nw=[o for o in s.collection.objects if o not in was]
    for nm,c,test in(('vint',(0,-.05,3.24),lambda o:abs(o.location.z-3.24)<.03 and max(o.dimensions)>5),('hv',(.16,5.62,2.42),lambda o:abs(o.location.y-5.62)<.03 and o.location.x>.1)):
        e=link(nm,None);e.location=c
        for o in nw:
            if test(o): o.parent=e;o.matrix_parent_inverse=Matrix.Translation(-Vector(c))
        VI.append(e)
KU=None
if SCN in('bank','fin'):
    koll('bank',mesto_iz,'bank');koll('bankd',mesto_iz,'bank','bank_d');akt('b0','bank');akt('b1','bankd')
    def ryad():
        for y0,w,d,h,st in((-62,13,9,13.5,2),(-48,12,9,17,0),(-35.5,13,10,10.5,3),(22.5,13,9,16,1),(36,12,9,12,4),(49,14,10,20,5)): build(1,y0,w,d,h,st)
    nw,_=novye(ryad);e=link('os',None)
    for o in nw:
        if o.parent is None: o.parent=e
    e.rotation_euler=(0,0,RX);e.location=(0,.8,0);[palm(x,7.4,7.6,int(abs(x))) for x in(-10.4,10.4,20,27)]
    box(0,-6,-.12,160,26,.1,road,0);box(0,8.6,.02,160,5.6,.24,walk,.0);box(0,5.75,.05,160,.24,.28,kerb,.0);kb=bpy.data.materials['kam2'];kk=bpy.data.materials['kam']
    if SCN=='bank': oblomki(-.06,(0,11.4,3.),90,(0,-13,5.5,3.),(kb,kb,kk,dark),(.14,.55),(3.2,.3,2.4),.7,.05);oblomki(-.06,(0,11.8,2.4),16,(0,-9,6.5,4.),(kk,kb),(.6,1.2),(2.8,.3,1.6),.8,.15,sd=9)
    exec(open(GDR+'zad.py').read());[dom(-154+i*14,32+(i%2)*5,11.5,10,(23,30,19,34,26)[i%5],i*5+1) for i in range(23)];HC=avto(0)
elif SCN in('mos1','mos2'):
    class _Q: pass
    _T=T;T=_Q();T.YG,T.LP,T.A_=v_t.YG,v_t.LP,v_t.A_;src=open(GDR+'s_I_3.py').read();a=src.index("HC=avto(1);[kop");b=src.index('\n',a);exec(src[:a]+src[b:]);T=_T;HC=avto(0);[kop('k%d'%i) for i in range(2)];EKSP=(.65,.75)
else:
    ulica(*T.karta);HC=avto(0);N=set(k for q in range(int(T.KON*10)+1) for k in T.akt(q/10))
    for n in sorted(N):
        if n[0]=='k': kop(n)
        if n[0]=='t': 't' in KOL or koll('t',_NS['tank']);akt(n,'t')
        if n[0]=='h': 'heli' in KOL or koll('heli',ver);akt(n,'heli')
nastr(*EKSP)
def stav(t,fr):
    out=[];h=T.hero(t)
    if h is None: HC.e.location=(0,0,-50);out.append(HC.e)
    else:
        HM=MM(h)@(Matrix.Scale(1.6,4) if SCN=='fin' else Matrix.Identity(4));HC.e.matrix_world=HM;out.append(HC.e);p=T.put_h(t) if T.put_h else -HM.translation.y
        for e in HC.kol: e.rotation_euler=(p/e['r'],0,-T.rul(t) if e.location.y<0 else 0);out.append(e)
        for l,sg in zip(HC.f,(1,-1)): l.matrix_world=HM@Matrix.Translation((sg*.68,-2.55,.60))@Matrix.Rotation(math.radians(-84),4,'X');out.append(l)
    c=T.svet(t);zS=c[2]
    for l,(p,to) in zip(KEYL,(((-1.5,-4.6,4.2),(0,0,1)),((-4.5,.5,2.6),(0,0,.9)),((4.5,.5,2.6),(0,0,.9)),((0,5.2,3.6),(0,0,1.2)))): a=Vector((c[0]+p[0],c[1]+p[1],p[2]+zS));l.location=a;l.rotation_euler=(Vector((c[0]+to[0],c[1]+to[1],to[2]+zS))-a).to_track_quat('-Z','Y').to_euler();out.append(l)
    P=T.akt(t)
    for n,e in AKT_.items():
        q=P.get(n)
        if q is None: e.hide_render=True;e.location=(0,0,-60);out.append(e);n in KOPL and vspomog(Matrix.Translation((0,0,-60)),n,out);continue
        e.hide_render=False;M=MM(q);e.matrix_world=M;out.append(e);n in KOPL and vspomog(M,n,out)
    sh=T.shary(t)
    for n in PRX:
        if n not in sh: PRX[n].location=(0,0,-60);out.append(PRX[n])
    for n,(p,r) in sh.items(): o=tenshar(n,r*.94);o.location=p;out.append(o)
    for i,e in enumerate(VI): v=[0,0,0];v[(2,0)[i%2]]=t*(26,34)[i%2];e.rotation_euler=v;out.append(e)
    obl_stav(t,out);C,TT,fl=KAM_(t);a=Vector(C);CA.location=a;q=(Vector(TT)-a).to_track_quat('-Z','Y')
    if fr==0: stav.q=q
    elif stav.q.dot(q)<0: q=-q
    CA.rotation_quaternion=q;KM.lens=fl;out.append(CA);return out
def sost(t):
    m=0 if math.sin(t*21)>0 else 1;sv=T.SV(t) if callable(T.SV) else T.SV
    for k,v in zip('ryg',sv): SVM[k].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=3.2*v
    if KOPL: kr,si=[bpy.data.materials[k].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'] for k in('kr','si')];kr.default_value,si.default_value=((9,.3) if m==0 else (.5,11))
    for i,(n,q) in enumerate(KOPL.items()): z=T.akt(t).get(n) is not None;[setattr(q['m'][k].data,'energy',(1100 if (m+i)%2==k else 0)*z) for k in(0,1)];[setattr(l.data,'energy',900*z) for l in q['f']]
    G=sorted([(t-a,p,k) for a,p,k in T.VSP if 0<=t-a<1.2],key=lambda q:q[0])[:3]
    for i,l in enumerate(FIR_): l.data.energy=G[i][2]*26000*math.exp(-G[i][0]*4.5) if i<len(G) else 0;l.location=G[i][1] if i<len(G) else (0,0,-60)
for n_ in {n for q in range(0,int(T.KON*10)+1) for n in T.shary(T.mir(q/10))}: tenshar(n_,.4)
os.makedirs(AK[2],exist_ok=True);A_,B__=int(AR_[5]),int(AR_[6]);STEP=int(AR_[7]) if len(AR_)>7 else 1
for f in range(A_,B__,STEP):
    p='%s/%05d'%(AK[2],f)
    if os.path.exists(p+'.npz'): continue
    ff=f/60;t=T.mir(ff);dt=(T.mir(ff+.001)-T.mir(ff))/.001/60*.25;tt=time.time();KAM_=lambda q:T.kam(ff+(q-t)/max(dt,1e-6)*.25/60)
    sost(t);snyat(p,stav,t-dt,t+dt,None);print(f,round(time.time()-tt,1),flush=True)
