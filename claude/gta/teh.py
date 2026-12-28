# teh.py — 3D-техника GTA. python3.13 teh.py масштаб проб папка что угол,угол,… [мигалка 0|1]
# нос машины смотрит на −Y; угол 0 — спереди, 90 — нос вправо
import sys,os;sys.path.insert(0,'/home/claude/z');AR=sys.argv[:];sys.argv=AR[:1]+AR[1:3]+['x']
exec(open('/home/claude/z/lib3d.py').read().split('# ---- материалы')[0])
KTO=AR[4];ANG=[tuple(float(q) for q in (a+'p0').split('p')[:2]) for a in AR[5].split(',')];MIG=int(AR[6]) if len(AR)>6 else 0
FONT=bpy.data.fonts.load('/home/claude/f/a.ttf')
K=lambda n,c,r=.25,m=0.,**k:mat(n,c,r,m,**k)
E_=lambda n,c,e:mat(n,c,.4,em=c,es=e)
rez=K('rez',(.012,.012,.015),.62);chr_=K('chr',(.82,.84,.90),.10,1.);hrom2=K('hrom2',(.30,.31,.36),.22,1.);chern=K('chern',(.012,.012,.018),.35,coat=.6);mat_=K('matt',(.03,.03,.04),.6)
stek=K('stek',(.012,.018,.035),.03,.0,coat=1.);fara=E_('fara',(1,.92,.72),6);farb=K('farb',(.85,.90,1),.05,.2,coat=1.);stop_=E_('stop',(1,.03,.03),5);povo=E_('povo',(1,.38,.03),2.5)
kr=E_('kr',(1,.01,.03),2.2 if MIG==0 else .3);si=E_('si',(.01,.10,1),.35 if MIG==0 else 3.0);plafr=K('pr',(.6,.02,.03),.08,coat=1.);bel=K('bel',(.86,.87,.92),.22,coat=1.)
def smooth(o):
    for p in o.data.polygons:p.use_smooth=True
    return o
def loft(ST,M,sub=2,cap=True,cr=None):                               # сечения вдоль Y: [(y,[(x,z)…полупрофиль снизу вверх])]
    v=[];f=[];n=len(ST[0][1]);m=2*n-2
    for y,P in ST:
        ring=[(x,z) for x,z in P]+[(-x,z) for x,z in P[-2:0:-1]];v+=[(x,y,z) for x,z in ring]
    for j in range(len(ST)-1):
        for i in range(m): f.append((j*m+i,j*m+(i+1)%m,(j+1)*m+(i+1)%m,(j+1)*m+i))
    if cap: f+=[tuple(range(m))[::-1],tuple((len(ST)-1)*m+i for i in range(m))]
    me=bpy.data.meshes.new('lo');me.from_pydata(v,[],f);me.validate();me.materials.append(M);o=link('lo',me);me.shade_smooth() if hasattr(me,'shade_smooth') else smooth(o)
    if sub: q=o.modifiers.new('s','SUBSURF');q.levels=q.render_levels=sub
    return o
def cyl(x,y,z,r,w,M,ax='x',n=64,bev=0.):
    o=lathe(0,0,0,[(r,-w/2),(r,w/2)],M,n);o.location=(x,y,z);o.rotation_euler={'x':(0,math.pi/2,0),'y':(math.pi/2,0,0),'z':(0,0,0)}[ax]
    if bev: q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=3;q.limit_method='ANGLE'
    return o
def cut(o,*C):
    for c in C: q=o.modifiers.new('c','BOOLEAN');q.operation='DIFFERENCE';q.object=c;q.solver='EXACT';c.hide_render=True;c.hide_viewport=False
def T_(t,loc,rot,size,M,ext=.004):
    c=bpy.data.curves.new('t','FONT');c.body=t;c.font=FONT;c.size=size;c.extrude=ext;c.align_x='CENTER';c.align_y='CENTER';c.materials.append(M);o=link('t',c);o.location=loc;o.rotation_euler=rot;return o
def quad(P,M,th=.0):
    me=bpy.data.meshes.new('q');me.from_pydata(P,[],[tuple(range(len(P)))]);me.materials.append(M);o=link('q',me)
    if th: q=o.modifiers.new('t','SOLIDIFY');q.thickness=th;b=o.modifiers.new('b','BEVEL');b.width=min(.012,th*.4);b.segments=2
    return o
def koleso(x,y,r,w,sg,M=None,n=5,off=0):                              # шина с боковиной и протектором, диск со спицами
    z=r;P=[(r*.62,-w/2),(r*.80,-w/2),(r*.94,-w*.46),(r,-w*.34),(r,w*.34),(r*.94,w*.46),(r*.80,w/2),(r*.62,w/2)]
    o=lathe(0,0,0,P,rez,72);smooth(o);o.location=(x,y,z);o.rotation_euler=(0,math.pi/2,0);X=x+sg*w*.42
    d=lathe(0,0,0,[(r*.66,0),(r*.66,.03),(r*.60,.035),(r*.57,-.02),(r*.10,-.05)],M or hrom2,64);d.location=(X,y,z);d.rotation_euler=(0,sg*math.pi/2,0);smooth(d)
    cyl(X-sg*.05,y,z,r*.60,.04,mat_);cyl(X-sg*.03,y,z,r*.42,.02,hrom2)
    for i in range(n):
        a=i*6.2832/n+off;b=box(X+sg*.012,y+math.cos(a)*r*.34,z+math.sin(a)*r*.34,.05,r*.13,r*.56,M or chr_,.012);b.rotation_euler=(a-math.pi/2,0,0)
    cyl(X+sg*.02,y,z,r*.13,.07,chr_,bev=.01)
    for i in range(40): a=i*6.2832/40;t=box(x,y+math.cos(a)*r*.995,z+math.sin(a)*r*.995,w*.72,.018,.03,rez,.004);t.rotation_euler=(a-math.pi/2,0,0)
    if off>9: return
def arka(x,y,z,r,M,t=.032): return tube([(x,y+r*math.cos(a*math.pi/16),z+r*math.sin(a*math.pi/16)) for a in range(-1,18)],t,M)
def salon(B_,F,R_,G,ML,wB=.80,wR=.60):                                # кабина: стёкла, крыша, стойки. B_=(y низ лобового,z), F=(y,z) начало крыши, R_=(y,z) конец, G=(y,z) низ заднего
    pr=lambda w0,z0,w1,z1:[(0,z0-.10),(w0,z0-.10),(w0*.985,z0),((w0+w1)/2+.02,(z0+z1)/2),(w1,z1-.05),(w1*.86,z1),(0,z1+.02)]
    st=[];n=5
    lerp=lambda a,b,u:a+(b-a)*u
    for i in range(n+1): u=i/n;st.append((lerp(B_[0],F[0],u),pr(wB,B_[1],lerp(wB*.94,wR,u),lerp(B_[1]+.02,F[1],u**.92))))
    for i in range(1,4): u=i/4;st.append((lerp(F[0],R_[0],u),pr(wB,lerp(B_[1],G[1],u),wR,lerp(F[1],R_[1],u)+.03*math.sin(math.pi*u))))
    for i in range(n+1): u=i/n;st.append((lerp(R_[0],G[0],u),pr(wB,G[1],lerp(wR,wB*.92,u),lerp(R_[1],G[1]+.02,u**1.15))))
    g=loft(st,stek,1)
    rf=[(F[0]-.05,F[1]-.015),(F[0]+.12,F[1]+.02),((F[0]+R_[0])/2,(F[1]+R_[1])/2+.055),(R_[0]-.12,R_[1]+.025),(R_[0]+.08,R_[1]-.02)]
    loft([(y,[(0,z-.05),(wR*1.02,z-.055),(wR*1.05,z-.03),(wR*.90,z+.012),(0,z+.035)]) for y,z in rf],ML,2)
    for sg in(-1,1):
        tube([(sg*wB*.985,B_[0]-.02,B_[1]),(sg*(wB+wR)*.5,(B_[0]+F[0])/2,(B_[1]+F[1])/2+.03),(sg*wR*1.02,F[0],F[1]-.03)],.034,ML);tube([(sg*wR*1.02,R_[0],R_[1]-.03),(sg*(wB+wR)*.5,(G[0]+R_[0])/2,(G[1]+R_[1])/2+.03),(sg*wB*.985,G[0],G[1])],.042,ML)
        ym=(F[0]+R_[0])/2+.05;tube([(sg*wR*1.03,ym,F[1]-.01),(sg*(wB+wR)*.515,ym,(F[1]+B_[1])/2),(sg*wB*1.0,ym,B_[1])],.032,ML);tube([(sg*wR*1.03,F[0],F[1]-.03),(sg*wR*1.05,ym,F[1]+.005),(sg*wR*1.03,R_[0],R_[1]-.03)],.026,ML)
def kuzov(L,W_,ZB,S_,ML):                                             # S_: (y, ширина, низ, плечо, верх)
    pr=lambda w,b,s_,t:[(0,b),(w*.86,b),(w*.985,b+.07),(w,(b+s_)/2),(w*.985,s_-.02),(w*.93,s_+.045),(w*.74,t),(0,t+.025)]
    return loft([(y,pr(w,b,s_,t)) for y,w,b,s_,t in S_],ML,3)
def police():
    ML=K('lak',(.010,.012,.022),.18,coat=1.);T=ML.node_tree;k=T.links;b=T.nodes['Principled BSDF'];tc=nd(ML,'ShaderNodeTexCoord');sx=nd(ML,'ShaderNodeSeparateXYZ');k.new(tc.outputs['Object'],sx.inputs[0])
    def mr(o,a,c): q=nd(ML,'ShaderNodeMapRange');q.inputs['From Min'].default_value=a;q.inputs['From Max'].default_value=c;k.new(o,q.inputs[0]);return q.outputs[0]
    def mu(a,c): q=nd(ML,'ShaderNodeMath');q.operation='MULTIPLY';k.new(a,q.inputs[0]);k.new(c,q.inputs[1]);return q.outputs[0]
    m=mu(mr(sx.outputs[1],-.86,-.85),mr(sx.outputs[1],1.22,1.21));ab=nd(ML,'ShaderNodeMath');ab.operation='ABSOLUTE';k.new(sx.outputs[0],ab.inputs[0]);m=mu(m,mr(ab.outputs[0],.84,.845));mix=nd(ML,'ShaderNodeMix');mix.data_type='RGBA';mix.inputs[6].default_value=(.010,.012,.022,1);mix.inputs[7].default_value=(.84,.86,.92,1);k.new(m,mix.inputs[0]);k.new(mix.outputs[2],b.inputs['Base Color'])
    o=kuzov(5,1,0,[(-2.52,.70,.36,.56,.64),(-2.46,.84,.26,.62,.72),(-2.2,.94,.20,.68,.80),(-1.6,.985,.18,.74,.89),(-.95,.98,.18,.79,.965),(0,.98,.18,.82,.99),(1.1,.985,.18,.85,1.01),(1.75,.985,.19,.87,1.03),(2.25,.95,.24,.86,1.04),(2.46,.88,.32,.82,1.02),(2.52,.76,.42,.74,.93)],ML)
    Y=(-1.52,1.50);cut(o,*[cyl(sg*.98,y,.385,0.455,.56,mat_) for sg in(-1,1) for y in Y])
    for sg in(-1,1):
        for y in Y: koleso(sg*.85,y,.395,.30,sg);arka(sg*.975,y,.375,.45,ML);box(sg*.70,y,.45,.34,.86,.56,mat_,.02)
    salon((-.98,.955),(-.22,1.44),(.72,1.45),(1.62,1.02),ML)
    # лоб
    box(0,-2.47,.47,.98,.10,.20,chern,.03)
    for i in range(5): box(0,-2.525,.40+i*.036,.92,.02,.012,hrom2,.004)
    for sg in(-1,1):
        q=box(sg*.70,-2.40,.60,.36,.16,.12,farb,.045);q.rotation_euler=(.10,0,sg*.30);q=box(sg*.70,-2.468,.60,.29,.05,.055,fara,.02);q.rotation_euler=(0,0,sg*.30);q=box(sg*.74,-2.44,.40,.20,.06,.05,povo,.015);q.rotation_euler=(0,0,sg*.34)
        q=box(sg*.70,2.49,.80,.42,.06,.13,stop_,.03);q.rotation_euler=(0,0,-sg*.26);cyl(sg*.55,2.50,.33,.05,.16,chr_,'y')
        q=box(sg*1.05,-.66,1.02,.20,.11,.14,ML,.045);box(sg*1.05,-.602,1.02,.16,.01,.10,chr_,.004);box(sg*.965,-.66,.985,.10,.05,.04,ML,.01)
        for y in(-.02,.98): box(sg*.985,y,.80,.03,.20,.032,chr_,.012)
        for y in(-.88,.13,1.13): tube([(sg*.988,y,.28),(sg*1.002,y,.55),(sg*.985,y,.83)],.0065,mat_)
        tube([(sg*.93,-1.05,.24),(sg*.96,0,.225),(sg*.93,1.05,.24)],.045,chern)
        T_('POLICE',(sg*1.004,.13,.56),(math.pi/2,0,sg*math.pi/2),.40,K('sin',(.02,.05,.34),.3),.006)
        tube([(sg*.60,-1.02,.99),(sg*.30,-.92,1.02),(sg*.04,-.80,1.07)],.011,mat_)
        tube([(sg*.34,-2.50,.30),(sg*.34,-2.72,.32),(sg*.34,-2.74,.62),(sg*.33,-2.58,.76)],.035,chern)
    for z in(.36,.52,.68): tube([(-.46,-2.70+.10*(z>.6),z),(0,-2.76+.10*(z>.6),z),(.46,-2.70+.10*(z>.6),z)],.028,chern)
    T_('POLICE',(0,-1.62,.925),(math.radians(-5)+.0,0,0),.34,bel,.004);box(0,2.535,.56,.52,.02,.13,bel,.01);T_('B4LLS 1',(0,2.55,.56),(math.pi/2,0,math.pi),.11,mat_)
    # балка с маячками
    box(0,.16,1.535,1.10,.30,.05,chern,.02)
    for i,(x,w) in enumerate(((-.40,.28),(-.15,.18),(.15,.18),(.40,.28))): q=box(x,.16,1.60,w,.26,.10,kr if x<0 else si,.035)
    box(0,.16,1.60,.09,.24,.09,bel,.03);[box(sg*.42,.16,1.49,.05,.10,.09,mat_,.01) for sg in(-1,1)]
    tube([(.35,1.55,1.03),(.36,1.62,1.45),(.37,1.70,1.75)],.006,mat_);q=cyl(-.93,-.78,1.08,.06,.09,chr_,'y');return 1.75,5.4
def camo(n,c0,c1,sc=1.1,r=.42): return noise(mat(n,c0,r,.1,coat=.25),sc=sc,det=2,c0=c0,c1=c1,lo=.47,hi=.52)
def ploskost(P,x0,x1,M,bev=.03):                                      # профиль сбоку [(y,z)…] вытянут по X
    n=len(P);v=[(x0,y,z) for y,z in P]+[(x1,y,z) for y,z in P];f=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)]
    me=bpy.data.meshes.new('pl');me.from_pydata(v,[],f);me.validate();me.materials.append(M);o=link('pl',me)
    import bmesh;bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
    if bev: q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=4;q.limit_method='ANGLE';smooth(o);w=o.modifiers.new('w','WEIGHTED_NORMAL')
    return o
def minigan(x,y,z,an=0.,k=1.,up=0.):                                   # шестиствольный пулемёт, ствол на −Y
    e=link('mg',None);e.location=(x,y,z);e.rotation_euler=(up,0,an);e.scale=(k,)*3;gold=K('gold',(.95,.60,.12),.18,1.);L=[]
    L+=[cyl(.055*math.cos(i*1.0472),-.62,.055*math.sin(i*1.0472),.024,1.0,hrom2,'y',20) for i in range(6)]
    L+=[cyl(0,yy,0,.095,.05,chern,'y',40,.008) for yy in(-1.02,-.66,-.25)]+[cyl(0,.05,0,.13,.42,chern,'y',40,.02),box(.16,.08,-.02,.16,.30,.22,gold,.02),box(0,.34,0,.20,.22,.20,mat_,.03)]
    L+=[tube([(sg*.05,.42,0),(sg*.15,.52,.02),(sg*.15,.56,.14)],.02,mat_) for sg in(-1,1)]
    for i in range(9): u=i/8;L.append(cyl(.24+.10*math.sin(u*3),.08+.02*i,-.05-.34*u,.016,.10,gold,'y',12))
    for o in L: o.parent=e
    return e
def jeep():                                                           # джип банды: дуги, лебёдка, люстра, пулемёт в кузове
    ML=K('jl',(.93,.30,.015),.16,coat=1.);bk=chern;gold=K('gold',(.95,.60,.12),.18,1.)
    ploskost([(-2.05,.62),(-2.05,1.02),(-1.98,1.12),(-.72,1.20),(-.70,1.22),(2.05,1.22),(2.08,.66),(1.75,.56),(-1.8,.54)],-.80,.80,ML,.05)
    ploskost([(-.70,1.10),(-.70,1.34),(.55,1.34),(.55,.62),(-.62,.62)],-.86,.86,ML,.05);ploskost([(.60,.80),(.60,1.36),(2.08,1.36),(2.08,.80)],-.88,.88,ML,.05)
    q=box(0,1.33,1.30,1.50,1.30,.20,mat_,.02)
    for sg in(-1,1):
        ploskost([(-2.12,.98),(-2.02,1.08),(-.92,1.08),(-.62,.72),(-.62,.62),(-.78,.66),(-1.0,.98),(-1.95,.99),(-2.10,.80)],sg*.72,sg*1.12,bk,.03);ploskost([(.72,.62),(.72,.72),(.98,1.05),(1.94,1.05),(2.18,.75),(2.10,.70),(1.88,.95),(1.04,.95),(.84,.66)],sg*.72,sg*1.12,bk,.03)
        for y in(-1.46,1.44): koleso(sg*.90,y,.56,.40,sg,gold,6);box(sg*.62,y,.62,.24,.9,.6,mat_,.02)
        tube([(sg*.98,-.62,.46),(sg*1.02,0,.44),(sg*.98,.70,.46)],.05,bk);cyl(sg*.56,-2.07,.86,.165,.10,chr_,'y',bev=.01);cyl(sg*.56,-2.115,.86,.14,.05,fara,'y',bev=.02);cyl(sg*.98,-2.02,1.13,.055,.08,povo,'y',bev=.01);box(sg*.80,2.10,1.02,.13,.05,.24,stop_,.02)
        tube([(sg*.80,-.66,1.32),(sg*.74,-.44,1.92),(sg*.74,-.36,1.98)],.045,bk);tube([(sg*.74,-.40,1.98),(sg*.76,.2,2.02),(sg*.76,.56,1.98)],.045,bk);tube([(sg*.76,.52,1.98),(sg*.80,.60,1.7),(sg*.82,.62,1.30)],.045,bk);tube([(sg*.77,.56,1.94),(sg*.82,1.5,1.62),(sg*.82,2.0,1.36)],.040,bk)
        q=box(sg*1.02,-.60,1.50,.18,.08,.22,bk,.03);box(sg*1.02,-.556,1.50,.15,.01,.18,chr_,.004);box(sg*.89,-.30,1.05,.04,.18,.04,chr_,.01);T_('GANG',(sg*.868,-.04,.92),(math.pi/2,0,sg*math.pi/2),.30,bk,.008)
    for y in(-.40,.54): tube([(-.74,y,1.98),(0,y,2.02),(.74,y,1.98)],.045,bk)
    q=quad([(-.74,-.66,1.34),(.74,-.66,1.34),(.68,-.44,1.90),(-.68,-.44,1.90)],K('st2',(.25,.35,.45),.03,0,t=.85),.012)
    for i in range(5): cyl(-.56+i*.28,-.46,2.10,.105,.10,bk,'y',bev=.015);cyl(-.56+i*.28,-.515,2.10,.085,.02,fara,'y')
    for i in range(7): box(-.33+i*.11,-2.06,.86,.055,.05,.36,mat_,.02)
    box(0,-2.20,.58,1.90,.18,.20,bk,.04);cyl(0,-2.24,.72,.09,.44,hrom2,'x',bev=.01);tube([(-.62,-2.30,.60),(-.60,-2.40,.98),(0,-2.42,1.06),(.60,-2.40,.98),(.62,-2.30,.60)],.045,bk)
    for sg in(-1,1): box(sg*.40,-2.33,.55,.07,.05,.12,K('kr2',(.8,.02,.02),.3),.02)
    cyl(0,2.26,1.12,.40,.26,rez,'y',bev=.05);cyl(0,2.40,1.12,.24,.02,gold,'y');[cyl(sg*.34,.05,1.36,.0,.0,bk) for sg in()]
    for sg in(-1,1): box(sg*.36,.12,1.42,.50,.50,.16,mat_,.05);q=box(sg*.36,.40,1.68,.48,.14,.52,mat_,.05)
    cyl(0,1.30,1.62,.05,.60,hrom2,'z');minigan(0,1.30,2.02,0,1.25);q=box(0,1.12,2.02,.86,.03,.50,bk,.02);cut(q,cyl(0,1.12,2.02,.18,.2,bk,'y'))
    return 2.3,5.0
def tank():
    ML=camo('tk',(.055,.10,.030),(.16,.20,.065));dk=K('dk',(.045,.055,.035),.5,.3);zel=K('zel',(.10,.15,.05),.4,.1,coat=.2)
    ploskost([(-3.05,.92),(-2.30,1.42),(2.75,1.42),(3.05,1.10),(2.85,.55),(-2.55,.50)],-1.15,1.15,ML,.05)
    for sg in(-1,1):
        ploskost([(-3.15,1.05),(-2.85,1.30),(2.95,1.30),(3.15,1.05),(3.12,.98),(-3.12,.98)],sg*1.10,sg*1.86,ML,.03)
        for i in range(5): q=box(sg*1.87,-2.05+i*1.03,.98,.06,.98,.46,ML,.03);[cyl(sg*1.905,-2.05+i*1.03+dy,1.14,.025,.02,chr_,'x',12) for dy in(-.38,.38)]
        # гусеница: траки по овалу
        P=[];R=.44;y0,y1=-2.45,2.45;ln=y1-y0;per=2*ln+2*math.pi*R;N=78
        for i in range(N):
            d=i*per/N
            if d<ln: y,z,a=y0+d,.03,0
            elif d<ln+math.pi*R: q=(d-ln)/R;y,z,a=y1+math.sin(q)*R,.03+R-math.cos(q)*R,q
            elif d<2*ln+math.pi*R: y,z,a=y1-(d-ln-math.pi*R),.03+2*R,math.pi
            else: q=(d-2*ln-math.pi*R)/R;y,z,a=y0-math.sin(q)*R,.03+R+math.cos(q)*R,math.pi+q
            t=box(sg*1.48,y,z,.66,.135,.07,dk,.012);t.rotation_euler=(a,0,0);t=box(sg*1.48,y,z,.70,.03,.10,rez,.008);t.rotation_euler=(a,0,0)
        for i in range(6): y=-2.05+i*.82;cyl(sg*1.50,y,.44,.37,.50,rez,'x',48,.03);cyl(sg*1.77,y,.44,.27,.05,zel,'x',48,.02);cyl(sg*1.80,y,.44,.09,.06,chr_,'x',24,.01)
        for y in(y0,y1): cyl(sg*1.50,y,.50,.36,.52,zel,'x',12,.02);cyl(sg*1.78,y,.50,.20,.06,hrom2,'x',24,.01)
        q=box(sg*1.40,-3.02,1.12,.30,.10,.18,mat_,.03);cyl(sg*1.40,-3.08,1.12,.075,.05,fara,'y',bev=.01);box(sg*1.30,2.98,1.12,.20,.06,.10,stop_,.02);cyl(sg*.62,3.02,1.02,.11,.30,mat_,'y',bev=.02)
        for i in range(3): box(sg*1.48,.2+i*.72,1.38,.50,.56,.16,zel,.04)
    for i in range(7): q=box(-.72+i*.24,-2.62,1.20,.20,.34,.10,zel,.03);q.rotation_euler=(-.58,0,0)
    # башня
    tw=[(y,[(0,1.40),(w*.86,1.40),(w,1.50),(w*.985,1.80),(w*.80,1.80+h),(w*.5,1.86+h),(0,1.88+h)]) for y,w,h in((-1.35,.55,.06),(-1.15,.92,.16),(-.4,1.22,.26),(.6,1.25,.28),(1.35,1.10,.24),(1.62,.86,.10))];loft(tw,ML,2)
    cyl(0,-1.42,1.74,.30,.42,ML,'y',40,.05);cyl(0,-2.5,1.76,.125,2.3,zel,'y',48);cyl(0,-3.75,1.76,.105,1.0,zel,'y',48);cyl(0,-2.95,1.76,.175,.55,ML,'y',48,.03);cyl(0,-4.28,1.76,.17,.36,dk,'y',48,.02);cyl(0,-4.47,1.76,.085,.02,rez,'y');[box(sg*.17,-4.28,1.76,.03,.16,.12,rez,.004) for sg in(-1,1)]
    for sg in(-1,1): cyl(sg*.55,.30,2.18,.33,.12,zel,'z',48,.03);[box(sg*1.16,-.55+i*.17,1.74+.0*i,.16,.12,.12,mat_,.03) for i in range(4)]
    q=cyl(.55,.72,2.42,.32,.05,zel,'y',48,.02);minigan(-.55,.0,2.50,0,.8);cyl(-.55,.05,2.34,.04,.36,mat_,'z');[tube([(x,1.3,2.05),(x+.02,1.36,2.8),(x+.10,1.48,3.5)],.008,mat_) for x in(-.9,.85)]
    box(0,1.72,1.72,1.7,.34,.34,mat_,.03);[tube([(sg*1.26,-.3,1.90),(sg*1.32,.3,1.92),(sg*1.26,.95,1.90)],.02,mat_) for sg in(-1,1)]
    st=K('zv',(.92,.90,.82),.5)
    for sg in(-1,1):
        P=[];[P.append((sg*1.262,.35+(.26 if i%2==0 else .11)*math.sin(i*math.pi/5),1.66+(.26 if i%2==0 else .11)*math.cos(i*math.pi/5))) for i in range(10)];quad(P,st,.02)
    return 2.4,7.4
def heli():
    ML=K('hl',(.012,.018,.055),.16,coat=1.);bl=K('hb',(.86,.88,.94),.2,coat=1.);pr=lambda w,b,t:[(0,b),(w*.62,b+.02),(w,b+(t-b)*.30),(w*1.0,b+(t-b)*.58),(w*.80,b+(t-b)*.86),(0,t)]
    o=loft([(y,pr(w,b,t)) for y,w,b,t in((-2.60,.10,1.10,1.30),(-2.45,.42,.86,1.58),(-2.0,.74,.66,2.02),(-1.2,.95,.56,2.40),(-.2,1.0,.55,2.50),(.7,.96,.60,2.46),(1.5,.70,.85,2.28),(2.2,.36,1.30,2.02),(2.8,.24,1.50,1.92),(5.3,.15,1.72,1.96),(5.6,.08,1.78,1.90))],ML,3)
    g=loft([(y,pr(w,b,t)) for y,w,b,t in((-2.575,.16,1.12,1.36),(-2.44,.45,.98,1.62),(-2.0,.765,.94,2.055),(-1.35,.945,1.02,2.37),(-1.05,.975,1.06,2.44))],stek,3)
    for x in(-.32,.32): tube([(x,-2.50,1.10),(x*1.25,-2.05,1.98),(x*1.3,-1.10,2.43)],.026,ML)
    for sg in(-1,1):
        ploskost([(-.95,1.06),(-.95,2.12),(-.80,2.22),(.30,2.22),(.42,2.12),(.42,1.06)],sg*.93,sg*1.012,stek,.04)
        tube([(sg*1.0,-.27,1.06),(sg*1.03,-.27,1.6),(sg*.93,-.27,2.22)],.03,ML);T_('POLICE',(sg*1.035,-.25,.82),(math.pi/2,0,sg*math.pi/2),.34,bl,.012)
        tube([(sg*.98,-1.75,.10),(sg*.98,-1.55,-.02),(sg*.98,0,-.02),(sg*.98,1.65,-.02)],.05,hrom2)
        for y in(-1.0,.75): tube([(sg*.62,y,.66),(sg*.90,y,.42),(sg*.98,y,.0)],.04,hrom2)
        box(sg*.52,4.95,1.86,.80,.30,.05,ML,.02);box(sg*.92,4.98,1.86,.04,.46,.34,bl,.015);cyl(sg*.55,1.20,2.42,.15,.62,mat_,'y',bev=.03)
        cyl(sg*.55,-2.36,.98,.075,.05,fara,'y',bev=.01)
    ploskost([(5.0,1.86),(5.55,2.86),(5.88,2.90),(5.80,1.84),(5.55,1.30),(5.35,1.34)],-.04,.04,ML,.02);loft([(y,pr(w,2.30,t)) for y,w,t in((-.95,.20,2.50),(-.6,.42,2.74),(.4,.46,2.82),(1.2,.30,2.62),(1.6,.12,2.44))],ML,2)
    cyl(0,-.05,2.98,.06,.55,chr_,'z');cyl(0,-.05,3.18,.17,.12,mat_,'z',bev=.03)
    dk=K('disk',(.75,.80,.95),.5);b=dk.node_tree.nodes['Principled BSDF'];b.inputs['Alpha'].default_value=.10;c=cyl(0,-.05,3.24,3.9,.008,dk,'z',96);c.visible_shadow=False
    lop=K('lop',(.10,.10,.13),.4);lop.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.42
    for a in(.35,.35+math.pi/2,.55,.55+math.pi/2,.15,.15+math.pi/2): q=box(0,0,3.24,7.7,.20,.02,lop,0);q.location=(0,-.05,3.24);q.rotation_euler=(0,0,a)
    c=cyl(.16,5.62,2.42,.62,.01,dk,'x',64);[setattr(box(.16,5.62,2.42,.02,.10,1.2,lop,0),'rotation_euler',(a,0,0)) for a in(.4,1.9)]
    minigan(1.22,-.9,.62,0,1.1);box(1.10,-.85,.66,.30,.16,.10,mat_,.02);cyl(-.30,-1.9,.55,.17,.20,mat_,'z',bev=.03);cyl(-.30,-1.98,.44,.12,.06,fara,'z')
    box(0,-.7,.55,.30,.12,.08,kr,.03);box(0,.5,.55,.30,.12,.08,si,.03);return 3.3,7.6
def super_():                                                         # красный суперкар банды, верх открыт
    ML=K('rl',(.62,.004,.012),.13,coat=1.);bk=chern;kozh=K('kozh',(.10,.02,.045),.45,coat=.3)
    o=kuzov(5,1,0,[(-2.42,.78,.24,.42,.46),(-2.36,.92,.16,.46,.51),(-2.05,1.02,.13,.60,.66),(-1.45,1.08,.12,.80,.83),(-.90,1.05,.12,.77,.84),(-.2,.99,.12,.72,.83),(.8,1.02,.12,.77,.87),(1.45,1.08,.13,.84,.93),(2.05,1.05,.20,.86,.95),(2.32,.98,.30,.84,.92),(2.38,.86,.40,.78,.86)],ML)
    Y=(-1.45,1.45);cut(o,*[cyl(sg*1.02,y,.37,.45,.60,mat_) for sg in(-1,1) for y in Y],box(0,.05,.95,1.52,1.70,.72,mat_,.12))
    box(0,.05,.52,1.60,1.76,.10,mat_,.02);[box(sg*.79,.05,.72,.06,1.70,.34,kozh,.02) for sg in(-1,1)];box(0,-.80,.74,1.5,.10,.20,bk,.03);box(0,.02,.66,.22,1.4,.24,bk,.04)
    for sg in(-1,1):
        for y in Y: koleso(sg*.90,y,.375,.34,sg,chr_,7);box(sg*.70,y,.45,.30,.92,.54,mat_,.02);arka(sg*1.045,y,.37,.45,bk,.022)
        q=ploskost([(.10,.60),(.10,1.02),(.24,1.10),(.40,1.06),(.44,.60)],sg*.40-.25,sg*.40+.25,kozh,.06);ploskost([(.12,.78),(.10,1.00),(.13,1.0),(.16,.78)],sg*.40-.16,sg*.40+.16,K('stz',(.75,.05,.08),.4),.02);box(sg*.40,-.12,.62,.50,.60,.14,kozh,.05)
        q=box(sg*.66,-2.20,.60,.46,.10,.05,fara,.018);q.rotation_euler=(.12,sg*.20,sg*.42);q=box(sg*.70,-2.33,.27,.44,.14,.16,bk,.03);q.rotation_euler=(0,0,sg*.30)
        q=ploskost([(-1.35,.865),(-1.02,.875),(-1.02,.84),(-1.35,.83)],sg*.44-.13,sg*.44+.13,bk,.004)
        q=box(sg*1.02,.72,.62,.10,.50,.24,bk,.04);q=box(sg*1.10,-.62,.92,.22,.12,.12,ML,.045);box(sg*.98,-.62,.86,.10,.05,.03,bk,.01);box(sg*.62,2.37,.74,.44,.05,.05,stop_,.015);[cyl(sg*(.24+.14*i),2.40,.40,.055,.16,chr_,'y',bev=.01) for i in(0,1)]
        box(sg*.72,2.12,1.06,.05,.20,.26,bk,.015);box(sg*1.04,2.16,1.22,.03,.42,.20,ML,.015);tube([(sg*1.02,-1.0,.16),(sg*1.04,0,.15),(sg*1.02,1.0,.16)],.045,bk)
        tube([(sg*.80,-.86,.80),(sg*.66,-.42,1.16)],.028,bk)
    q=ploskost([(1.98,1.17),(1.96,1.21),(2.10,1.225),(2.38,1.26),(2.38,1.235)],-1.04,1.04,ML,.008)
    tube([(-.66,-.42,1.16),(0,-.46,1.19),(.66,-.42,1.16)],.028,bk);quad([(-.80,-.86,.81),(.80,-.86,.81),(.66,-.42,1.16),(-.66,-.42,1.16)],K('ls',(.55,.75,.95),.02,0,t=.92),.008)
    box(0,-2.40,.26,1.0,.08,.14,bk,.03);box(0,-2.36,.155,1.36,.22,.05,bk,.02);box(0,-2.455,.35,.52,.02,.12,bel,.01);T_('B4LLS',(0,-2.47,.35),(math.pi/2,0,0),.115,mat_)
    c=lathe(0,0,0,[(.155,-.012),(.18,-.012),(.18,.012),(.155,.012)],bk,48,cap=False);c.location=(.40,-.62,.94);c.rotation_euler=(1.1,0,0);box(.40,-.62,.94,.30,.03,.04,bk,.01,(1.1,0,0))
    for i in range(6): q=box(0,1.22+i*.13,.905+i*.006,1.0-.03*i,.06,.03,bk,.01);q.rotation_euler=(.5,0,0)
    return 1.35,5.0
def oruzh(k):                                                         # оружие, ствол на −Y, центр на высоте 1
    gold=K('gold',(.95,.60,.12),.18,1.);der=noise(K('der',(.35,.12,.03),.35,coat=.6),scale=(1,.2,1),sc=14,c0=(.16,.05,.015),c1=(.48,.18,.05));zel=K('zelb',(.10,.17,.05),.38,coat=.4);kra=K('krb',(.80,.03,.02),.3,coat=.5)
    c_=lambda y,z,r,w,M,b=.006:cyl(0,y,1+z,r,w,M,'y',40,b);b_=lambda y,z,w,d,h,M,rx=0,bv=.012,x=0:box(x,y,1+z,w,d,h,M,bv,(rx,0,0) if rx else None)
    if k=='bazuka':
        c_(.05,0,.085,1.30,zel);c_(-.62,0,.10,.12,chern);c_(.74,0,.12,.20,chern);c_(.20,0,.098,.34,der);c_(-.25,0,.094,.05,gold);c_(.45,0,.094,.05,gold);b_(-.18,-.17,.05,.07,.22,chern,-.25);b_(.10,-.17,.05,.07,.20,chern,-.2);b_(-.05,.13,.05,.22,.08,chern);cyl(0,-.17,1.13,.03,.02,fara,'y');lathe(0,-.66,1,[(.0,-.34),(.05,-.26),(.115,-.10),(.115,.0),(.05,.08)],kra,40).rotation_euler=(-math.pi/2,0,0)
        return 1.75
    if k=='raketa':
        lathe(0,-.35,1,[(.0,.34),(.05,.28),(.115,.12),(.115,.0),(.06,-.08)],kra,40).rotation_euler=(math.pi/2,0,0);c_(.05,0,.055,.66,zel);c_(-.12,0,.062,.04,gold);c_(.40,0,.07,.08,chern)
        for a in range(4): q=b_(.34,0,.012,.18,.34,chern,0,.004);q.rotation_euler=(0,a*math.pi/4 if a<2 else 0,0)
        return 1.25
    if k=='avtomat':
        b_(0,0,.06,.40,.10,chern);c_(-.42,.015,.016,.50,hrom2);c_(-.36,.05,.02,.26,chern);c_(-.70,.015,.026,.08,chern);b_(-.24,.005,.075,.24,.075,der);b_(.36,-.05,.05,.36,.10,der,.12,.02);b_(.12,-.13,.045,.07,.17,der,.30);b_(-.04,-.17,.042,.09,.17,gold,-.10);b_(-.10,-.27,.042,.09,.17,gold,-.30);b_(-.62,.07,.012,.03,.09,chern);b_(-.02,.065,.03,.30,.03,mat_)
        return 1.35
    if k=='pistol':
        b_(-.05,.05,.075,.46,.10,gold);b_(-.03,-.02,.07,.38,.05,chern);b_(.12,-.14,.07,.12,.24,chern,-.22,.02);c_(-.28,.05,.028,.03,mat_);tube([(0,-.02,.97),(0,-.08,.90),(0,.04,.89),(0,.07,.95)],.012,chern);[b_(.10+i*.022,.05,.08,.008,.085,mat_,0,.001) for i in range(4)]
        return .85
    if k=='granata':
        o=ball(0,0,1,.13,zel,(1,1,1.25));[tube([(.133*math.cos(a)*math.cos(q),.133*math.sin(a)*math.cos(q),1+.166*math.sin(q)) for a in [i*.3927 for i in range(17)]],.007,chern) for q in(-.55,-.18,.18,.55)];cyl(0,0,1.18,.05,.07,chern,'z',32,.008);b_(-.09,.13,.035,.02,.20,hrom2,-.25);tube([(.05,.02,1.20),(.12,.03,1.24),(.16,.03,1.18),(.10,.03,1.13),(.05,.02,1.18)],.011,gold)
        return .55
    minigan(0,.25,1,0,1.);[b_(yy,-.16,.05,.07,.20,chern) for yy in(.18,)];b_(-.05,.17,.05,.34,.04,chern);b_(-.20,.12,.04,.04,.10,chern);b_(.10,.12,.04,.04,.10,chern);return 1.9
MD=dict(police=police,jeep=jeep,tank=tank,heli=heli);MD['super']=super_
for k_ in('bazuka','raketa','avtomat','pistol','granata','minigan'): MD[k_]=(lambda q:lambda:(2.174,oruzh(q)))(k_)
ORU=KTO in('bazuka','raketa','avtomat','pistol','granata','minigan')
def svet():
    W=bpy.data.worlds.new('w');s.world=W;W.use_nodes=True;T=W.node_tree;k=T.links;b=T.nodes['Background'];tc=T.nodes.new('ShaderNodeTexCoord');sx=T.nodes.new('ShaderNodeSeparateXYZ');r=T.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.48;e[0].color=(.02,.012,.035,1);e[1].position=1;e[1].color=(.10,.05,.30,1)
    for p,c in((.51,(1.,.42,.20)),(.58,(.95,.16,.42)),(.72,(.36,.09,.50))): q=e.new(p);q.color=(*c,1)
    mr=T.nodes.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=-1;k.new(tc.outputs['Generated'],sx.inputs[0]);k.new(sx.outputs[2],mr.inputs[0]);k.new(mr.outputs[0],r.inputs[0]);k.new(r.outputs[0],b.inputs[0]);b.inputs[1].default_value=.75
def lampa(loc,to,e,sx,sy,c,par):
    L_=bpy.data.lights.new('a','AREA');L_.energy=e;L_.shape='RECTANGLE';L_.size=sx;L_.size_y=sy;L_.color=c;o=link('a',L_);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();o.parent=par;o.visible_camera=False;return o
FAR=dict(police=1.6,jeep=1.7,tank=1.75,heli=1.75,granata=2.6,super=1.6).get(KTO,1.6)
if __name__=='__main__':
    hh,ll=MD[KTO]();svet();piv=link('p',None);H_=hh*.46
    lampa((-5,-5,5),(0,0,.7),620,5,2.2,(1,.93,.86),piv);lampa((6,-2.5,3.2),(0,0,.7),520,1.2,5,(.25,.75,1),piv);lampa((-6,2.5,2.6),(0,0,.7),520,1.2,5,(1,.20,.55),piv);lampa((0,6,4.5),(0,0,1),520,6,1.5,(1,.62,.35),piv);lampa((0,0,8),(0,0,0),260,3,6,(.85,.80,1),piv)
    C=bpy.data.cameras.new('c');C.sensor_width=36;C.lens=50;cam=link('c',C);s.camera=cam;cam.parent=piv;D=ll*FAR;ZC=H_+.06*D if ORU else 1.35;cam.location=(0,-D,ZC);cam.rotation_euler=(Vector((0,0,H_))-Vector((0,-D,ZC))).to_track_quat('-Z','Y').to_euler()
    bpy.data.objects.remove(link('x',None));gr=box(0,0,-.05,60,60,.1,K('pol',(.03,.022,.045),.22),0);gr.visible_camera=False
    s.render.film_transparent=True;s.render.resolution_x,s.render.resolution_y=1400,800;s.render.resolution_percentage=int(SC*100);c=s.cycles;c.samples=SPP;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.use_adaptive_sampling=True;c.adaptive_threshold=.04;c.max_bounces=6;c.sample_clamp_indirect=4;c.caustics_reflective=c.caustics_refractive=False
    s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.55;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.use_persistent_data=True;os.makedirs(AR[3],exist_ok=True)
    from mathutils import Matrix
    if ORU: gr.location.z=-3
    for a,p in ANG: c_=Matrix.Translation((0,0,H_));piv.matrix_world=c_@Matrix.Rotation(math.radians(-p),4,'X')@Matrix.Rotation(math.radians(-a),4,'Z')@c_.inverted();cam.location=(0,-D*(1.85 if p else 1),ZC);gr.hide_render=bool(p);s.render.filepath='%s/%s_%03d%s_%d.png'%(AR[3],KTO,int(a)%360,'p%03d'%p if p else '',MIG);bpy.ops.render.render(write_still=True)
