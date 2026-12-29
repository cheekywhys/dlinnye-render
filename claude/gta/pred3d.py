# pred3d.py — крупные 3D-предметы. Запуск как teh.py: масштаб проб папка что углы
import sys
_s=open('/home/claude/gta/teh.py').read();_i=_s.index("if __name__=='__main__':");exec(_s[:_i])
def sejf():                                                           # сейф на колёсиках, дверь спереди (−Y)
    b=K('sb',(.20,.24,.32),.28,.6,coat=.6);b2=K('sb2',(.09,.11,.16),.35,.6);gd=K('gd',(1,.66,.18),.16,1.)
    box(0,0,1.05,1.9,1.7,1.9,b,.10);box(0,-.86,1.05,1.62,.10,1.62,b2,.06);box(0,-.93,1.05,1.40,.10,1.40,b,.05)
    for sg in(-1,1):
        for z in(.5,1.6): cyl(-.80,-.90,z,.09,.30,gd,'z',32,.02)
        for z in(.25,1.85): box(sg*.90,0,z,.16,1.76,.12,gd,.03);box(0,sg*.0-.0,z,1.96,.12,.14,gd,.03)
    for a in range(5): q=box(.0,-1.06,1.10,.07,.06,.86,chr_,.02);q.rotation_euler=(0,a*math.pi/5,0)
    c=lathe(0,0,0,[(.30,-.03),(.36,-.03),(.36,.03),(.30,.03)],chr_,64,cap=False);c.location=(0,-1.08,1.10);c.rotation_euler=(math.pi/2,0,0);cyl(0,-1.07,1.10,.13,.12,gd,'y',48,.02)
    cyl(.46,-1.0,1.62,.13,.08,hrom2,'y',48,.01);[box(.46+.10*math.cos(i*.785),-1.045,1.62+.10*math.sin(i*.785),.012,.01,.012,bel,0) for i in range(8)]
    for x in(-.62,.62):
        for z in(.42,1.70): cyl(x,-.985,z,.045,.05,gd,'y',24,.01)
    box(0,.2,2.03,.9,.12,.08,hrom2,.02);[box(sg*.40,.2,2.0,.10,.12,.12,hrom2,.02) for sg in(-1,1)];T_('BANK',(0,.87,1.10),(math.pi/2,0,math.pi),.52,gd,.02);T_('$',(.97,0,1.05),(math.pi/2,0,math.pi/2),1.0,gd,.02);T_('$',(-.97,0,1.05),(math.pi/2,0,-math.pi/2),1.0,gd,.02)
    for x in(-.7,.7):
        for y in(-.6,.6): cyl(x,y,.10,.10,.09,rez,'x',32,.02)
    return 2.05,2.6
def bus():                                                            # городской автобус, нос −Y
    ye=K('bye',(.98,.56,.04),.22,coat=1.);wt=K('bwt',(.90,.88,.84),.25,coat=1.);sal=E_('bsa',(1,.72,.40),.75)
    loft([(y,[(0,.42),(w*.92,.42),(w,.55),(w,1.5),(w*.99,2.75),(w*.90,3.0),(w*.6,3.10),(0,3.12)]) for y,w in((-5.35,1.12),(-5.25,1.22),(-5.0,1.26),(0,1.27),(5.0,1.26),(5.25,1.22),(5.32,1.12))],ye,2)
    for sg in(-1,1):
        box(sg*1.265,0,1.12,.03,10.1,.16,wt,.01);box(sg*1.265,0,.92,.03,10.1,.05,chern,.01)
        for i in range(7): y=-3.35+i*1.28;box(sg*1.262,y,1.98,.05,1.16,1.02,chern,.05);box(sg*1.27,y,1.98,.05,1.04,.90,sal if i%3 else stek,.05)
        for yy in(-4.45,):
            box(sg*1.262,yy,1.62,.05,.96,2.1,chern,.04);[box(sg*1.272,yy+q*.23,1.66,.05,.40,1.92,stek,.03) for q in(-1,1)]
        for y in(-3.0,3.0): cyl(sg*.96,y,.50,.62,.50,mat_);koleso(sg*1.12,y,.50,.32,sg,hrom2,8);arka(sg*1.25,y,.50,.60,chern,.05)
        T_('CITY BUS',(sg*1.275,1.0,2.76),(math.pi/2,0,sg*math.pi/2),.30,chern,.01)
    box(0,-5.33,1.95,2.16,.08,1.30,stek,.08);box(0,-5.36,2.80,1.7,.08,.30,chern,.04);T_('NO WHERE',(0,-5.42,2.80),(math.pi/2,0,0),.25,E_('tab',(1,.55,.08),6));box(0,-5.36,.60,2.3,.16,.30,chern,.06)
    for sg in(-1,1): [cyl(sg*.86+q,-5.37,.98,.12,.08,fara,'y',32,.01) for q in(-.14,.14)];box(sg*1.42,-5.2,2.3,.12,.10,.42,chern,.04);[box(sg*.95,5.34,1.0+k*.24,.26,.06,.18,stop_,.03) for k in range(2)]
    box(0,5.33,2.1,1.9,.06,.9,stek,.06);box(0,0,3.16,1.3,3.0,.20,wt,.06);box(0,3.2,3.16,1.1,1.6,.24,wt,.06)
    return 3.2,10.8
def ponch():                                                          # гигантский пончик с крыши, стоит колесом; дырка вдоль Y
    te=noise(K('te',(.80,.45,.16),.55),sc=3,c0=(.55,.26,.08),c1=(.92,.58,.24),bump=.12);gl=K('gl',(1,.18,.48),.12,coat=1.);R,r=1.30,.74
    me=lathe(0,0,0,[(R+r*math.cos(a),r*.86*math.sin(a)) for a in[i*6.28318/48 for i in range(49)]],te,96,cap=False);me.location=(0,0,2.04);me.rotation_euler=(math.pi/2,0,0)
    v=[];f=[];n=160;m=16                                             # глазурь с потёками на передней половине
    for i in range(n):
        a=i*6.28318/n;ou=1.28+.16*math.sin(a*7)+.10*math.sin(a*11+1);inn=1.30+.12*math.sin(a*5+2)
        for j in range(m+1): q=math.pi/2+(-ou+(ou+inn)*j/m);rr_=r*1.035;x=R+rr_*math.cos(q);z=rr_*.86*math.sin(q);v.append((x*math.cos(a),-z,2.04+x*math.sin(a)))
    for i in range(n):
        for j in range(m): a=i*(m+1)+j;b=((i+1)%n)*(m+1)+j;f.append((a,b,b+1,a+1))
    q=bpy.data.meshes.new('gz');q.from_pydata(v,[],f);q.materials.append(gl);o=link('gz',q);smooth(o);z_=o.modifiers.new('s','SOLIDIFY');z_.thickness=.05;z_.offset=1
    rn=random.Random(5);cs=[K('pc%d'%i,c,.25,coat=.8) for i,c in enumerate(((1,.85,.1),(.1,.75,1),(.98,.98,.95),(.35,.95,.35),(1,.45,.05)))]
    for i in range(130): a=rn.uniform(0,6.283);q=math.pi/2+rn.uniform(-.95,.95);R2=r*1.10;x=R+R2*math.cos(q);z=R2*.86*math.sin(q);t=cyl(x*math.cos(a),-z,2.04+x*math.sin(a),.035,.20,cs[i%5],'z',12,.012);t.rotation_euler=(rn.uniform(-.4,.4),rn.uniform(0,3.1),0)
    return 4.08,4.1
def bochka():
    rd=K('bk',(.85,.05,.03),.30,.2,coat=.7);ye=K('by',(1,.72,.05),.35);cyl(0,0,.62,.40,1.20,rd,'z',64,.03)
    for z in(.06,.42,.84,1.20): o=lathe(0,0,z,[(.40,-.03),(.425,-.02),(.425,.02),(.40,.03)],rd,64,cap=False)
    for a in range(4):
        an=a*math.pi/2;g=[box(math.sin(an)*.405,-math.cos(an)*.405,.63,.36,.02,.36,ye,.01,(0,math.pi/4,an))];T_('!',(math.sin(an)*.425,-math.cos(an)*.425,.63),(math.pi/2,0,an),.36,chern,.01)
    cyl(.18,0,1.24,.07,.06,chern,'z',24,.01);return 1.25,1.5
def fonar():                                                          # уличный фонарь, выбитый из асфальта
    tube([(0,0,0),(0,0,4.6),(0,-.4,5.2),(0,-1.4,5.3)],.075,chern);cyl(0,0,.15,.20,.30,chern,'z',32,.03);box(0,-1.4,5.24,.30,.80,.10,E_('lf',(1,.75,.42),8),.03);return 5.4,5.6
def larek():                                                          # тележка с хот-догами
    rd=K('lr',(.92,.10,.10),.3,coat=.8);wt=K('lw',(.94,.92,.86),.4);box(0,0,.95,1.1,2.0,.80,rd,.06);box(0,0,1.40,1.16,2.1,.08,hrom2,.02);[koleso(sg*.62,y,.38,.12,sg,hrom2,8) for sg in(-1,1) for y in(-.6,.6)]
    tube([(0,0,1.4),(0,0,2.6)],.04,hrom2)
    for i in range(12): a=i*math.pi/6;quad([(0,0,3.02),(1.25*math.cos(a),1.25*math.sin(a),2.55),(1.25*math.cos(a+math.pi/6),1.25*math.sin(a+math.pi/6),2.55)],rd if i%2 else wt,.02)
    for sg in(-1,1): T_('HOT DOGS',(sg*.57,0,.98),(math.pi/2,0,sg*math.pi/2),.40,wt,.01)
    for i in range(4): cyl(0,-.7+i*.42,1.50,.07,.30,K('sos',(.70,.16,.06),.3,coat=.6),'x',24,.06);cyl(0,-.7+i*.42,1.46,.10,.24,K('bul',(.90,.60,.24),.5),'x',24,.08)
    return 3.0,3.2
MD.update(sejf=sejf,bus=bus,ponch=ponch,bochka=bochka,fonar=fonar,larek=larek);FAR=dict(sejf=2.4,bus=1.55,ponch=2.85,bochka=2.5,fonar=2.75,larek=2.75).get(KTO,1.6);ORU=False
exec(_s[_i:].replace("if __name__=='__main__':","if 1:"))
