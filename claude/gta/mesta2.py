# mesta2.py — новые места миссий 1–4. python3.13 mesta2.py масштаб проб файл место
_m=open('/home/claude/gta/mesta.py').read();exec(_m[:_m.index("if Q=='moyka':")])
from mathutils import Matrix
exec(_m[_m.index('def voda('):_m.index('def nebo2(')])
_t=open('/home/claude/gta/teh.py').read();_o=_t[_t.index('def smooth(o):'):_t.index('def police():')];_or=_t[_t.index('def oruzh(k):'):_t.index('MD=dict(')];_mg=_t[_t.index('def minigan('):_t.index('def jeep():')];_kk=_t[_t.index("K=lambda n,c"):_t.index('def smooth(o):')]
MIG=0
def orujie(k,x,y,z,sc=1.,yaw=0.,roll=0.):                             # настоящая модель оружия на стену: ствол вправо
    exec(_kk+_o+_mg+_or,globals());a=set(s.collection.objects);oruzh(k);nw=[o for o in s.collection.objects if o not in a];bpy.context.view_layer.update();M_=Matrix.Translation((x,y,z))@Matrix.Rotation(roll,4,'Y')@Matrix.Rotation(math.pi/2+yaw,4,'Z')@Matrix.Scale(sc,4)@Matrix.Translation((0,0,-1))
    for o in nw:
        if o.parent is None: o.matrix_world=M_@o.matrix_world
rn=random.Random(3)
def kirpstena(y,x0,x1,zt,M,dy=None):                                  # кирпичная стена, dy(x,z)=True — кирпича нет
    z=0;j=0
    while z<zt:
        u=x0-(j%2)*.22
        while u<x1:
            if not(dy and dy(u+.21,z+.09)): box(u+.21,y+rn.uniform(-.012,.012),z+.09,.43,.16,.17,M,0)
            u+=.46
        z+=.2;j+=1
if Q in('bank','bank_d'):
    D_=Q=='bank_d';st=noise(mat('kam',r=.55),sc=1.4,c0=(.42,.36,.38),c1=(.70,.62,.60),bump=.18,bd=.02);st2=noise(mat('kam2',r=.6),sc=2.,c0=(.26,.22,.27),c1=(.44,.38,.42),bump=.15,bd=.02);gd=mat('gd',(1,.62,.16),.45,.35)
    box(0,-6,-.05,60,26,.1,road,0);box(0,8.6,.06,60,5.6,.24,walk,.03);box(0,5.75,.08,60,.24,.28,kerb,.03);[box(-24+k*6,-2.2,.012,3,.18,.02,line,0) for k in range(9)]
    for k in range(4): box(0,8.4+k*.42,.24+k*.17,15.-k*.5,.9,.17,st,.02)
    dyra=(lambda x,z:(x/3.5)**2+((z-2.2)/2.9)**2<1+.14*math.sin(x*4+z*3)+.10*math.sin(z*7)) if D_ else None
    kirpstena(12,-9,9,8.6,st2,dyra) if D_ else box(0,12.2,4.3,18,.5,8.6,st2,.02)
    for x in(-7.2,-4.6,4.6,7.2)+(() if D_ else(-1.9,1.9)): lathe(x,10.4,.86,[(.62,0),(.62,.22),(.46,.34),(.43,.5),(.40,5.4),(.46,5.5),(.62,5.66),(.62,5.9)],st,40);[tube([(x+.43*math.cos(a*.5236),10.4+.43*math.sin(a*.5236),1.4),(x+.405*math.cos(a*.5236),10.4+.405*math.sin(a*.5236),6.2)],.030,st2) for a in range(12)]
    box(0,10.9,7.2,17.6,2.8,.75,st,.05);box(0,10.9,7.75,18.2,3.2,.24,st,.04);v=[(-9,9.4,7.9),(9,9.4,7.9),(0,9.4,10.7),(-9,12,7.9),(9,12,7.9),(0,12,10.7)];me=bpy.data.meshes.new('fr');me.from_pydata(v,[],[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2),(0,3,4,1)]);me.materials.append(st);link('fr',me);box(0,9.44,7.2,7.6,.12,1.0,dark,.03);txt('BANK',(0,9.34,7.2),(RX,0,0),1.35,NEON['ye'],.06);lathe(0,9.34,9.05,[(.72,0),(.72,.10),(.60,.14)],gd,48,rot=(RX,0,0));txt('$',(0,9.12,9.05),(RX,0,0),1.05,dark,.05)
    for x in(-5.9,5.9): box(x,11.9,3.4,1.5,.1,3.4,E('bw%d'%x,(1,.72,.38),1.4),.02);[box(x+q,11.82,3.4,.07,.06,3.4,dark,0) for q in(-.74,0,.74)];box(x,11.82,3.4,1.5,.06,.07,dark,0)
    if not D_: [box(sg*.86,11.9,2.35,1.66,.18,3.7,mat('dvb',(.30,.13,.05),.35,.1,coat=.5),.04) for sg in(-1,1)];[lathe(sg*.25,11.78,2.3,[(.09,0),(.09,.08)],gd,24,rot=(RX,0,0)) for sg in(-1,1)]
    else:
        box(0,20,3.2,17,.3,7,noise(mat('vn',r=.6),sc=1,c0=(.50,.22,.08),c1=(.85,.45,.18)),0);box(0,16,.7,17,8,.1,st,0);area((0,14.5,6.2),(0,19,1),1500,4,(1,.45,.12));area((0,13,2.5),(0,-6,0),1300,3,(1,.42,.12))
        for i in range(120): a=rn.uniform(0,6.28);q=rn.uniform(.4,1)**.6;w=rn.uniform(.12,.55);box(5.2*q*math.cos(a),7.2+4.*q*math.sin(a),.22+w*.3,w,w*.8,w*.7,st2 if i%3 else st,.03,(rn.uniform(0,3),rn.uniform(0,3),rn.uniform(0,3)))
        for sg,an in((-1,1.2),(1,-1.05)): lathe(sg*3.1,7.6,.75,[(.43,0),(.42,2.3)],st,40,rot=(math.pi/2-.05,0,an));lathe(sg*2.1,10.4,.86,[(.62,0),(.62,.22),(.46,.34),(.43,.5),(.42,1.2)],st,40)
        for i in range(40): box(rn.uniform(-6,6),rn.uniform(-1,7),.09,.34,.17,.01,mat('dl%d'%(i%2),(.30,.62,.32),.6),0,(rn.uniform(-.2,.2),rn.uniform(-.2,.2),rn.uniform(0,3)))
    for sg in(-1,1): build(sg,10,1,1,1,0,40) if 0 else None;W_=WALLS[1 if sg<0 else 3];box(sg*15.2,14,6,11.6,5,12,W_,.05);quads([[(sg*15.2-4.6+j*2.4,11.46,2+i*2.7),(sg*15.2-3.1+j*2.4,11.46,2+i*2.7),(sg*15.2-3.1+j*2.4,11.46,3.7+i*2.7),(sg*15.2-4.6+j*2.4,11.46,3.7+i*2.7)] for i in range(4) for j in range(4)],WM[sg>0]);[box(sg*15.2,11.42,1.6+i*2.7,11.4,.2,.1,NEON[['pink','cy'][sg>0]],0) for i in(1,4)];palm(sg*10.2,7.2,7.4,2+(sg>0));lamp(sg*12.6,6.6,sg)
    flam(-8.4,7.0,.18,1.1);area((0,-3,9),(0,10,3),1900,7,(1,.62,.66));area((-9,2,6),(0,11,3),900,4,(.35,.55,1));cam((0,-9.6,1.75),(0,10,4.0),25);shot(.35,.55)
if Q in('dvor','dvor2'):
    D_=Q=='dvor2';bw_=noise(mat('bwd',r=.8),sc=6,c0=(.13,.05,.07),c1=(.38,.15,.15),bump=.4,bd=.02);pl_=plitka('dp',(.42,.32,.38),(.30,.22,.30),.55,'xy',.22);box(0,3,-.05,44,34,.1,pl_,0)
    dyra=(lambda x,z:(x/2.7)**2+((z-1.2)/2.5)**2<1+.16*math.sin(x*5+z*4)) if D_ else None;kirpstena(14,-19,19,5.2,bw_,dyra);[box(sg*11.4,14.2,2.6,15.6,.2,5.1,dark,0) for sg in(-1,1)] if D_ else box(0,14.2,2.6,38.4,.2,5.1,dark,0);D_ and box(0,14.2,4.6,8,.2,1.1,dark,0);box(0,14,5.3,38.6,.5,.22,walk,.03);[tube([(-19+k*.55,14,5.4),(-18.7+k*.55,13.9,5.75),(-18.4+k*.55,14.1,5.4)],.018,steel) for k in range(70)]
    if D_: area((0,17,2.6),(0,0,1),1500,2,(1,.55,.75));box(0,17.5,2.4,11,.3,4.6,mat('nochd',(.10,.03,.16),.8,em=(.35,.06,.40),es=.5),0);[box(rn.uniform(-3.8,3.8),rn.uniform(8.5,13.4),.12,.43,.2,.17,bw_,.01,(rn.uniform(0,3),rn.uniform(0,3),rn.uniform(0,3))) for i in range(90)]
    # граффити и неон
    for tx,x,z,c,sz in(('OUR TURF',-6.9,3.0,'pink',1.35),('NO!  OURS',9.4,3.0,'cy',1.35)): txt(tx,(x,13.86,z),(RX,.05 if x<0 else -.06,0),sz,mat('gr_'+c,{'pink':(1,.10,.45),'cy':(.05,.75,1)}[c],.5,em={'pink':(1,.06,.4),'cy':(.04,.7,1)}[c],es=.55),.01)
    # бассейн справа
    box(9.2,4.6,.03,8.4,7.4,.10,white,.05);box(9.2,4.6,.06,7.6,6.6,.12,voda('dv',(.01,.45,.66),(.10,.95,1.0),.03,.6),0);area((9.2,4.6,.4),(9.2,4.6,4),260,5,(.10,.85,1));tube([(5.5,7.4,0),(5.5,7.4,1.0),(5.9,7.4,1.0),(5.9,7.4,.0)],.04,chrome)
    # вилла слева, диван, ящики, музыка
    vm=noise(mat('vil',r=.6),sc=1,c0=(.75,.40,.46),c1=(.95,.58,.60),bump=.05);box(-14.5,8.5,3.2,7,8,6.4,vm,.08);box(-14.5,8.5,6.5,7.6,8.6,.3,white,.05);quads([[(-10.97,5.2+k*2.7,.4),(-10.97,7.2+k*2.7,.4),(-10.97,7.2+k*2.7,3.2),(-10.97,5.2+k*2.7,3.2)] for k in range(2)]+[[(-17.4+k*2.4,4.47,.5),(-15.6+k*2.4,4.47,.5),(-15.6+k*2.4,4.47,3.1),(-17.4+k*2.4,4.47,3.1)] for k in range(3)],shopmat('vo',(1,.55,.25)));box(-14.5,4.4,3.5,7.4,.12,.10,NEON['or'],0)
    kr_=mat('div',(.55,.03,.12),.5);box(-7.6,11.4,.45,3.4,1.1,.5,kr_,.12);box(-7.6,11.9,.95,3.4,.4,.9,kr_,.14);[box(-7.6+q,11.4,.75,.4,1.1,.55,kr_,.10) for q in(-1.6,1.6)]
    for x,z in((5.6,.7),(5.6,2.0),(7.0,.7)): box(x,12.6,z,1.3,1.0,1.25,dark,.06);lathe(x,12.08,z,[(.46,0),(.44,.05),(.16,.14),(0,.08)],mat('dn%d%d'%(x*10,z*10),(.10,.10,.14),.3,.4),32,rot=(RX,0,0));lathe(x,12.06,z,[(.50,0),(.50,.04)],NEON['pink'],32,rot=(RX,0,0),cap=False)
    for i in range(27): u=i/26;ball(-18+36*u,11.5,5.4-1.3*math.sin(math.pi*((u*3)%1)),.10,E('gir%d'%(i%4),[(1,.75,.35),(1,.25,.5),(.3,.8,1),(.5,1,.4)][i%4],8))
    [tube([(-18+36*(k+j/12)/3,11.5,5.5-1.3*math.sin(math.pi*j/12)) for j in range(13)],.012,dark) for k in range(3)]
    for x,y,h,q in((-10.2,12.6,7.6,1),(3.6,13,8.2,2),(13.8,11.6,7.8,3),(-3.9,13.0,7.2,4)): palm(x,y,h,q)
    rn=random.Random(21)
    for k in range(-9,10): h=rn.uniform(9,19);x=k*5+rn.uniform(-1.5,1.5);w=rn.uniform(3.4,4.6);box(x,46,h/2,w,4,h,WALLS[k%6],0);quads([[(x-w/2+.5+j*1.1,43.95,4+i*1.7),(x-w/2+1.2+j*1.1,43.95,4+i*1.7),(x-w/2+1.2+j*1.1,43.95,5+i*1.7),(x-w/2+.5+j*1.1,43.95,5+i*1.7)] for i in range(int((h-5)/1.7)) for j in range(int((w-1)/1.1))],WM[k%2])
    flam(12.9,9.4,.05,1.2);area((0,3,8.5),(0,9,0),1300,8,(1,.60,.55));area((-7,-2,6),(0,8,1),800,5,(.45,.55,1));cam((0,-8.6,2.15),(0,10,2.75),23);shot(.40,.6)
if Q in('ruzh','ruzh2'):
    D_=Q=='ruzh2';fl_=plitka('rf',(.40,.16,.10),(.70,.58,.46),1.0,'xy',.10);der=noise(mat('dr',r=.4,coat=.4),scale=(1,1,6),sc=2.5,c0=(.14,.05,.02),c1=(.36,.16,.07),bump=.1);zl=noise(mat('zl',r=.6),sc=1,c0=(.05,.16,.15),c1=(.09,.25,.22));gd=mat('gd',(1,.62,.16),.18,1.)
    box(0,5,-.05,18,18,.1,fl_,0);box(0,11.6,3,18,.3,6.2,zl,0);[box(sg*8.2,5,3,.3,18,6.2,zl,0) for sg in(-1,1)];box(0,11.4,.6,18,.12,1.2,der,.02)
    if not D_: box(0,5,6.0,18,18,.2,der,0);[box(0,k*2.6-2,5.8,17,.35,.35,der,.04) for k in range(6)];[(tube([(x,4.6,5.8),(x,4.6,4.75)],.02,dark),lathe(x,4.6,4.35,[(.46,0),(.16,.34),(.05,.42)],gd,40,cap=False),ball(x,4.6,4.42,.15,E('lmp',(1,.80,.50),16))) for x in(-4.4,0,4.4)]
    else: [box(rn.uniform(-7.6,7.6),rn.uniform(0,10),.10+rn.uniform(0,.12),rn.uniform(.5,2.2),.22,.10,der,.01,(rn.uniform(-.2,.2),rn.uniform(-.2,.2),rn.uniform(0,3))) for i in range(34)];[box(sg*(8.0-rn.uniform(0,.5)),-1+k*1.4,5.9,.8,.4,.3,der,.02,(0,rn.uniform(-.5,.5),0)) for sg in(-1,1) for k in range(8)]
    # стена с оружием
    for z in(1.95,3.0,4.05): box(0,11.36,z-.42,12.6,.16,.07,der,.01);box(0,11.40,z-.46,12.6,.04,.05,NEON['or'],0)
    for i,(k,x,z,sc) in enumerate((('avtomat',-5.0,4.1,1.35),('minigan',-2.5,4.12,1.05),('bazuka',.4,4.12,1.05),('avtomat',2.9,4.1,1.35),('bazuka',5.2,4.12,.95),('pistol',-5.5,3.05,1.35),('bazuka',-3.5,3.05,1.1),('avtomat',-.9,3.05,1.4),('minigan',1.6,3.05,1.05),('pistol',3.6,3.05,1.35),('avtomat',5.3,3.05,1.3),('minigan',-4.8,2.0,1.05),('pistol',-2.7,2.0,1.35),('pistol',-1.5,2.0,1.35),('avtomat',.6,2.0,1.35),('raketa',2.5,2.0,1.2),('raketa',4.1,2.0,1.2),('pistol',5.6,2.0,1.35))): orujie(k,x,11.18,z,sc)
    # стойка с выпечкой
    box(0,5.6,.55,8.4,1.1,1.1,der,.05);box(0,5.5,1.14,8.8,1.4,.10,noise(mat('mr',r=.12,coat=.6),sc=2,c0=(.75,.70,.66),c1=(.95,.92,.88)),.03);[box(-3.4+k*1.7,5.02,.55,1.4,.05,.75,zl,.03) for k in range(5)]
    for x in(-3.4,3.4):                                              # печенье под стеклом
        lathe(x,5.5,1.19,[(.55,0),(.55,.05),(.10,.08)],white,40);[lathe(x+.26*math.cos(a*1.26)*(a<5),5.5+.26*math.sin(a*1.26)*(a<5),1.27+.07*(a>4)*(a-4),[(.15,0),(.16,.03),(.13,.07)],mat('pech',(.72,.42,.16),.7),20) for a in range(9)]
    box(1.9,5.6,1.42,.70,.5,.46,mat('kss',(.75,.12,.10),.3,coat=.6),.06);box(1.9,5.42,1.76,.5,.08,.24,dark,.03);txt('$9.99',(1.9,5.36,1.76),(RX,0,0),.17,NEON['gr'],.01)
    box(0,11.2,5.28,8.6,.14,.92,dark,.04);txt('GUNS & BISCUITS',(0,11.08,5.28),(RX,0,0),.78,NEON['pink'],.04)
    for sg in(-1,1):                                                 # окна на улицу и бочки с патронами
        box(sg*8.02,4.6,2.7,.06,4.6,2.7,E('okr%d'%sg,(.35,.12,.75) if sg<0 else (1,.25,.45),1.1),.02);[box(sg*7.98,4.6+q,2.7,.08,.10,2.7,der,.01) for q in(-2.3,-.77,.77,2.3)];box(sg*7.98,4.6,2.7,.08,4.6,.10,der,.01)
        lathe(sg*6.6,8.6,0,[(.42,0),(.52,.45),(.42,.9)],der,40);[lathe(sg*6.6,8.6,z,[(.50,-.03),(.51,.03)],steel,40,cap=False) for z in(.22,.68)];[lathe(sg*6.6+rn.uniform(-.28,.28),8.6+rn.uniform(-.28,.28),.88,[(.05,0),(.05,.22),(.0,.32)],gd,12) for k in range(14)]
    flam(5.9,10.6,0,1.1);area((0,2,5.4),(0,8,1),620 if not D_ else 260,6,(1,.84,.62));area((0,-5,4),(0,8,1.5),420,5,(1,.82,.74));area((0,9,5.4),(0,11.4,3),420,5,(1,.75,.5));D_ and area((0,4,10),(0,6,0),1500,8,(.75,.40,1));cam((0,-4.4,1.95),(0,10,2.65),24);shot(.25,.55 if D_ else .1,D_)
