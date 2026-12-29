# pog3d.py — ПОГОНЯ в настоящем 3D. python3.13 pog3d.py масштаб проб папка от до [шаг]   (номера кадров фильма)
import sys
AR_=sys.argv[:];AK=AR_[1:4];exec(open('/home/claude/gta/kino3d.py').read())
import pog_t as T
A_,B__=int(AR_[4]),int(AR_[5]);STEP=int(AR_[6]) if len(AR_)>6 else 1
rn=random.Random(5)
# ---------- кварталы: 48 м домов, между кварталами перекрёсток 22 м
Q1=[(sg,y0,w,d,h,st) for sg,y0,w,d,h,st in PLAN if y0<47];Q2=[(sg,y0-48,w,d,h,st) for sg,y0,w,d,h,st in PLAN if y0>=48]
Q3=[(1,0,20,10,8,1),(1,20.8,13,9,24,3),(1,34.6,13,9,11,2),(-1,0,15,10,20,3),(-1,15.8,12,9,8,5),(-1,28.6,19,10,14,1)]
def kvartal(P,pk,lm=1):
    random.seed(len(P)+int(pk*10))
    for sg,y0,w,d,h,st in P: build(sg,y0,w,d,h,st)
    for sg in(-1,1):
        box(sg*14.7,24,.05,14.6,55,.2,walk,0);box(sg*7.35,24,.08,.22,55,.18,kerb,0)
        for i in range(5): palm(sg*8.6,4+i*10+(4 if sg<0 else 0),7.2+1.3*((i*7+sg+int(pk))%3),i*2+(sg>0)+int(pk)*3)
        for i in range(2): lamp(sg*7.9,10+i*24+(6 if sg<0 else 0),sg)
        for i in range(3): box(sg*9.2,7+i*15+pk*3,.55,.5,.5,.9,mat('urna',(.05,.16,.14),.5,.3),.05)
    for y,c in((9,(.05,.35,.75)),(22+pk*4,(.85,.65,.10)),(38,(.10,.55,.40))): parked(6.15,y,c,1)
    for yy,sg,c in((8,1,(1,.2,.55)),(20,-1,(.15,.7,1)),(32,1,(.6,.25,1)),(42,-1,(1,.45,.15))): area((sg*8.8,yy,3.0),(0,yy,0),300,4,c)
koll('k1',kvartal,Q1,0);koll('k2',kvartal,Q2,1);koll('k3',kvartal,Q3,2)
box(0,-150,-.1,14.7,700,.2,road,0)
GR=E('sv_z',(.05,1,.35),2.2);RD_=E('sv_k',(1,.02,.02),2.6);OFF_=mat('sv_n',(.03,.03,.03),.3)
def svetofor(x,y,sg,krasn):                                           # мачта над дорогой: главная улица стоит на красном
    tube([(x,y,0),(x,y,5.9),(x-sg*.4,y,6.2),(x-sg*6.4,y,6.35)],.10,dark)
    for q in(2.6,6.0):
        X=x-sg*q;box(X,y,5.55,.46,.30,1.35,dark,.05)
        for k in range(3):
            for f_ in(-1,1): ball(X,y+f_*.16,5.98-k*.42,.15,RD_ if (k==0)==krasn and k!=1 else GR if k==2 and not krasn else OFF_,(1,.4,1))
def perek(k):
    y=-70*k;box(0,y,-.095,300,14.7,.2,road,0)
    for sg in(-1,1):
        for i in range(8): box(-6.1+i*1.74,y+sg*9.0,.012,.9,2.6,.012,wl,0);box(sg*9.0,y-6.1+i*1.74,.013,2.6,.9,.012,wl,0)
        box(0,y+sg*10.9,.012,13.6,.35,.012,wl,0)
        for i in range(21): box(sg*(14+i*6),y,.012,3.2,.16,.012,line,0)
        for a in(-1,1):
            c=ekz('k%d'%(1+(k+(sg>0)+(a>0))%3));c.location=(sg*22 if sg>0 else -22,y,0);c.rotation_euler=(0,0,-math.pi/2 if sg>0 else math.pi/2)
            if a<0: bpy.data.objects.remove(c)
    svetofor(8.0,y-9.9,1,True);svetofor(-8.0,y+9.9,-1,True)
    area((0,y,7.5),(0,y,0),700,7,(1,.72,.5))
exec(open('/home/claude/gta/zad.py').read());gorod_vglub(range(-2,9),(-1,1),lambda k,sg:('k%d'%(1+(k+(sg>0)+1)%3),-1<=k<8))
for k in range(-1,8):
    perek(k)
    c=ekz('k%d'%((k*2)%3+1));c.location=(0,-70*k-59,0)
    if k%2: c.rotation_euler=(0,0,math.pi);c.location=(0,-70*k-11,0)
    for i in range(6): box(-2.3,-70*k-15-i*8,.012,.16,3.6,.012,line,0);box(2.3,-70*k-15-i*8,.012,.16,3.6,.012,line,0)
# ---------- техника
koll('police',_NS['police']);koll('bus',_NS['bus'])
KP=dict(kr=bpy.data.materials['kr'],si=bpy.data.materials['si'])
def cveta(n,c): 
    koll(n,parked,0,0,c,1)
for i,c in enumerate(((.05,.35,.75),(.85,.65,.10),(.62,.12,.55),(.10,.55,.40),(.9,.88,.85),(.95,.35,.05))): cveta('t%d'%i,c)
K_fara=lambda:mat('fh',(1,.92,.72),.4,em=(1,.90,.66),es=1.6)
Hn,_=novye(_NS['super_']);HE=link('hero',None);HE.rotation_mode='QUATERNION';bpy.context.view_layer.update()
def nayti(c,r=.12): return [o for o in Hn if o.parent is None and (Vector(o.location)-Vector(c)).length<r]
ZERK={sg:nayti((sg*1.10,-.62,.92))+nayti((sg*.98,-.62,.86),.03) for sg in(-1,1)};BAMP=nayti((0,-2.40,.26),.03)+nayti((0,-2.36,.155),.03)+nayti((0,-2.455,.35),.03)+nayti((0,-2.47,.35),.02)
LS=[o for o in Hn if o.type=='MESH' and o.data.materials and o.data.materials[0].name.startswith('ls')]
KOL_=[o for o in Hn if o.type=='EMPTY']
FLY=[(3.62,ZERK[-1],(-1.6,3.2,2.6),7),(6.05,ZERK[1],(1.8,4.0,2.2),9),(17.95,BAMP,(.2,-.9,1.6),-2.5)]      # что и когда отлетает: миг, детали, скорость относительно машины
fh=K_fara();[o.data.materials.__setitem__(0,fh) for o in Hn if o.type=='MESH' and o.data.materials and o.data.materials[0].name.startswith('fara')]
fly=set(o for _,L_,*_ in FLY for o in L_)
FE=[link('fl%d'%i,None) for i in range(len(FLY))]
for (t0,L_,v,w),e in zip(FLY,FE):
    c=sum((Vector(o.location) for o in L_),Vector())/len(L_);e['c']=tuple(c);e.rotation_mode='QUATERNION'
    for o in L_: o.parent=e;o.matrix_parent_inverse=Matrix.Translation(-c)
for o in Hn:
    if o.parent is None: o.parent=HE
# ---- дырки: пуля летит от полиции, след остаётся там, куда попала
bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get()
dk_=mat('dyr',(.004,.003,.004),.9);kr_=mat('kraj',(.75,.72,.74),.28,1.);st_=mat('tresh',(.95,.97,1),.3,em=(.8,.9,1),es=.35)
HOLES=[]
def dyrka(t,P,D):
    D=Vector(D).normalized();P=Vector(P)
    for _i in range(8):
        ok,loc,n,_,ob,_=s.ray_cast(dg,P,D)
        if not ok or not (ob.hide_render or ob in LS): break
        P=loc+D*.004
    if ok and ob.hide_render: return
    if not ok or ob not in Hn or ob in fly or ob in LS or ob.parent in KOL_ or min(abs(loc.y-q) for q in(-1.45,1.45))<.50 and loc.z<.84 and abs(loc.x)>.7 or (loc.z>.84 and -.95<loc.y<-.35): return
    q=n.to_track_quat('Z','Y');r=rn.uniform(.026,.040);g=[]
    for rr_,M,h in((r*1.75,kr_,.004),(r,dk_,.007)):
        m=12;v=[(0,0,h)]+[(rr_*(1+.22*rn.uniform(-1,1))*math.cos(a*6.2832/m),rr_*(1+.22*rn.uniform(-1,1))*math.sin(a*6.2832/m),h) for a in range(m)];me=bpy.data.meshes.new('h');me.from_pydata(v,[],[(0,i+1,(i+1)%m+1) for i in range(m)]);me.materials.append(M);o=link('h',me);o.matrix_world=Matrix.Translation(loc)@q.to_matrix().to_4x4();o.parent=ob.parent if ob.parent in FE else HE;g.append(o)
    HOLES.append((t,g,tuple(loc)))
def ochered(t0,t1,n,P0,lo,hi):
    for i in range(n):
        t=mx_(t0,t1,(i+.5)/n);P=[p+rn.uniform(-.4,.4) for p in P0];X=[rn.uniform(a,b) for a,b in zip(lo,hi)];dyrka(t,P,[a-b for a,b in zip(X,P)])
mx_=lambda a,b,u:a+(b-a)*u
ochered(3.35,4.5,12,(-2.6,6,3.2),(-.95,-2.2,.7),(.7,-.9,.8));ochered(4.7,6.5,18,(2.6,6,3.2),(-.8,-2.2,.7),(.95,-.9,.8))      # капот
ochered(6.6,8.6,16,(-6,3.5,1.6),(-1,-2.0,.35),(-1,2.2,.85));ochered(3.4,8.6,14,(1,9,2),(-.9,1.4,.8),(.9,2.2,1.2))                 # борт к камере и корма
ochered(9.4,11.4,12,(-7,5,1.6),(-1,-2.1,.3),(-1,2.2,.85));ochered(11.8,14.3,8,(-2.,8,3.4),(-.9,-2.2,.7),(.9,-.9,.8));ochered(3.4,14,14,(-1,-8,1.2),(-.9,-2.4,.3),(.9,-2.0,.62))
TR=[]                                                                # трещины на лобовом
for t0,cx,cz in((3.5,-.35,.5),(4.25,.42,.35)):
    ex=Vector((1,0,0));ey=Vector((0,.44,.35)).normalized();c=Vector((cx,-.86+.44*cz,.81+.35*cz-.0));nr=ex.cross(ey);g=[]
    for a in range(11):
        an=a*.571+rn.uniform(-.2,.2);L_=rn.uniform(.12,.34);P=[c+nr*.012]
        for k in range(1,4): q=an+rn.uniform(-.2,.2);P.append(c+nr*.012+(ex*math.cos(q)+ey*math.sin(q)*.6)*L_*k/3)
        o=tube([tuple(p) for p in P],.0035,st_);o.parent=HE;g.append(o)
    TR.append((t0,g))
LSOFF=5.35                                                             # лобовое высыпалось
# ---- автобус: целый и пробитый насквозь
random.seed(3);cu=[];N_=26
pr_=[((1.42 if abs(math.sin(a))<.9 else 1.35)*(1+.10*rn.uniform(-1,1))*math.copysign(min(1,abs(math.cos(a))*1.25),math.cos(a)),1.10+1.02*(1+.12*rn.uniform(-1,1))*math.copysign(min(1,abs(math.sin(a))*1.25),math.sin(a))) for a in[i*6.2832/N_ for i in range(N_)]]
def probit():
    v=[(x,y,z) for x in(-3,3) for y,z in pr_];f=[tuple(range(N_))[::-1],tuple(range(N_,2*N_))]+[(i,(i+1)%N_,N_+(i+1)%N_,N_+i) for i in range(N_)]
    me=bpy.data.meshes.new('cu');me.from_pydata(v,[],f);me.validate();nm=mat('nutr',(.10,.05,.03),.8);me.materials.append(nm);C_=link('cu',me);bpy.context.view_layer.update()
    nw,_=novye(_NS['bus'])
    for o in nw:
        if o.type!='MESH': continue
        bb=[o.matrix_world@Vector(c) for c in o.bound_box]
        if min(b.y for b in bb)<1.6 and max(b.y for b in bb)>-1.6 and min(b.z for b in bb)<2.3:
            q=o.modifiers.new('c','BOOLEAN');q.operation='DIFFERENCE';q.object=C_;q.solver='EXACT'
            if len(o.data.materials)<2: o.data.materials.append(nm)
        elif 0: pass
    for o in list(s.collection.objects):
        if o.type=='FONT' and o in nw and abs(o.location.y)<2.2: bpy.data.objects.remove(o)
    C_.hide_render=True
koll('busd',probit);BU=ekz('bus');BD=ekz('busd');[setattr(e,'rotation_mode','QUATERNION') for e in(BU,BD)]
ye_=bpy.data.materials['bye'];OB=[]                                     # обломки борта
for i in range(70):
    w=rn.uniform(.10,.55);o=box(0,0,0,w,w*rn.uniform(.3,1),rn.uniform(.02,.10),rn.choice((ye_,ye_,ye_,dark,bpy.data.materials['bwt'],kr_)),.008);o.rotation_mode='QUATERNION';OB.append((o,[rn.uniform(-1,1) for _ in range(6)]))
# ---- полиция, поперечные, встречные
PC=[ekz('police') for _ in range(3)];FARY=[[prozh(900,(1,.92,.78),62) for sg in(-1,1)] for _ in PC];MIG_=[[tochka(1,(1,.03,.05)),tochka(1,(.05,.15,1))] for _ in PC]
PP=[ekz('t%d'%q[5]) for q in T.POPER];VS=[ekz('t%d'%q[3]) for q in T.VSTR]
CV=dict(us=(.55,.25,.35),br=(.05,.50,.15),au=(.05,.10,.45),**{'in':(.85,.50,.25)});PR={n:prok(r[3]*.94,CV[n]) for n,r in T.MEST.items()}
KO=[[prok(.23,(.6,.2,.2)) for sg in(-1,1)] for _ in PC]
# свет, едущий с героями
KEYL=[area((0,0,0),(0,0,1),e,sz,c) for e,sz,c in((85,3.2,(1,.90,.82)),(230,2.4,(1,.22,.55)),(230,2.4,(.25,.65,1)),(190,2.8,(1,.65,.4)))];HF=[prozh(1500,(1,.93,.80),58) for _ in(0,1)]
PL=[area((0,0,0),(0,0,1),240,3.,(.62,.72,1)) for _ in PC]
KM=bpy.data.cameras.new('k');KM.sensor_width=36;KM.clip_end=900;CA=link('k',KM);s.camera=CA;CA.rotation_mode='QUATERNION'
nastr(.62,.7)
def kuv(t):                                                          # взорванная машина 1: матрица
    P=T.cop1(T.BUM1-.001);x,y,z,a,d=T.kuvyrok(t,P,T.BUM1,14.,2.0,vz=8.5);c=.62;return Matrix.Translation((x,y,z+c+.12*abs(math.sin(a))))@Matrix.Rotation(P[3]+.9*min(d,1.3),4,'Z')@Matrix.Rotation(-a,4,'X')@Matrix.Translation((0,0,-c))
def ruina(i,t):                                                       # копы 2 и 3 влетают в стоящий автобус
    c,u=((T.cop2,T.UD2),(T.cop3,T.UD3))[i-2]
    if t<u: return c(t)
    P=c(u-.001);d=t-u
    if i==2: k=1-math.exp(-d*9);return Matrix.Translation((P[0]-.5*k,P[1]-.35*k,.0+.45*k*math.exp(-d*2.2)*0))@Matrix.Rotation(P[3]+.35*k,4,'Z')@Matrix.Rotation(-.42*math.exp(-d*3.2)*math.sin(min(d*7,math.pi)),4,'X')
    # третий — трамплином через автобус, на крышу позади героев
    g=11.;vz=10.6;T1=2*vz/g;e=min(d,T1);z=vz*e-g*e*e/2;y=P[1]-17.*e;a=2*math.pi*(e/T1)*1.5
    if d>T1: q=d-T1;y-=8.*(1-math.exp(-q*1.5))/1.5;z=0
    c_=.70;w=.35*(e/T1)+(.55*(1-math.exp(-(d-T1)*1.5)) if d>T1 else 0)
    return Matrix.Translation((P[0]-3.6*e/T1,y,z+c_+(.0 if d<T1 else .06)))@Matrix.Rotation(w,4,'Z')@Matrix.Rotation(-a,4,'X')@Matrix.Translation((0,0,-c_))
def stav(t,fr):
    out=[];h=T.hero(t);poza(HE,h);out.append(HE);HM=Matrix.Translation(h[:3])@Matrix.Rotation(h[3],4,'Z')@Matrix.Rotation(h[4],4,'X')@Matrix.Rotation(h[5],4,'Y')
    for e in KOL_: e.rotation_euler=(-(T.YH(0)-h[1])/e['r']*-1%6.2832 if 0 else ((T.YH(0)-h[1])/e['r']),0,(-h[3]*1.2 if e.location.y<0 else 0));out.append(e)
    for (t0,L_,v,w),e in zip(FLY,FE):
        c=Vector(e['c'])
        if t<t0: poza(e,HM@Matrix.Translation(c))
        else:
            h0=T.hero(t0);d=t-t0;P=Vector(T.lok(c,h0));V=T.VH(t0);z=P.z+v[2]*d-5*d*d;zz=max(.10,z);k=min(d,1.2);poza(e,Matrix.Translation((P.x+v[0]*k,P.y-(V-v[1])*(1-math.exp(-d*1.3))/1.3,zz))@Matrix.Rotation(w*min(d,1.),4,'X')@Matrix.Rotation(w*.7*min(d,1.),4,'Y'))
        out.append(e)
    for i in range(3):
        P=(T.cop1(t) or kuv(t)) if i==0 else ruina(i+1,t);e=PC[i];poza(e,P);out.append(e);M=e.matrix_basis.copy() if not isinstance(P,Matrix) else P
        M=P if isinstance(P,Matrix) else Matrix.Translation(P[:3])@Matrix.Rotation(P[3],4,'Z')
        PL[i].location=M@Vector((0,-4.2,4.6));PL[i].rotation_euler=((M@Vector((0,0,.8)))-PL[i].location).to_track_quat('-Z','Y').to_euler();out.append(PL[i])
        for k,sg in enumerate((-1,1)):
            l=FARY[i][k];l.matrix_world=M@Matrix.Translation((sg*.70,-2.62,.62))@Matrix.Rotation(math.radians(-86),4,'X')@Matrix.Rotation(0,4,'Z');l.rotation_mode='XYZ';out.append(l)
            q=MIG_[i][k];q.matrix_world=M@Matrix.Translation(((-1 if k==0 else 1)*.35,.2,1.95));out.append(q);b=KO[i][k];b.matrix_world=M@Matrix.Translation((sg*.95,-.35,1.26));out.append(b)
    for i,e in enumerate(PP): poza(e,T.poper(i,t));out.append(e)
    for i,e in enumerate(VS): poza(e,T.vstr(i,t));out.append(e)
    b=T.avtobus(t);bm=Matrix.Translation(b[:3])@Matrix.Rotation(b[4],4,'X')@Matrix.Rotation(b[3],4,'Y')@Matrix.Rotation(math.pi/2,4,'Z');[(poza(e,bm),out.append(e)) for e in(BU,BD)]
    BU.hide_render=t>=T.UDAR;BD.hide_render=t<T.UDAR;d=t-T.UDAR
    for o,q in OB:
        if d<0 or d>2.6: o.hide_render=True;o.location=(0,0,-20)
        else:
            o.hide_render=False;sd=1 if q[3]>-.72 else -1;x=q[0]*1.2+q[0]*3.4*min(d,1.);y=-280-sd*1.25-sd*(9+9*abs(q[1]))*(1-math.exp(-d*1.1))/1.1;z=1.2+q[2]*.9+(2.6+2.4*q[4])*d-5.2*d*d;zz=max(.05,z);kk=min(d,.9);o.location=(x,y,zz);o.rotation_quaternion=Euler((q[3]*9*kk,q[4]*9*kk,q[5]*8*kk)).to_quaternion()
        out.append(o)
    for n,o in PR.items(): (P,r)=T.mesto(n,t);o.location=P;out.append(o)
    for l,(p,to) in zip(KEYL,(((-1.5,-4.6,4.2),(0,0,1)),((-4.5,.5,2.6),(0,0,.9)),((4.5,.5,2.6),(0,0,.9)),((0,5.2,3.6),(0,0,1.2)))):
        a=Vector((h[0]+p[0],h[1]+p[1],p[2]));l.location=a;l.rotation_euler=(Vector((h[0]+to[0],h[1]+to[1],to[2]))-a).to_track_quat('-Z','Y').to_euler();out.append(l)
    for l,sg in zip(HF,(-1,1)): l.matrix_world=HM@Matrix.Translation((sg*.68,-2.55,.60))@Matrix.Rotation(math.radians(-84),4,'X');out.append(l)
    C,TT,fl=KAM_(t);a=Vector(C);CA.location=a;q=(Vector(TT)-a).to_track_quat('-Z','Y')
    if fr==0: stav.q=q
    elif stav.q.dot(q)<0: q=-q
    CA.rotation_quaternion=q;KM.lens=fl;out.append(CA);return out
def sost(t,f):                                                        # что целое, что уже нет
    for t0,g,_ in HOLES: [setattr(o,'hide_render',t<t0) for o in g]
    for t0,g in TR: [setattr(o,'hide_render',not t0<=t<LSOFF) for o in g]
    for o in LS: o.hide_render=t>=LSOFF
    BU.hide_render=t>=T.UDAR;BD.hide_render=t<T.UDAR
    m=0 if math.sin(t*21)>0 else 1;kr,si=[KP[k].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'] for k in('kr','si')];kr.default_value,si.default_value=((9,.3) if m==0 else (.5,11))
    for i in range(3):
        liv=(i==0 and t<T.BUM1+.2) or (i==1) or i==2
        for k in(0,1): MIG_[i][k].data.energy=(1100 if m==k else 0)*liv;FARY[i][k].data.energy=900*liv*(0 if i==0 and t>T.BUM1+.1 else 1)
    v=t-T.BUM1;FIR.data.energy=26000*math.exp(-v*5) if 0<=v<1.2 else 0;P=T.cop1(T.BUM1-.001);FIR.location=(P[0],P[1]+1,2.2)
    for u,y in((T.UD2,-276),(T.UD3,-276)):
        if u<=t<u+1.2: FIR.data.energy=30000*math.exp(-(t-u)*4);FIR.location=(-2 if u==T.UD2 else 3,y+0,2.5)
    HF[0].data.energy=0 if t>3.9 else 1500
import json;json.dump([(t,l) for t,_,l in HOLES],open(GDR+'pog_dyr.json','w'))
FIR=tochka(0,(1,.45,.12),1.2)
os.makedirs(AK[2],exist_ok=True)
if __name__=='__main__' :
    import time
    for f in range(A_,B__,STEP):
        p='%s/%05d'%(AK[2],f)
        if os.path.exists(p+'.npz'): continue
        ff=f/T.FPS;t=T.mir(ff);dt=(T.mir(ff+.001)-T.mir(ff))/.001/T.FPS*.25;tt=time.time()
        KAM_=lambda q:T.kam(ff+(q-t)/max(dt,1e-6)*.25/T.FPS)
        sost(t,ff);snyat(p,stav,t-dt,t+dt,None);print(f,round(time.time()-tt,1),flush=True)
