# dv3.py — съёмка 3D-сцены. python3.13 dv3.py СЦЕНА масштаб проб папка от до [шаг]. Сцена: s_X_t.py (движение), s_X_3.py (место)
import sys,importlib
AR_=sys.argv[:];SCN=AR_[1];AK=AR_[2:5];exec(open('/home/claude/gta/kino3d.py').read());exec(open(GDR+'dvlib.py').read())
T=importlib.import_module('s_%s_t'%SCN);A_,B__=int(AR_[5]),int(AR_[6]);STEP=int(AR_[7]) if len(AR_)>7 else 1
EKSP=(.62,.7);DOP=lambda t,f,out:None;SOST=lambda t,f:None;HC=None
exec(open(GDR+'s_%s_3.py'%SCN).read())
nastr(*EKSP)
def stav(t,fr):
    out=[];h=T.hero(t) if getattr(T,'hero',None) else None
    if HC:
        if h is None: HC.e.hide_render=True;[setattr(o,'hide_render',True) for o in HC.e.children_recursive];HC.e.location=(0,0,-50);out.append(HC.e)
        else:
            HM=MM(h);HC.e.matrix_world=HM;out.append(HC.e);p=getattr(T,'put_h',lambda t:-HM.translation.y)(t)
            for e in HC.kol: e.rotation_euler=(p/e['r'],0,-getattr(T,'rul',lambda t:0)(t) if e.location.y<0 else 0);out.append(e)
            for l,sg in zip(HC.f,(1,-1)): l.matrix_world=HM@Matrix.Translation((sg*.68,-2.55,.60))@Matrix.Rotation(math.radians(-84),4,'X');out.append(l)
    c=getattr(T,'svet',None);c=c(t) if c else (HM.translation if HC and h is not None else (0,0,0))
    for l,(p,to) in zip(KEYL,(((-1.5,-4.6,4.2),(0,0,1)),((-4.5,.5,2.6),(0,0,.9)),((4.5,.5,2.6),(0,0,.9)),((0,5.2,3.6),(0,0,1.2)))):
        a=Vector((c[0]+p[0],c[1]+p[1],p[2]));l.location=a;l.rotation_euler=(Vector((c[0]+to[0],c[1]+to[1],to[2]))-a).to_track_quat('-Z','Y').to_euler();out.append(l)
    P=T.akt(t)
    for n,e in AKT_.items():
        q=P.get(n)
        if q is None: e.hide_render=True;e.location=(0,0,-60);out.append(e);n in KOPL and vspomog(Matrix.Translation((0,0,-60)),n,out);continue
        e.hide_render=False;M=MM(q);e.matrix_world=M;out.append(e);n in KOPL and vspomog(M,n,out)
    sh=T.shary(t)
    for n in PRX:
        if n not in sh: PRX[n].location=(0,0,-60);out.append(PRX[n])
    for n,(p,r) in sh.items(): o=tenshar(n,r*.94);o.location=p;out.append(o)
    obl_stav(t,out);DOP(t,fr,out);C,TT,fl=KAM_(t);a=Vector(C);CA.location=a;q=(Vector(TT)-a).to_track_quat('-Z','Y')
    if fr==0: stav.q=q
    elif stav.q.dot(q)<0: q=-q
    CA.rotation_quaternion=q;KM.lens=fl;out.append(CA);return out
def sost(t,f):
    SOST(t,f);m=0 if math.sin(t*21)>0 else 1
    if KOPL: kr,si=[bpy.data.materials[k].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'] for k in('kr','si')];kr.default_value,si.default_value=((9,.3) if m==0 else (.5,11))
    zh=getattr(T,'zhiv',lambda n,t:True)
    for i,(n,q) in enumerate(KOPL.items()): [setattr(q['m'][k].data,'energy',(1100 if (m+i)%2==k else 0)*zh(n,t)) for k in(0,1)];[setattr(l.data,'energy',900*zh(n,t)) for l in q['f']]
    G=sorted([(t-a,p,k) for a,p,k in getattr(T,'VSP',[]) if 0<=t-a<1.2],key=lambda q:q[0])[:3]
    for i,l in enumerate(FIR_): l.data.energy=G[i][2]*26000*math.exp(-G[i][0]*4.5) if i<len(G) else 0;l.location=G[i][1] if i<len(G) else (0,0,-60)
for n_ in {n for q in range(0,int(T.KON*4)) for n in T.shary(T.mir(q/4))}: tenshar(n_,.4)
os.makedirs(AK[2],exist_ok=True)
import time
for f in range(A_,B__,STEP):
    p='%s/%05d'%(AK[2],f)
    if os.path.exists(p+'.npz'): continue
    ff=f/30;t=T.mir(ff);dt=(T.mir(ff+.001)-T.mir(ff))/.001/30*.25;tt=time.time();KAM_=lambda q:T.kam(ff+(q-t)/max(dt,1e-6)*.25/30)
    sost(t,ff);snyat(p,stav,t-dt,t+dt,None);print(f,round(time.time()-tt,1),flush=True)
