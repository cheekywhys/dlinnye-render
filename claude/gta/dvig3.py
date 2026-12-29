# dvig3.py — место и техника по описанию сцены (в Блендере). s_X_3.py: exec(open(GDR+'dvig3.py').read())
_NS['Matrix']=Matrix;exec(open(GDR+'teh2.py').read(),_NS)
_nov=_NS;exec(open(GDR+'mesta3.py').read())
r_,k0_,k1_=T.karta[:3]
if r_ in('centr','nab','prom'): ulica(r_,k0_,k1_)
else: MESTA[r_](k0_,k1_)
CC=((.05,.35,.75),(.85,.65,.10),(.62,.12,.55),(.10,.55,.40),(.9,.88,.85),(.95,.35,.05))
def _heli_gang(): _NS['heli']()
VIDY=dict(police=_NS['police'],jeepb=dzhip,bus=_NS['bus'],tank=_NS['tank'],bochka=_NS['bochka'],larek=_NS['larek'],heli=_NS['heli'],kater=_NS['kater'],katerp=_NS['katerp'],katbandy=_NS['katbandy'],katalka=_NS['katalka'],skor=_NS['skoraya'],limo=_NS['limuz'],super=_NS['super_'],samolet=_NS['samolet'],ponch=_NS['ponch'],vorota=_NS['vorota'],vyshka=_NS['vyshka'],fasad=_NS['fasad'],mostik=_NS['mostik'],lift=_NS['lift'],balkon=_NS['balkon'],krylo=_NS['krylo'],shlagb=_NS['shlagb'],zamok3=_NS['zamok3'],vorotaz=_NS['vorotaz'],kresla=_NS['kresla'],dveri=_NS['dveri'],bugor=_NS['bugor'],shchit=_NS['shchit'],aerostat=_NS['aerostat'],gospital=_NS['gospital'],**{'t%d'%i:(lambda c=c:parked(0,0,c,1)) for i,c in enumerate(CC)})
VIDY.update(globals().get('VIDY_',{}))
def nado(v):
    if v not in KOL: koll(v,VIDY[v])
    return v
def geroj3(v):                                                        # любая машина как машина героев
    h=Hero();Hn,_=novye(VIDY[v]);bpy.context.view_layer.update();h.e=link('hero',None);h.e.rotation_mode='QUATERNION'
    for o in Hn:
        if o.parent is None: o.parent=h.e
    h.kol=[o for o in Hn if o.type=='EMPTY' and 'r' in o];h.f=[prozh(1500,(1,.93,.80),58) for _ in(0,1)];return h
HC=None if T.geroj=='net' else jip() if T.geroj=='jip' else avto(1) if T.geroj=='avto' else geroj3(dict(skor='skor',limo='limo',kater='kater',tank='tank',kat='katalka',plane='samolet',lift='lift')[T.geroj])
if T.geroj in('kat','plane','kater','lift'): [setattr(l.data,'energy',0 if T.geroj in('kat','lift') else 500) for l in HC.f]
# враги: у места k_i может меняться вид — на каждый вид своя пустышка
SV_={}
for i,q in enumerate(T.VR):
    v=q['v'];nado(v);n=q['s']
    if v=='police': n not in AKT_ and kop(n)
    else: (n+'_'+v) not in AKT_ and akt(n+'_'+v,v)
_akt0=T.akt
def _akt(t):
    o=_akt0(t);z={}
    for i,q in enumerate(T.VR):
        P=T.vr(i,t);n=q['s'] if q['v']=='police' else q['s']+'_'+q['v']
        if P is not None: z[n]=P
    for k in list(o):
        if k[0]=='k': o.pop(k)
    o.update(z);return o
T.akt=_akt
for i,q in enumerate(T.ST): nado(q['v']);akt('s%d'%i,q['v'])
for i in range(T.tr_n): nado('t%d'%i);akt('v%d'%i,'t%d'%i)
_rm=[dark,steel,mat('ob1',(.75,.10,.06),.5),mat('ob2',(.85,.65,.10),.5)]
for t0,P,R in T.VZ[:14]: oblomki(t0,(P[0],P[1],.8),16,(0,-T.VH(t0)*.3,7.,5.),_rm,(.12,.45),(.6,.6,.5),.35,.04,sd=int(t0*7)%50)
for b,i in T.BV[:14]: P=T.cen(i);oblomki(b,(P[0],P[1],.8),12,(0,-T.VH(b)*.5,7.,5.),_rm[:2]+[mat('ob3',(.02,.02,.04),.4)],(.12,.40),(.6,.8,.4),.35,.04,sd=int(b*7)%50)
if T.geroj=='tank':                                                   # башня крутится отдельно
    BA=link('bashnya',None);BA.location=(0,.2,0);BA.parent=HC.e;bpy.context.view_layer.update()
    for o in list(s.collection.objects):
        if o.parent is not HC.e or o is BA or o.type not in('MESH','EMPTY','FONT'): continue
        zz=[(o.matrix_local@v.co) for v in o.data.vertices] if o.type=='MESH' and len(o.data.vertices) else [o.matrix_local.translation]
        if min(v.z for v in zz)>1.36: o.parent=BA;o.matrix_parent_inverse=Matrix.Translation((0,-.2,0))
    o=box(-.08,1.05,2.34,.9,.62,.52,mat('yash',(.22,.16,.07),.6),.03);o.parent=BA;o=box(-.08,.72,2.36,.5,.03,.2,mat('yash2',(.85,.70,.15),.5),.01);o.parent=BA
    _bash=getattr(T,'BASH',lambda t:0.)
    def DOP(t,fr,out): BA.rotation_euler=(0,0,_bash(t));out.append(BA)
EKSP=(.62,.7)
