# shop3d.py — ОРУЖЕЙНЫЙ в 3D: всё ломается. python3.13 shop3d.py масштаб проб папка от до [шаг]
import sys
AR_=sys.argv[:];AK=AR_[1:4];exec(open('/home/claude/gta/kino3d.py').read())
import shop_t as T
A_,B__=int(AR_[4]),int(AR_[5]);STEP=int(AR_[6]) if len(AR_)>6 else 1
mx_=lambda a,b,u:a+(b-a)*u;rn=random.Random(8);RX=math.pi/2
_m=open(GDR+'mesta.py').read();exec(_m[_m.index('def plit('):_m.index("if Q=='moyka':")])
fl_=plitka('rf',(.40,.16,.10),(.70,.58,.46),1.0,'xy',.10);der=noise(mat('dr',r=.4,coat=.4),scale=(1,1,6),sc=2.5,c0=(.14,.05,.02),c1=(.36,.16,.07),bump=.1);zl=noise(mat('zl',r=.6),sc=1,c0=(.05,.16,.15),c1=(.09,.25,.22));gd=mat('gd',(1,.62,.16),.18,1.);sv_=noise(mat('sv',r=.7),sc=9,c0=(.20,.09,.03),c1=(.46,.24,.09),bump=.4);kirp_=mat('kp',(.42,.16,.12),.9)
box(0,3.7,-.05,18,16,.1,fl_,0);WALL=box(0,11.6,3,18,.3,6.2,zl,0);[box(sg*8.2,3.7,3,.3,16,6.2,zl,0) for sg in(-1,1)];box(0,11.4,.6,18,.12,1.2,der,.02)
MOV=[]                                                                # (миг, предмет, как движется)
def pust(L,c):                                                        # объединить под одну ось
    e=link('os',None);e.rotation_mode='QUATERNION';e.location=c
    for o in L:
        if o.parent is None: o.parent=e;o.matrix_parent_inverse=Matrix.Translation(-Vector(c))
    e['c']=tuple(c);return e
# полки: каждая из трёх частей, части срываются с одного края
POLKI=[]
for j,z in enumerate((1.95,3.0,4.05)):
    for i in range(3):
        x=-4.2+i*4.2;nw,_=novye(lambda:(box(x,11.36,z-.42,4.16,.16,.07,der,.01),box(x,11.30,z-.46,4.16,.04,.05,NEON['or'],0)));POLKI.append((j,i,pust(nw,(x-2.0,11.36,z-.42))))
PT={(1,1):3.15,(2,2):10.45,(0,1):8.55,(2,0):12.35,(1,2):12.55}
WE=[]
for i,(k,x,z,sc) in enumerate(T.ORU):
    def f_():
        nw,_=novye(_NS['oruzh'],k) if k!='minigan' else novye(_NS['oruzh'],'minigan');bpy.context.view_layer.update();M_=Matrix.Translation((x,11.12,z))@Matrix.Rotation(RX,4,'Z')@Matrix.Scale(sc,4)@Matrix.Translation((0,0,-1))
        for o in nw:
            if o.parent is None: o.matrix_world=M_@o.matrix_world
    nw,_=novye(f_);bpy.context.view_layer.update();WE.append(pust_:=link('w',None));pust_.rotation_mode='QUATERNION';pust_.location=(x,11.12,z)
    for o in nw:
        if o.parent is None: w_=o.matrix_world.copy();o.parent=pust_;o.matrix_parent_inverse=Matrix.Translation((-x,-11.12,-z))
# стойка, печенье, касса
ST=[box(0,5.6,.55,8.4,1.1,1.1,der,.05)];box(0,5.5,1.14,8.8,1.4,.10,noise(mat('mr',r=.12,coat=.6),sc=2,c0=(.75,.70,.66),c1=(.95,.92,.88)),.03);[ST.append(box(-3.4+k*1.7,5.02,.55,1.4,.05,.75,zl,.03)) for k in range(5)]
pe_=noise(mat('pech',(.72,.42,.16),.7),sc=20,c0=(.45,.22,.07),c1=(.85,.55,.24));PE=[]
for x in(-2.6,3.3):
    lathe(x,5.4,1.19,[(.55,0),(.55,.05),(.10,.08)],white,40)
    for a in range(9): o=lathe(0,0,0,[(.15,0),(.16,.03),(.13,.07)],pe_,20);p=(x+.26*math.cos(a*1.26)*(a<5),5.4+.26*math.sin(a*1.26)*(a<5),1.27+.07*(a>4)*(a-4));o.location=p;PE.append((o,p,2.75 if x<0 else 8.25))
nw,_=novye(lambda:(box(1.9,5.6,1.42,.70,.5,.46,mat('kss',(.75,.12,.10),.3,coat=.6),.06),box(1.9,5.42,1.76,.5,.08,.24,dark,.03),txt('$9.99',(1.9,5.36,1.76),(RX,0,0),.17,NEON['gr'],.01)));KAS=pust(nw,(1.9,5.6,1.19))
nw,_=novye(lambda:(box(0,11.2,5.28,8.6,.14,.92,dark,.04),txt('GUNS & BISCUITS',(0,11.08,5.28),(RX,0,0),.78,NEON['pink'],.04)));VYV=pust(nw,(-4.1,11.2,5.6))
for sg in(-1,1):
    box(sg*8.02,4.6,2.7,.06,4.6,2.7,E('okr%d'%sg,(.35,.12,.75) if sg<0 else (1,.25,.45),.9),.02);[box(sg*7.98,4.6+q,2.7,.08,.10,2.7,der,.01) for q in(-2.3,-.77,.77,2.3)];box(sg*7.98,4.6,2.7,.08,4.6,.10,der,.01)
    lathe(sg*6.6,8.6,0,[(.42,0),(.52,.45),(.42,.9)],der,40);[lathe(sg*6.6,8.6,z,[(.50,-.03),(.51,.03)],steel,40,cap=False) for z in(.22,.68)]
flam(5.9,10.6,0,1.1)
# фасад: две витрины и дверь; за ним улица с полицией
box(0,-4.1,4.9,18,.25,2.4,zl,0);[box(x,-4.1,1.9,w,.25,3.9,der,.03) for x,w in((-8,.6),(-1.25,.5),(1.25,.5),(8,.6))];[box(sg*4.6,-4.1,.35,6.4,.3,.75,der,.03) for sg in(-1,1)]
zub=mat('zub',(.70,.85,.95),.05,coat=1.,em=(.6,.8,1),es=.12)
for sg in(-1,1):                                                      # зубья выбитого стекла в рамах
    for i in range(26):
        x=sg*4.6-3.1+i*6.2/25;h=rn.uniform(.10,.55);w=rn.uniform(.10,.22);up=i%2
        z0=3.70 if up else .74;quads([[(x-w,-4.1,z0),(x+w,-4.1,z0),(x+rn.uniform(-.1,.1),-4.1,z0-h if up else z0+h),(x-.01,-4.1,z0-h if up else z0+h)]],zub)
box(0,-15,-.1,60,22,.1,road,0);[build(sg_,y0,w,d,h,st) for sg_,y0,w,d,h,st in()]
def dom():
    for sg,y0,w,d,h,st in((1,-20,13,9,13.5,2),(1,-6.6,12,9,17,0),(1,6,14,10,10.5,3)): build(sg,y0,w,d,h,st)
nw,_=novye(dom);e=pust(nw,(0,0,0));e.rotation_quaternion=Matrix.Rotation(-math.pi/2,3,'Z').to_quaternion();e.location=(0,-9,0)
for x,h,q in((-6.5,7.4,2),(3.4,8,5)): palm(x,-15.5,h,q)
koll('police',_NS['police']);KPM=[bpy.data.materials[k] for k in('kr','si')];PC=[(-5.0,-8.2,.9),(.2,-9.0,-.75),(5.6,-8.0,-1.1)];MG=[]
for x,y,a in PC:
    c=ekz('police');c.location=(x,y,0);c.rotation_euler=(0,0,math.pi+a);MG.append([tochka(1,(1,.03,.05)),tochka(1,(.05,.15,1))]);[setattr(q,'location',(x+dx,y+.3,2.1)) for q,dx in zip(MG[-1],(-.35,.35))]
FR=[]
for x in(-5.0,.2,5.6): l=prozh(900,(1,.92,.80),60);l.location=(x,-6.2,.8);l.rotation_euler=(math.radians(88),0,0);FR.append(l)
# лампы: качаются, две разбиты
LP=[];lm_=[]
for i,x in enumerate((-4.4,0,4.4)):
    M=mat('lmp%d'%i,(1,.8,.5),.4,em=(1,.80,.50),es=10);lm_.append(M);nw,_=novye(lambda:(tube([(x,4.6,5.8),(x,4.6,4.75)],.02,dark),lathe(x,4.6,4.35,[(.46,0),(.16,.34),(.05,.42)],gd,40,cap=False),ball(x,4.6,4.42,.15,M)));e=pust(nw,(x,4.6,5.8));l=tochka(260,(1,.78,.48),.25);l.parent=e;l.matrix_parent_inverse=Matrix.Translation((-x,-4.6,-5.8));l.location=(x,4.6,4.1);LP.append((e,l))
LT=[2.9,99,1.75]                                                       # когда лампа лопнула
# крыша из кусков и балок; падает в миг KRY
RO=[]
for i in range(6):
    for j in range(5): x,y=-7.5+i*3,-2.6+j*3.2;o=box(x,y,6.0,3.0,3.2,.2,der,0);RO.append((o,(x,y,6.0),rn.uniform(0,.35)+.05*abs(i-3.8),[rn.uniform(-1,1) for _ in range(4)],.10))
BL=[]
for k in range(6): y=k*2.6-2;o=box(0,y,5.8,17,.35,.35,der,.04);BL.append((o,(0,y,5.8),rn.uniform(.05,.3),[rn.uniform(-1,1) for _ in range(4)],.18))
DO=[]                                                                 # мелкие обломки
for i in range(90): w=rn.uniform(.2,1.1);x,y=rn.uniform(-7.6,7.6),rn.uniform(-3.4,10.8);o=box(x,y,6,w,rn.uniform(.08,.25),.06,rn.choice((der,der,sv_,zl)),.01);DO.append((o,(x,y,6.0),rn.uniform(0,.6),[rn.uniform(-1,1) for _ in range(4)],.05))
pbar=tube([(2.35,1.7,1.05),(2.35,1.7,5.75)],.022,gd);PBAR=pust([pbar],(2.35,1.7,5.7))   # цепь, за которую дёрнет Австралия
# стол
S0=T.STOL
def stol_():
    box(S0['x'],S0['y'],.92,S0['l'],S0['h'],.10,sv_,.02);[box(S0['x']+a*(S0['l']/2-.18),S0['y']+b*(S0['h']/2-.15),.44,.12,.12,.88,sv_,.02) for a in(-1,1) for b in(-1,1)];box(S0['x'],S0['y'],.80,S0['l']-.4,S0['h']-.3,.10,sv_,.01)
nw,_=novye(stol_);TA=pust(nw,(S0['x'],S0['y']-S0['h']/2,0));TAO=nw[0]
# ---- дырки
bpy.context.view_layer.update();dk_=mat('dyr',(.004,.003,.004),.95);shp=mat('shp',(.80,.58,.32),.8);wht=mat('sht',(.62,.60,.56),.95);HO=[];TOCH=[]
def disk(r,M,h,P,nr,m=11,j=.28):
    v=[(0,0,h)]+[(r*(1+j*rn.uniform(-1,1))*math.cos(a*6.2832/m),r*(1+j*rn.uniform(-1,1))*math.sin(a*6.2832/m),h) for a in range(m)];me=bpy.data.meshes.new('h');me.from_pydata(v,[],[(0,i+1,(i+1)%m+1) for i in range(m)]);me.materials.append(M);o=link('h',me);o.matrix_world=Matrix.Translation(P)@Vector(nr).to_track_quat('Z','Y').to_matrix().to_4x4();return o
def dyr(t,P,nr,M,r=None,par=None):
    r=r or rn.uniform(.045,.075);g=[disk(r*2.1,M,.006,P,nr,13,.35),disk(r,dk_,.010,P,nr)]
    for o in g:
        if par: o.parent=par;o.matrix_parent_inverse=Matrix.Translation(-Vector(par['c']))
    HO.append((t,g));TOCH.append((t,tuple(P)))
for i in range(120):                                                  # стена
    t=mx_(.7,11.8,(i+rn.random())/120);x=rn.uniform(-6.6,6.6);z=rn.uniform(1.4,5.0);dyr(t,(x,11.44,z),(0,-1,0),wht)
for i in range(26): t=mx_(1.6,11.6,(i+rn.random())/26);dyr(t,(rn.uniform(-4,4),5.04 if i%5 else 5.04,rn.uniform(.15,.95)),(0,-1,0),shp)
for i in range(8): dyr(mx_(2,11,i/8),(rn.uniform(-3.9,3.9),11.12,rn.uniform(4.95,5.6)),(0,-1,0),kr_ if 0 else shp,.05,VYV)
HT=[]                                                                # дырки насквозь в столе: видны с обеих сторон
for i in range(22): t=mx_(1.6,11.5,(i+rn.random())/22);x=S0['x']+rn.uniform(-1.6,1.6);y=S0['y']+rn.uniform(-.55,.55);dyr(t,(x,y,.972),(0,0,1),shp,.045,TA);dyr(t,(x,y,.745),(0,0,-1),shp,.055,TA);HT.append((t,x,y))
DYB=[]                                                                # дыры от Бразилии справа и от ракеты слева
for x_,nr,z_,y_,R in((8.03,(-1,0,0),1.55,2.4,.62),(-8.03,(1,0,0),1.0,2.4,1.5)): DYB.append(disk(R*1.25,wht,.008,(x_,y_,z_),nr,22,.22));DYB.append(disk(R,dk_,.014,(x_,y_,z_),nr,22,.16))
AREK=[(T.VY+.06,(-7.8,2.4,1.),(7.,0,3.5,3.)),(T.VY+.47,(8.,2.4,1.6),(6.,-1,3.,2.5))]
OBR=[]
for t0,P_,V_ in AREK:
    for i in range(34): w=rn.uniform(.10,.34);o=box(0,0,0,w,w*.7,w*.5,rn.choice((zl,wht,der)),.01);OBR.append((o,t0,P_,V_,[rn.uniform(-1,1) for _ in range(6)]))
GRM=[o for o in novye(_NS['oruzh'],'granata')[0]];GRE=pust(GRM,(0,0,.84))
CV=dict(de=(.4,.08,.03),us=(.55,.25,.35),br=(.05,.50,.15),au=(.05,.10,.45),gb=(.4,.25,.4),**{'in':(.85,.50,.25)});PR={n:prok((.46 if n=='gb' else .44 if n=='de' else T.POL[n][2])*.93,CV[n]) for n in CV}
A1=area((0,0.5,5.3),(0,8,1),430,6,(1,.84,.62));area((0,-3.4,4.2),(0,8,1.5),75,4,(.75,.80,1));area((0,9,5.4),(0,11.4,3),330,5,(1,.75,.5));KF=area((-1,6.6,3.8),(-1.6,.6,.6),0,3,(1,.80,.62));NB=area((0,4,10),(0,6,0),0,8,(.75,.45,1))
KM=bpy.data.cameras.new('k');KM.sensor_width=36;KM.clip_end=300;CA=link('k',KM);s.camera=CA;CA.rotation_mode='QUATERNION'
nastr(.35,.25,.08);s.cycles.max_bounces=4;s.cycles.diffuse_bounces=2
def pad(t,t0,P,q,pol=.1,vx=1.2,vy=-1.4,vz=.8,w=7,g=9.8,otsk=.28):       # упасть: толчок, полёт, подскок, лежит
    d=t-t0
    if d<=0: return Matrix.Translation(P)
    h=P[2]-pol;v=vz*(.6+.6*abs(q[0]));T1=(v+math.sqrt(v*v+2*g*h))/g;e=min(d,T1);z=P[2]+v*e-g*e*e/2;v2=(g*T1-v)*otsk;T2=2*v2/g
    if d>T1: e2=min(d-T1,T2);z=pol+v2*e2-g*e2*e2/2
    k=min(d,T1+T2);u=k/(T1+T2);kr_n=round(w*(T1+T2)*q[1]/math.pi)*math.pi
    return Matrix.Translation((P[0]+vx*q[2]*k,P[1]+vy*(.5+.5*abs(q[3]))*k,z))@Matrix.Rotation(kr_n*u,4,'Y')@Matrix.Rotation(q[3]*1.4*u,4,'Z')
Q_=[[rn.uniform(-1,1) for _ in range(4)] for _ in range(40)]
def mt(o,M,out): o.rotation_mode='QUATERNION';o.matrix_world=M;out.append(o)
def stav(t,fr):
    out=[]
    for i,e in enumerate(WE):
        t0=T.PAD[i];k,x,z,sc=T.ORU[i];P=(x,11.12,z);sh=.05*S(t*40)*(t0-.25<t<t0);M=pad(t,t0,P,Q_[i],.12,1.2,-2.0-1.2*(i%3==0))
        if t<t0: M=Matrix.Translation(P)@Matrix.Rotation(sh,4,'Y')
        mt(e,M,out)
    for j,i,e in POLKI:
        t0=PT.get((j,i),99);d=max(0,t-t0);a=1.25*(1-math.exp(-d*4)*math.cos(d*9));mt(e,Matrix.Translation(e['c'])@Matrix.Rotation(a,4,'Y'),out)
    d=max(0,t-3.75);mt(VYV,Matrix.Translation(VYV['c'])@Matrix.Rotation(.20*(1-math.exp(-d*3)*math.cos(d*8)),4,'Y'),out)
    for n,(o,p,t0) in enumerate(PE): mt(o,pad(t,t0,p,Q_[n],1.2 if n%3 else .05,2.6,-2.2 if n%3==0 else .1,3.2,11),out)
    d=t-8.6;mt(KAS,Matrix.Translation((1.9,5.6,1.19+(.5*abs(math.sin(d*7))*math.exp(-d*4) if d>0 else 0)))@Matrix.Rotation(.35*ss_(t,8.6,8.8),4,'Z')@Matrix.Rotation(.0,4,'Y'),out)
    for i,(e,l) in enumerate(LP): mt(e,Matrix.Translation(e['c'])@Matrix.Rotation(.10*S(t*2.3+i)+.45*math.exp(-max(0,t-LT[i])*1.2)*S((t-LT[i])*5)*(t>LT[i]),4,'X')@Matrix.Rotation(.08*S(t*1.9+i*2),4,'Y')@Matrix.Translation((0,0,-9*ss_(t,T.KRY,T.KRY+.5) if i!=1 else 0)),out)
    pu=ss_(t,10.95,11.1)*(t<T.KRY);mt(PBAR,Matrix.Translation((2.35,1.7,5.7-.12*pu*abs(S(t*22))-(6 if t>T.KRY+.2 else 0))),out)
    for L in(RO,BL,DO):
        for n,(o,P,dl,q,pol) in enumerate(L):
            t0=T.KRY+dl
            tr_=.03*S(t*50+n)*(11.0<t<T.KRY)
            if L is DO:
                o.hide_render=t<T.KRY
                M=pad(t,t0,P,q,pol+.25*abs(q[0])*(1 if abs(P[1]-5.6)>.8 else 0)+(1.2 if abs(P[1]-5.6)<.7 and abs(P[0])<4.3 else 0),1.5,.4,1.5,6)
            elif t<t0: M=Matrix.Translation((P[0],P[1],P[2]+tr_))
            else:                                                     # большие: проваливаются и складываются у стен
                d=t-t0;fz=max(pol+.10*n%.5,P[2]-4.9*d*d);u=min(1,d/1.05);xx=P[0]
                if L is RO: xx=P[0]+(-1 if P[0]<0 else 1)*max(0,7.4-abs(P[0]))*.0;M=Matrix.Translation((xx,P[1],fz-(3.2 if d>1.02 and 0 else 0)))@Matrix.Rotation(q[0]*.5*u,4,'X')@Matrix.Rotation(q[1]*.6*u,4,'Y')@Matrix.Rotation(q[2]*.9*u,4,'Z')
                else: M=Matrix.Translation((P[0],P[1],fz))@Matrix.Rotation(q[1]*.32*u,4,'Y')@Matrix.Rotation(q[2]*.25*u,4,'Z')
            if t>=16.99 and L is not DO:                              # к новой сцене завал растащен к стенам
                sg=-1 if P[0]<0 else 1;n_=n%7
                if L is RO: M=Matrix.Translation((sg*(6.3+.25*n_/7),-2.6+1.9*n_,.16+.11*(n//7)))@Matrix.Rotation(q[2]*.5,4,'Z')@Matrix.Rotation(-sg*(.35+.25*abs(q[0])),4,'Y')
                else: M=Matrix.Translation((0,-3.4,.2)) if n==0 else Matrix.Translation((sg*0+(-1)**n*6.9,2.5+n*.5,.25+.3*(n//2)))@Matrix.Rotation(RX+q[0]*.06,4,'Z')
            mt(o,M,out)
    for o,t0,P_,V_,q in OBR:
        d=t-t0;o.hide_render=d<0
        if d<0: mt(o,Matrix.Translation((0,0,-30)),out);continue
        e=min(d,1.4);zz=P_[2]+q[0]*.6+(V_[2]+q[1]*2)*d-4.9*d*d;kk=min(d,.9);mt(o,Matrix.Translation((P_[0]+(1 if P_[0]<0 else -1)*(V_[0]*(.3+.7*abs(q[2])))*(1-math.exp(-1.5*e))/1.5,P_[1]+q[3]*V_[3]*(1-math.exp(-1.5*e))/1.5+q[0]*.6,max(.05,zz)))@Matrix.Rotation(q[4]*8*kk,4,'X')@Matrix.Rotation(q[5]*8*kk,4,'Z'),out)
    mt(GRE,Matrix.Translation((1.06,5.05,1.19+.004*S(t*60)*(t>33.2)))@Matrix.Rotation(.35,4,'Z')@Matrix.Rotation(.02*S(t*55)*(t>33.2),4,'Y') if t>30.5 else Matrix.Translation((0,0,-30)),out);d8=T.DE_(t);PR['de'].location=d8[:3];out.append(PR['de'])
    a=ss_(t,T.OPR,T.OPR+.30);a=a*(math.pi/2)*(1+.06*math.exp(-max(0,t-T.OPR-.3)*8)*S(max(0,t-T.OPR-.3)*25));dr=sum(.035*math.exp(-(t-q)*14) for q,_,_ in HT if q<=t<q+.4)
    c=Vector(TA['c']);mt(TA,Matrix.Translation(c+Vector((0 if t<16.99 else -4.6,.55*a/(math.pi/2)+dr,.0)))@Matrix.Rotation(a+dr*.6,4,'X'),out)
    for n,o in PR.items():
        if n=='de': continue
        x,y,z,*_=T.prod(t) if n=='gb' else T.geroy(n,t);o.location=(x,y,z);out.append(o)
    C,TT,fl=T.kam(t);v=Vector(C);CA.location=v;q=(Vector(TT)-v).to_track_quat('-Z','Y')
    if fr==0: stav.q=q
    elif stav.q.dot(q)<0: q=-q
    CA.rotation_quaternion=q;KM.lens=fl;out.append(CA);return out
S=math.sin;ss_=T.ss
def sost(t):
    for t0,g in HO: [setattr(o,'hide_render',t<t0) for o in g]
    for j,o in enumerate(DYB): o.hide_render=t<(T.VY+.47 if j<2 else T.VY+.06)
    m=0 if S(t*21)>0 else 1;kr,si=[k.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'] for k in KPM];kr.default_value,si.default_value=((9,.3) if m==0 else (.5,11))
    for i,q in enumerate(MG): q[0].data.energy,q[1].data.energy=((1500,0) if (m+i)%2==0 else (0,1500))
    fl=1+.8*(S(t*67)>.2)*T.ogon(t);[setattr(l.data,'energy',800*fl) for l in FR]
    for i,(M,(e,l)) in enumerate(zip(lm_,LP)): on=t<LT[i] and t<T.KRY or 0;M.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=10 if on else 0;l.data.energy=260 if on else 0
    KF.data.energy=230 if T.shot(t)==2 else 0;A1.data.energy=430;NB.data.energy=1100*ss_(t,T.KRY+.1,T.KRY+.7);A1.data.energy=430-170*ss_(t,T.KRY,T.KRY+.6)
json.dump(TOCH,open(GDR+'shop_dyr.json','w')) if (json:=__import__('json')) else 0
os.makedirs(AK[2],exist_ok=True)
import time
for f in range(A_,B__,STEP):
    p='%s/%05d'%(AK[2],f)
    if os.path.exists(p+'.npz'): continue
    t=f/T.FPS;tt=time.time();sost(t);d=.25/T.FPS;snyat(p,stav,t-d if T.shot(t-d)==T.shot(t) else t,t+d if T.shot(t+d)==T.shot(t) else t,None);print(f,round(time.time()-tt,1),flush=True)
