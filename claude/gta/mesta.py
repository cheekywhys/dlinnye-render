# mesta.py — места глав 1–3 (Блендер). python3.13 mesta.py масштаб проб файл место
import sys;sys.path.insert(0,'/home/claude/gta');AM=sys.argv[:]
src=open('/home/claude/gta/gorod.py').read();src=src[:src.index("if VID=='pered':")]
sys.argv=[AM[0],AM[1],AM[2],'/tmp/x','nope','0','0'];exec(src)
Q=AM[4];RX=math.pi/2
def shot(ex=.4,ws=.3,skyon=True):
    setup(ex,ws)
    if not skyon: W=s.world.node_tree;[W.links.remove(l) for l in list(W.links) if l.to_node.name=='Background' and l.to_socket.name=='Color'];W.nodes['Background'].inputs[0].default_value=(.30,.40,.55,1)
    s.cycles.adaptive_threshold=.05;s.cycles.max_bounces=6;s.cycles.diffuse_bounces=3;s.render.filepath=AM[3];bpy.ops.render.render(write_still=True)
def plit(n,c0,c1,sc=2.2,ro=.15):                                     # плитка со швами
    M=mat(n,c0,ro,coat=.4);T=M.node_tree;k=T.links;b=T.nodes['Principled BSDF'];g=nd(M,'ShaderNodeNewGeometry');br=nd(M,'ShaderNodeTexBrick');br.offset=0;br.inputs['Scale'].default_value=sc;br.inputs['Brick Width'].default_value=.5;br.inputs['Row Height'].default_value=.5;br.inputs['Mortar Size'].default_value=.012;br.inputs['Color1'].default_value=(*c0,1);br.inputs['Color2'].default_value=(*c1,1);br.inputs['Mortar'].default_value=(c0[0]*.35,c0[1]*.35,c0[2]*.4,1)
    return M,g,br,k,b
def plitka(n,c0,c1,sc=2.2,ax='xy',ro=.15):
    M,g,br,k,b=plit(n,c0,c1,sc,ro);sx=nd(M,'ShaderNodeSeparateXYZ');cx=nd(M,'ShaderNodeCombineXYZ');k.new(g.outputs['Position'],sx.inputs[0]);k.new(sx.outputs['XYZ'.index(ax[0].upper())],cx.inputs[0]);k.new(sx.outputs['XYZ'.index(ax[1].upper())],cx.inputs[1]);k.new(cx.outputs[0],br.inputs['Vector']);k.new(br.outputs['Color'],b.inputs['Base Color']);return M
steel=mat('steel',(.55,.57,.62),.22,.9);white=mat('white',(.82,.84,.86),.35);chrome=mat('chr',(.8,.8,.85),.08,1.)
def sun(e,rot,c,a=.03):
    L_=bpy.data.lights.new('sun','SUN');L_.energy=e;L_.color=c;L_.angle=a;o=link('sun',L_);o.rotation_euler=rot;return o
def flam(x,y,z=0,k=1.,fl=1):                                         # спрятанный фламинго
    pk=mat('pkf',(1,.18,.45),.35,coat=.6,em=(1,.12,.4),es=.35);tube([(x,y,z),(x,y,z+.62*k)],.018*k,dark);ball(x,y,z+.80*k,.20*k,pk,(1.35,.7,.85));tube([(x-fl*.18*k,y,z+.88*k),(x-fl*.36*k,y,z+1.05*k),(x-fl*.24*k,y,z+1.25*k),(x-fl*.30*k,y,z+1.42*k),(x-fl*.42*k,y,z+1.40*k)],.045*k,pk);ball(x-fl*.42*k,y,z+1.40*k,.07*k,pk);box(x-fl*.50*k,y,z+1.36*k,.10*k,.04*k,.05*k,dark,.01)
if Q=='moyka':                                                      # тоннель автомойки, вид навстречу машине
    fl=noise(mat('mf',(.1,.15,.2),.05,coat=.8),sc=1.4,c0=(.03,.07,.11),c1=(.08,.16,.22),bump=.12,bd=.01);wt=plitka('wt',(.10,.42,.55),(.14,.52,.62),3.,'yz');box(0,6,-.05,14,30,.1,fl,0)
    for sg in(-1,1):
        box(sg*4.6,6,2.6,.3,30,5.4,wt,0)
        for z,c in((.9,'pink'),(3.9,'cy'),(4.6,'ye')): box(sg*4.40,6,z,.05,30,.09,NEON[c],0)
        for k in range(5):
            y=-1+k*3.6;box(sg*4.2,y,2.5,.35,.35,5,steel,.05);tube([(sg*4.0,y,.4),(sg*3.7,y,1.5),(sg*3.7,y,3.5),(sg*3.9,y,4.8)],.07,chrome);[lathe(sg*3.66,y,.9+j*.55,[(.07,0),(.03,.16)],mat('noz',(1,.7,.1),.3),12,rot=(0,-sg*RX,0)) for j in range(5)]
        box(sg*4.35,9,2.2,.06,3.2,1.5,dark,.04);txt('FOAM' if sg<0 else 'SHINE',(sg*4.28,9,2.2),(RX,0,-sg*RX),1.15,NEON['pink' if sg<0 else 'ye'])
    box(0,6,5.35,9.4,30,.3,dark,0)
    for k in range(5): y=-1+k*3.6;box(0,y,4.95,8.6,.45,.35,steel,.06);[box(x,y+.05,4.72,.9,.22,.06,E('lm',(.75,.92,1),7),.02) for x in(-2.6,0,2.6)]
    box(0,20.6,2.6,9.4,.3,5.4,wt,0);box(0,20.4,2.1,5.4,.1,4.2,E('vyh',(1,.38,.55),1.2),.02);box(0,20.3,4.6,5,.12,.7,dark,.03);txt('ENTRANCE',(0,20.2,4.6),(RX,0,0),.62,NEON['gr'])
    for sg in(-1,1): tube([(sg*2.4,-6,.06),(sg*2.4,20,.06)],.06,mat('rel',(1,.75,.05),.4))
    flam(-3.6,8.2,0,.9);area((0,0,4.6),(0,4,0),300,3,(.7,.92,1));area((0,9,4.6),(0,12,0),260,3,(1,.55,.85));area((0,-5,3),(0,6,1),160,3,(.8,.95,1))
    cam((0,-5.4,1.75),(0,9,2.2),24);shot(.25,.2)
if Q=='vyezd':                                                      # выезд из мойки: вывеска, ночь
    box(0,6,-.05,40,40,.1,road,0);box(0,14,3.2,22,3,6.4,WALLS[1],.1);box(0,12.45,2.2,6.0,.2,4.4,dark,.02);box(0,12.4,2.1,5.4,.1,4.1,E('v',(.25,.75,1),.9),.02)
    for k in range(13): box(-2.7+k*.45,12.2,2.5,.40,.05,3.5,mat('sh%d'%(k%2),[(.9,.15,.45),(.95,.85,.9)][k%2],.5),.02,(0,0,.1*(-1)**k))
    for sg in(-1,1): box(sg*3.2,12.2,2.4,.4,.6,4.8,steel,.06);box(sg*3.2,11.85,2.4,.12,.06,4.8,NEON['pink'],0);palm(sg*8,9,6.6,2+(sg>0));lamp(sg*9,6,sg);[quads([[(sg*(4.6+j*2.1)-.8,12.44,1.2),(sg*(4.6+j*2.1)+.8,12.44,1.2),(sg*(4.6+j*2.1)+.8,12.44,2.9),(sg*(4.6+j*2.1)-.8,12.44,2.9)] for j in range(3)],WM[0])]
    box(0,12.3,5.5,8.2,.3,1.5,dark,.06);txt('CAR WASH',(0,12.1,5.5),(RX,0,0),1.45,NEON['cy']);[box(0,12.12,5.5+q,8.3,.08,.07,NEON['pink'],0) for q in(-.8,.8)]
    for k in range(9): ball(-5.4+k*1.35,12.0,6.9+.35*math.sin(k*1.9),.32+.12*math.sin(k*2.3),mat('bub',(.6,.9,1),.05,coat=1.,em=(.3,.8,1),es=.5))
    box(5.7,9.8,.55,1.0,.7,1.1,mat('kassa',(.95,.75,.1),.4),.06);box(5.7,9.4,.85,.7,.06,.3,NEON['gr'],.01);txt('$12',(5.7,9.33,.42),(RX,0,0),.42,dark,.01);flam(-6.4,10.5,0,.95)
    area((0,8,6),(0,9,0),500,4,(1,.45,.75));area((-5,2,5),(0,10,1),420,3,(.4,.7,1));cam((0,-3.2,1.75),(0,12,2.7),25);shot(.35,.35)
if Q=='bolnica':                                                    # больничный коридор-приёмная
    fl=plitka('bf',(.72,.80,.80),(.60,.72,.74),.8,'xy',.08);wl=noise(mat('bw',r=.6),sc=1.2,c0=(.42,.66,.66),c1=(.52,.76,.74),bump=.04);lo=mat('blo',(.10,.38,.42),.4);box(0,6,-.05,16,26,.1,fl,0);box(0,14,2.4,16,.3,5,wl,0);box(0,6,4.75,16,26,.2,white,0);box(0,13.82,.6,16,.06,1.2,lo,0)
    for sg in(-1,1): box(sg*7.2,6,2.4,.3,26,5,wl,0);box(sg*7.03,6,.6,.06,26,1.2,lo,0);box(sg*7.0,6,1.24,.10,26,.12,steel,.02)
    for y in(1,6,11): [box(x,y,4.62,2.6,.6,.06,E('lb',(.95,1,1),5),.01) for x in(-3.4,3.4)]
    for sg,x in((-1,-2.1),(1,2.1)): box(x,13.7,1.7,1.9,.12,3.4,steel,.05);box(x,13.6,2.3,.9,.06,1.1,E('okno%d'%x,(.55,.85,1),.7),.03);box(x-sg*.7,13.58,1.5,.08,.1,.7,chrome,.02)
    box(0,13.6,4.0,4.8,.15,.75,mat('zn',(.85,.06,.10),.4,em=(1,.03,.06),es=.8),.05);txt('EMERGENCY',(0,13.48,4.0),(RX,0,0),.62,E('zt',(1,1,1),2.4))
    box(-4.9,9.2,.62,2.5,1.2,1.25,white,.08);box(-4.9,8.55,.62,2.4,.06,.9,lo,.03);txt('PAY HERE',(-4.9,8.48,.66),(RX,0,0),.44,E('ph',(1,.8,.2),1.6),.02);box(-5.3,9.1,1.55,.75,.06,.5,dark,.03,(-.15,0,.1))
    for k in range(4): x=2.8+k*1.05;box(x,11.6,.55,.92,.85,.10,mat('st',(.95,.45,.12),.45),.04);box(x,12.0,1.05,.92,.10,.95,mat('st2',(.95,.45,.12),.45),.04,(-.12,0,0));[tube([(x+q,11.4,0),(x+q,11.4,.5)],.03,steel) for q in(-.35,.35)]
    box(4.3,13.7,2.75,2.7,.14,1.0,dark,.04);
    tube([(-6.2,6.0,0),(-6.2,6.0,2.1)],.04,chrome);ball(-6.0,6.0,1.85,.18,mat('kap',(.75,.9,1),.1,t=.4),(1,.5,1.4));lathe(5.9,8.0,0,[(.35,0),(.45,.7)],mat('gor',(.65,.28,.15),.7),24)
    for a in range(11): tube([(5.9,8,.6),(5.9+.5*math.cos(a*.57),8+.5*math.sin(a*.57),1.3),(5.9+1.0*math.cos(a*.57),8+1.0*math.sin(a*.57),1.25-.05*(a%3))],.05,leaf2)
    flam(-3.35,12.9,0,.95);area((0,1,4.4),(0,5,0),260,4,(.95,1,1));area((0,9,4.4),(0,11,0),240,4,(.9,1,1));area((0,-5,3),(0,8,1),160,4,(1,.92,.85));cam((0,-4.6,1.7),(0,11,2.0),25);shot(.0,.35,False)
if Q=='doroga':                                                     # улица с лежачим полицейским, статично, на закате
    street(0,2);box(0,17,.05,13.4,.9,.26,mat('sb',(.95,.72,.05),.5),.12);[box(-6+k*1.2,17,.07,.55,.92,.27,dark,.10) for k in range(11)];cam((0,0,1.9),(0,40,3.2),24);shot(.3,.55)
if Q=='krysha':                                                     # вид с высоты для полёта: крыши и улица вниз
    street(-1,3);cam((1.5,-26,24),(0,48,13),22);shot(.4,.6)

wood=noise(mat('wd',r=.6),scale=(1,1,6),sc=3,c0=(.16,.08,.04),c1=(.36,.20,.11),bump=.2,bd=.01);sand=noise(mat('sand',r=.9),sc=2.2,c0=(.72,.50,.30),c1=(.92,.70,.46),bump=.5,bd=.05)
def voda(n,c0,c1,ro=.04,b=.35): return noise(mat(n,c0,ro,coat=1.),sc=1.1,c0=c0,c1=c1,bump=b,bd=.05)
def nebo2(P):                                                       # другое время суток: полоски неба
    def f(W):
        T=W.node_tree;k=T.links;b=T.nodes['Background'];tc=T.nodes.new('ShaderNodeTexCoord');sx=T.nodes.new('ShaderNodeSeparateXYZ');r=T.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=P[0][0];e[0].color=(*P[0][1],1);e[1].position=P[-1][0];e[1].color=(*P[-1][1],1)
        for p,c in P[1:-1]: q=e.new(p);q.color=(*c,1)
        k.new(tc.outputs['Generated'],sx.inputs[0]);k.new(sx.outputs[2],r.inputs[0]);k.new(r.outputs[0],b.inputs[0])
    return f
if Q=='zapravka':                                                   # пустая заправка на рассвете, дорога вдаль
    sky=nebo2([(0,(1,.62,.36)),(.06,(1,.42,.38)),(.18,(.62,.34,.52)),(.45,(.22,.26,.52)),(1,(.08,.12,.34))]);dr=noise(mat('dr',r=.7),sc=1.5,c0=(.10,.085,.10),c1=(.20,.17,.18),bump=.15,bd=.01)
    box(0,40,-.1,160,140,.12,sand,0);box(2.4,50,-.03,5.2,120,.06,dr,0);[box(2.4,2+k*4,.01,.14,1.8,.01,line,0) for k in range(22)];box(-3.2,8,-.02,9,12,.08,dr,0)
    box(-4.4,9.5,4.3,8.0,5.4,.5,white,.08);box(-4.4,6.78,4.3,8.1,.08,.30,mat('kra',(.85,.12,.12),.4),.02);txt('LAST GAS',(-4.4,6.70,4.32),(RX,0,0),.42,E('lg',(1,.85,.5),2.2),.02);[box(-4.4+q,9.5,2,.28,.28,4.2,steel,.03) for q in(-3,3)]
    for q in(-1.2,1.2): box(-4.4+q,9.2,.95,.8,.55,1.7,mat('kol%d'%(q>0),(.85,.14,.12),.35),.10);box(-4.4+q,8.90,1.35,.56,.04,.42,E('eq',(1,.85,.55),1.2),.02);tube([(-4.0+q,8.95,1.3),(-3.85+q,8.7,.7),(-3.95+q,8.8,.35)],.03,dark)
    box(-6.4,14.5,1.5,6,3.4,3,noise(mat('bud',r=.8),sc=2,c0=(.55,.42,.34),c1=(.72,.58,.46)),.05);quads([[(-8.9+k*1.7,12.77,.9),(-7.6+k*1.7,12.77,.9),(-7.6+k*1.7,12.77,2.2),(-8.9+k*1.7,12.77,2.2)] for k in range(3)],E('bo',(1,.62,.3),.9))
    for k in range(14):                                              # кактусы и камни
        x=random.choice((-1,1))*random.uniform(9,30)+3;y=random.uniform(16,70);h=random.uniform(1.6,3.4);g=mat('kk%d'%k,(.12,.30,.16),.7);tube([(x,y,0),(x,y,h)],.24,g);[tube([(x,y,h*.45),(x+q*.7,y,h*.5),(x+q*.75,y,h*.85)],.15,g) for q in(-1,1)]
    for k in range(9): ball(-46+k*12+random.uniform(-3,3),95,0,random.uniform(6,11),mat('go%d'%k,(.42,.22,.30),.9),(1.4,1,random.uniform(.5,1.0)))
    ball(9,120,5.5,6.5,E('soln',(1,.55,.25),4));flam(-8.0,11.2,0,.95);sun(3.2,(math.radians(76),0,math.radians(184)),(1,.62,.40),.05);area((0,-5,6),(0,8,0),420,6,(.7,.75,1));cam((0,-4.4,1.75),(0.6,14,2.1),25);shot(.35,.8)
if Q=='plyazh':                                                     # пляж, полдень, отель за спиной
    sky=nebo2([(0,(.62,.86,1)),(.10,(.42,.74,1)),(.5,(.10,.42,.92)),(1,(.03,.20,.65))]);box(0,8,-.1,90,26,.2,sand,0);box(0,71,-.12,300,100,.2,voda('more',(.01,.30,.42),(.03,.55,.62),.06,.5),0)
    for k in range(3): tube([(-45+i*6,21.6+k*1.6+.5*math.sin(i*1.3+k*2),.02) for i in range(16)],.12-.02*k,E('pena',(1,1,1),.6))
    for i,(x,y,c) in enumerate(((-6.2,9,(.95,.15,.2)),(6.4,11,(.1,.45,.9)),(-10.5,14,(.98,.7,.1)),(11.5,15,(.9,.2,.6)),(3.6,17.5,(.15,.75,.5)))):
        tube([(x,y,0),(x+.15,y,2.7)],.05,white);m1,m2=mat('zu%d'%i,c,.6),white;n=12
        for j in range(n):
            a0,a1=j*6.283/n,(j+1)*6.283/n;v=[(x+.15,y,3.15),(x+.15+1.9*math.cos(a0),y+1.9*math.sin(a0),2.45),(x+.15+1.9*math.cos(a1),y+1.9*math.sin(a1),2.45)];me=bpy.data.meshes.new('u');me.from_pydata(v,[],[(0,1,2)]);me.materials.append(m1 if j%2 else m2);link('u',me)
        box(x-1.3,y-.6,.28,.9,2.2,.14,mat('le%d'%i,(.92,.88,.80),.6),.04);box(x-1.3,y+.55,.62,.9,.12,.9,mat('le2%d'%i,c,.6),.04,(-.6,0,0))
    for x,y,h,q in((-13,7,7.5,1),(13.5,8,8.2,2),(-16,16,8.5,3),(17,18,7.4,4)): palm(x,y,h,q)
    for x,y,c in((4.4,7.0,(1,.3,.3)),(-3.9,12.5,(.2,.6,1))): ball(x,y,.36,.36,mat('mya%d'%int(x),c,.25,coat=.8));
    flam(8.8,12.8,0,1.);sun(4.2,(math.radians(38),0,math.radians(-35)),(1,.94,.82),.03);area((0,-6,6),(0,8,1),500,7,(1,.95,.88));cam((0,-4.6,1.75),(0,12,2.0),25);shot(-.05,.75)
if Q=='otel':                                                       # вестибюль роскошного отеля
    fl=plitka('ofl',(.88,.78,.66),(.36,.16,.20),.55,'xy',.06);wl=noise(mat('ow',r=.5),sc=1.,c0=(.70,.34,.30),c1=(.84,.48,.40),bump=.03);gd=mat('gd',(1,.70,.25),.18,1.);box(0,8,-.05,18,30,.1,fl,0);box(0,19,4,18,.3,8,wl,0);box(0,8,8,18,30,.2,white,0)
    for sg in(-1,1):
        box(sg*8.8,8,4,.3,30,8,wl,0)
        for k in range(5): y=k*4.2;lathe(sg*6.6,y,0,[(.62,0),(.62,.25),(.42,.35),(.38,6.9),(.60,7.1),(.62,7.5)],white,32);lathe(sg*6.6,y,.34,[(.46,0),(.46,.10)],gd,32);lathe(sg*6.6,y,6.8,[(.52,0),(.52,.12)],gd,32);box(sg*8.6,y+2.1,3.4,.06,1.7,3.4,E('ot%d'%k,(1,.72,.42),1.0),.02)
    for k in range(9): box(0,9+k*.42,.12+k*.18,6.4-.12*k,.44,.18,mat('ko',(.75,.04,.10),.8),.02)
    box(0,16.5,2.4,5.2,7,.2,mat('ko',(.75,.04,.10),.8),0);[tube([(sg*3.1,9,1.1),(sg*2.7,12.6,2.7),(sg*2.7,18,2.8)],.07,gd) for sg in(-1,1)];box(0,18.7,5.4,7,.12,1.3,dark,.05);txt('GRAND FLAMINGO',(0,18.55,5.4),(RX,0,0),.82,NEON['pink'],.04)
    for r_,z,n in((1.7,6.3,14),(1.1,5.8,9),(.55,5.35,5)):
        for i in range(n): a=i*6.283/n;ball(r_*math.cos(a),7+r_*math.sin(a),z,.13,E('lu',(1,.82,.52),7))
        tube([(r_*math.cos(i*.4),7+r_*math.sin(i*.4),z-.12) for i in range(17)],.035,gd)
    tube([(0,7,5.2),(0,7,8)],.05,gd);[(lathe(sg*4.6,6.4+k*5,0,[(.36,0),(.46,.8)],gd,24),[tube([(sg*4.6,6.4+k*5,.7),(sg*4.6+.6*math.cos(a*.6),6.4+k*5+.6*math.sin(a*.6),1.7),(sg*4.6+1.2*math.cos(a*.6),6.4+k*5+1.2*math.sin(a*.6),1.5)],.06,leaf2) for a in range(11)]) for sg in(-1,1) for k in range(2)]
    flam(5.6,14.2,0,1.);area((0,4,7.6),(0,6,0),700,6,(1,.86,.66));area((0,14,7.6),(0,15,0),480,5,(1,.82,.62));area((0,-5,4),(0,8,1.5),260,5,(1,.9,.8));cam((0,-4.8,1.8),(0,12,2.9),23);shot(-.1,.2,False)
if Q=='bassein':                                                    # бассейн отеля, вид сбоку
    sky=nebo2([(0,(.62,.86,1)),(.10,(.42,.74,1)),(.5,(.10,.42,.92)),(1,(.03,.20,.65))]);pl_=plitka('bp',(.88,.84,.78),(.78,.74,.68),.7,'xy',.3);box(0,-1.2,-.05,40,5.2,.1,pl_,0);box(0,13,-.05,40,9,.1,pl_,0);box(0,5,-.30,40,7.4,.2,voda('bv',(.01,.42,.62),(.08,.80,.90),.03,.6),0);box(0,8.6,-.1,40,.3,.28,white,.05);box(0,1.35,-.1,40,.3,.28,white,.05)
    box(0,19,7,44,4,14,noise(mat('ho',r=.7),sc=1,c0=(.90,.66,.56),c1=(.98,.78,.66)),0);quads([[(-20+j*2.7,16.95,1+i*3),(-18.4+j*2.7,16.95,1+i*3),(-18.4+j*2.7,16.95,3+i*3),(-20+j*2.7,16.95,3+i*3)] for i in range(4) for j in range(15)],mat('hw',(.10,.28,.38),.04,.3));[box(0,16.4,.7+i*3,42,1.1,.12,white,.02) for i in range(1,5)]
    for i,x in enumerate((-13,-7.5,-2,3.8,9.5,14.5)):
        c=((.95,.2,.25),(.1,.5,.9),(.98,.7,.1),(.2,.75,.5))[i%4];tube([(x,12,0),(x,12,2.6)],.05,white);lathe(x,12,2.5,[(1.7,0),(.05,.65)],mat('z%d'%i,c,.6),12);box(x+1.4,11.4,.3,.8,2.0,.14,white,.03);box(x+1.4,12.3,.6,.8,.12,.8,mat('q%d'%i,c,.6),.03,(-.6,0,0))
    for x,y,h,q in((-16,14.5,8,1),(-5,15,7,2),(6.8,15,7.6,3),(16.5,14.5,8.4,4)): palm(x,y,h,q)
    flam(12.2,10.0,0,1.);sun(4.2,(math.radians(40),0,math.radians(-30)),(1,.94,.82),.03);cam((0,-9,2.6),(0,9,2.4),27);shot(-.05,.8)
if Q in('most','most2'):                                             # мост на закате; most2 — поднятая половина сбоку
    box(0,60,-9,400,300,.3,voda('mv',(.03,.02,.08),(.16,.06,.18),.05,.5),0);ph=mat('ph',(.62,.12,.16),.4,.3);asf=noise(mat('as',r=.35),sc=1.5,c0=(.03,.028,.045),c1=(.08,.07,.10),bump=.08)
    for k in range(-16,17):                                          # город на том берегу
        h=random.uniform(5,22);x=k*7+random.uniform(-2,2);w=random.uniform(4,6.5);box(x,130,h/2-9,w,6,h,WALLS[k%6],0);quads([[(x-w/2+.5+j*1.1,126.95,-7+i*1.7),(x-w/2+1.2+j*1.1,126.95,-7+i*1.7),(x-w/2+1.2+j*1.1,126.95,-6+i*1.7),(x-w/2+.5+j*1.1,126.95,-6+i*1.7)] for i in range(int((h-3)/1.7)) for j in range(int((w-1)/1.1))],WM[k%2])
    def pol(y0,y1,an=0.,piv=None):
        ob=[];le=y1-y0;ym=(y0+y1)/2;ob.append(box(0,ym,-.15,9.6,le,.3,asf,0));ob+=[box(sg*4.7,ym,.35,.25,le,.8,ph,.04) for sg in(-1,1)];ob+=[box(0,y0+1.5+j*4,.02,.16,2,.02,line,0) for j in range(int(le/4))];ob+=[box(sg*4.7,y0+j*3,1.6,.16,.16,2.4,ph,.02) for sg in(-1,1) for j in range(int(le/3)+1)];ob+=[box(sg*4.7,ym,2.8,.2,le,.16,ph,.02) for sg in(-1,1)];return ob
    if Q=='most':
        pol(-8,70)
        for y in(14,56):
            for sg in(-1,1): box(sg*5.6,y,6,1.1,1.1,26,ph,.08);[tube([(sg*5.4,y,18),(sg*4.8,y+d*(6+j*4),2.8)],.05,steel) for d in(-1,1) for j in range(4)]
            box(0,y,14,11,.9,1.1,ph,.08);box(0,y,18.5,11,.9,.8,ph,.08);[box(sg*5.6,y-.6,17.5-j*4,.5,.1,.2,E('kl',(1,.05,.05),9),0) for sg in(-1,1) for j in range(2)]
        for k in range(5): [ (tube([(sg*4.9,4+k*13,0),(sg*4.9,4+k*13,5.2),(sg*3.9,4+k*13,5.6)],.06,dark),box(sg*3.7,4+k*13,5.55,.6,.22,.08,E('lamp2',(1,.75,.45),9),.02)) for sg in(-1,1)]
        flam(-4.1,9.2,.0,.9);area((0,4,9),(0,8,0),700,6,(1,.5,.6));area((0,-6,4),(0,8,1),320,5,(.75,.75,1));cam((0,-4.6,1.85),(0,18,3.4),24);shot(.35,.7)
    else:
        for sg in(-1,1):                                            # две поднятые половины, вид сбоку издали
            q=pol(0,16);piv=Vector((0,60,0));A=math.radians(28)
            for o in q:
                y,z=o.location.y,o.location.z;yy=(16-y);o.location=(sg*(4.2+yy*math.cos(A)+0*z)+z*math.sin(A)*-sg*-1,60+o.location.x,-1.5+(16-yy)*math.sin(A)*1.0+z*math.cos(A)+0.);o.rotation_euler=(0,0,math.pi/2);o.rotation_mode='XYZ'
                import mathutils;o.rotation_mode='QUATERNION';o.rotation_quaternion=mathutils.Quaternion((0,1,0),sg*A)@mathutils.Quaternion((0,0,1),math.pi/2 if sg>0 else -math.pi/2)
            box(sg*24,60,-5,10,11,9,mat('byk',(.35,.30,.36),.8),.1);box(sg*22.5,55,4,1.2,1.2,20,ph,.08);box(sg*22.5,65,4,1.2,1.2,20,ph,.08);box(sg*22.5,60,13.6,1.2,11,.9,ph,.08);box(sg*42,60,-1.4,30,9.6,.5,asf,0);[box(sg*42,55.3+q_,-.6,30,.2,.8,ph,.02) for q_ in(0,9.4)]
        flam(21,54.2,-.5,1.6);area((0,30,20),(0,60,0),9000,16,(1,.55,.65));cam((0,6,3.4),(0,60,3.6),29);shot(.4,.8)
if Q=='ostrov':                                                     # взлётная полоса на острове, восход
    sky=nebo2([(0,(1,.74,.42)),(.05,(1,.55,.42)),(.18,(.72,.50,.72)),(.45,(.28,.44,.80)),(1,(.10,.22,.58))]);asf=noise(mat('as2',r=.6),sc=1.5,c0=(.12,.11,.13),c1=(.24,.22,.24),bump=.1);box(0,100,-.4,500,260,.3,voda('ov',(.02,.22,.34),(.10,.45,.52),.05,.5),0);ball(0,20,-3.2,30,sand,(1.3,1.2,.11));box(0,24,.10,9,60,.12,asf,0);[box(0,2+k*5,.17,.35,2.6,.02,white,0) for k in range(10)];[box(sg*4.2,24,.17,.18,60,.02,white,0) for sg in(-1,1)]
    for i in range(12): sg=-1 if i%2 else 1;palm(sg*random.uniform(7.5,17),4+i*3.2,random.uniform(5.5,8.5),i)
    for sg in(-1,1): [box(sg*4.6,1+k*5,.28,.16,.16,.22,E('og',(.3,.8,1) if k%2 else (1,.6,.2),6),.02) for k in range(9)]
    box(-9.5,15,1.6,5,4,3.2,wood,.05);box(-9.5,15,3.6,6,5,.4,mat('kry',(.75,.55,.28),.9),.1,(0,.12,0));tube([(8,10,0),(8,10,5)],.06,white);lathe(8,10,4.7,[(.35,0),(.12,1.4)],mat('kn',(1,.35,.08),.6),16,rot=(0,RX,.4));ball(16,130,9,8,E('so',(1,.62,.28),4))
    flam(6.2,8.6,.1,1.);sun(3.2,(math.radians(74),0,math.radians(172)),(1,.72,.48),.05);area((0,-6,6),(0,8,0),520,6,(.85,.85,1));cam((0,-4.6,1.8),(0,14,2.3),25);shot(.25,.85)
if Q in('boloto','boloto1'):                                        # протока в мангровом лесу, круг 48 кадров по 0,8 м
    LB=38.4;random.seed(3);box(0,60,-.1,120,260,.2,voda('bvo',(.006,.030,.028),(.02,.075,.055),.045,.4),0);kor=noise(mat('kor',r=.85),scale=(1,1,.3),sc=2,c0=(.10,.07,.06),c1=(.34,.24,.17),bump=.6,bd=.05);mh=[mat('mh%d'%i,c,.8) for i,c in enumerate(((.08,.34,.14),(.18,.42,.10),(.05,.28,.22)))]
    T=[];
    for i in range(15): sg=-1 if i%2 else 1;T.append((sg*random.uniform(5.2,8.0),i*LB/15,random.uniform(5,8.5),random.random()*6,i))
    for i in range(16): sg=-1 if i%2 else 1;T.append((sg*random.uniform(9.5,16),i*LB/16+.7,random.uniform(7,11),random.random()*6,i+40))
    def derevo(x,y,h,a,sd):
        r=random.Random(sd);lx=-x*.10;tube([(x,y,.9),(x+lx*.3,y,h*.4),(x+lx,y,h)],.26,kor)
        for j in range(7): b=a+j*.9;R=r.uniform(1.0,1.9);tube([(x+lx*.1,y,r.uniform(1.0,2.0)),(x+R*.6*math.cos(b),y+R*.6*math.sin(b),.95),(x+R*math.cos(b),y+R*math.sin(b),-.2)],.07,kor)
        V_=[];F_=[]
        for j in range(8):                                            # крона: пучки отдельных листьев
            b=a+j*2.4;R=r.uniform(.3,2.1);cx,cy,cz=x+lx+R*math.cos(b),y+R*math.sin(b),h+r.uniform(-.9,1.0);rr_=r.uniform(.9,1.6)
            for _ in range(120):
                u=r.uniform(-1,1);q=r.uniform(0,6.283);w=math.sqrt(1-u*u);k_=r.uniform(.75,1.12)*rr_;n_=Vector((w*math.cos(q),w*math.sin(q),u));p=Vector((cx+n_.x*k_*1.35,cy+n_.y*k_*1.2,cz+n_.z*k_*.62));t1=n_.cross(Vector((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-1,1)))).normalized();t2=(n_.cross(t1)+n_*r.uniform(-.5,.7)).normalized();l1,l2=r.uniform(.30,.48),r.uniform(.10,.17);e_=len(V_);V_+=[p-t1*l1,p+t2*l2,p+t1*l1,p-t2*l2];F_.append((e_,e_+1,e_+2,e_+3))
        me=bpy.data.meshes.new('kr');me.from_pydata([tuple(v) for v in V_],[],F_);me.materials.append(mh[sd%3]);link('kr',me)
        for j in range(5): b=r.random()*6;R=r.uniform(.6,2.0);X,Y=x+lx+R*math.cos(b),y+R*math.sin(b);tube([(X,Y,h-.3),(X+.1,Y,h-1.4),(X,Y,h-r.uniform(1.8,3.4))],.035,mh[0])
    for k in range(-1,3 if Q=='boloto' else 2):
        for x,y,h,a,sd in T: derevo(x,y+k*LB,h,a,sd)
        for i in range(10): sg=-1 if i%2 else 1;x=sg*random.Random(i).uniform(3.6,5);y=k*LB+i*LB/10;[lathe(x+.5*math.cos(q),y+.5*math.sin(q),.0,[(.42,.0),(.40,.03)],mh[1],14) for q in(0,2,4)];(ball(x,y,.10,.12,mat('lot',(1,.35,.6),.5,em=(1,.2,.5),es=.5),(1,1,.7),10) if i%3==0 else None)
        for i in range(4): area((0,k*LB+4+i*LB/4,9.5),(0,k*LB+4+i*LB/4,0),900,4,((.25,.9,.75),(.35,.6,1))[i%2])
    sky=nebo2([(0,(.10,.34,.34)),(.08,(.05,.20,.28)),(.3,(.02,.07,.18)),(1,(.008,.02,.08))]);o=cam((0,0,1.8),(0,30,2.6),23)
    lz=area((0,-1,3.4),(0,16,2.2),700,3,(1,.80,.55));lz.parent=o;lz.matrix_parent_inverse=o.matrix_basis.inverted();setup(.85,.8)
    if Q=='boloto1': s.render.filepath=AM[3];bpy.ops.render.render(write_still=True)
    else:
        NF_=48;y=0
        for f in(-1,NF_+1): o.location.y=-f*LB/NF_;o.keyframe_insert('location',frame=f)
        ac=o.animation_data.action
        try: fc=ac.fcurves
        except AttributeError: fc=[c for l_ in ac.layers for st in l_.strips for b in st.channelbags for c in b.fcurves]
        for c in fc:
            for k_ in c.keyframe_points: k_.interpolation='LINEAR'
        s.render.use_motion_blur=True;s.render.motion_blur_shutter=.5;os.makedirs(AM[3],exist_ok=True)
        for f in range(NF_):
            p='%s/%03d.jpg'%(AM[3],f)
            if not os.path.exists(p): s.frame_set(f);s.render.filepath=p;bpy.ops.render.render(write_still=True)
if Q=='klub':                                                       # ночной клуб: светящийся пол, шар, сцена
    box(0,6,-.12,24,30,.1,dark,0);cl=[(1,.08,.45),(.05,.7,1),(.55,.12,1),(1,.55,.08),(.1,.95,.5)];fm=[mat('fp%d'%i,(.02,.02,.03),.10,coat=1.,em=c,es=e) for i,(c,e) in enumerate([(c,e) for c in cl for e in(1.5,.35)])]
    for i in range(-5,6):
        for j in range(-3,9): box(i*1.25,j*1.25+1,.0,1.19,1.19,.10,fm[((i*7+j*3)%5)*2+((i+j)%2)],.03)
    wl=noise(mat('kw',r=.6),sc=1.,c0=(.05,.02,.10),c1=(.12,.04,.20));box(0,15.4,4,24,.3,9,wl,0);[box(sg*8.6,6,4,.3,30,9,wl,0) for sg in(-1,1)];box(0,6,8.2,24,30,.2,dark,0)
    box(0,13.4,.45,11,3,.9,dark,.08);box(0,11.86,.5,11,.06,.10,NEON['pink'],0);box(0,11.86,.82,11,.06,.08,NEON['cy'],0)
    for sg in(-1,1):
        for k in range(3): box(sg*4.6,13.6,1.6+k*1.45,1.9,1.1,1.35,dark,.06);lathe(sg*4.6,13.02,1.6+k*1.45,[(.52,0),(.50,.05),(.18,.16),(.0,.10)],mat('din%d%d'%(sg,k),(.10,.10,.14),.3,.4),32,rot=(RX,0,0));lathe(sg*4.6,13.0,1.6+k*1.45,[(.56,0),(.56,.04)],NEON[['cy','pink','vi'][k]],32,rot=(RX,0,0),cap=False)
        for k in range(6): box(sg*8.42,-1+k*2.6,3.3,.08,.16,5.2,NEON[['pink','cy','vi','or','gr','pink'][k]],0)
    box(0,15.1,4.9,9.2,.14,1.9,dark,.06);txt('DANCE CONTEST',(0,14.95,4.9),(RX,0,0),1.22,NEON['ye'],.05);[box(0,14.98,4.9+q,9.3,.08,.08,NEON['pink'],0) for q in(-.98,.98)]
    mb=mat('mb',(.9,.9,.95),.06,1.)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=26,ring_count=15,radius=.95,location=(0,6.5,6.2));bpy.context.object.data.materials.append(mb);tube([(0,6.5,7.1),(0,6.5,8.2)],.03,steel)
    for i in range(70): a=random.uniform(0,6.28);z=random.uniform(1,7);sg=random.choice((-1,1));box(sg*8.43,random.uniform(-1,14),z,.03,.22,.22,E('zai%d'%(i%5),cl[i%5],3),0)
    flam(5.9,10.9,.05,1.);area((-4,3,7.6),(0,7,0),420,2,(1,.2,.6));area((4,3,7.6),(0,7,0),420,2,(.2,.6,1));area((0,-5,4),(0,8,1.5),200,4,(1,.8,.95));cam((0,-4.6,1.8),(0,12,2.9),24);shot(.35,.1,False)
if Q=='kassa':                                                      # пункт оплаты проезда перед мостом
    box(0,30,-.1,60,90,.1,noise(mat('as3',r=.3),sc=1.5,c0=(.03,.028,.045),c1=(.08,.07,.10),bump=.08),0);bb_=mat('bb',(.90,.62,.10),.4);kr=mat('kr',(.80,.10,.14),.4,.2)
    box(0,11,5.6,22,4.2,.7,kr,.10);box(0,8.86,5.6,22,.08,.12,NEON['ye'],0);[box(x,8.84,5.62,3.0,.06,.62,dark,.02) for x in(-7,0,7)];txt('TOLL $2',(0,8.78,5.62),(RX,0,0),.60,NEON['gr'],.03);txt('CLOSED',(-7,8.78,5.62),(RX,0,0),.52,NEON['pink'],.03);txt('CLOSED',(7,8.78,5.62),(RX,0,0),.52,NEON['pink'],.03)
    for x in(-10,-3.9,3.9,10): box(x,11,2.7,.5,.9,5.4,steel,.05);box(x,10,.25,1.5,9,.5,white,.08);[box(x,5.45,.12+k*.13,1.52,.06,.07,bb_ if k%2 else dark,0) for k in range(4)]
    box(3.9,9.4,1.55,1.7,2.2,2.3,mat('bud2',(.12,.42,.62),.4),.08);box(3.9,8.27,2.05,1.35,.06,1.15,E('bok1',(1,.82,.52),1.6),.03);box(3.9,8.1,1.38,1.6,.4,.10,white,.03)
    for x in(-10.2,10.2): [box(x*1.0+q,24+k*9,2.2,.12,.12,4.4,ph if 'ph' in globals() else kr,0) for q in(0,) for k in range(4)]
    for k in range(-14,15): h=random.uniform(5,20);x=k*6+random.uniform(-2,2);w=random.uniform(3.5,5.5);box(x,85,h/2,w,5,h,WALLS[k%6],0);quads([[(x-w/2+.5+j*1.1,82.45,1+i*1.7),(x-w/2+1.2+j*1.1,82.45,1+i*1.7),(x-w/2+1.2+j*1.1,82.45,2+i*1.7),(x-w/2+.5+j*1.1,82.45,2+i*1.7)] for i in range(int((h-2)/1.7)) for j in range(int((w-1)/1.1))],WM[k%2])
    for sg in(-1,1): box(sg*2.6,30,-.03,.14,80,.02,wl,0);lamp(sg*13,4,sg);palm(sg*13.5,14,7.5,2+(sg>0))
    flam(-8.4,12.6,0,1.);area((0,6,9),(0,8,0),900,7,(1,.6,.65));area((0,-6,5),(0,8,1.5),420,5,(.8,.8,1));area((3.9,7.4,2.2),(3.9,9,2),60,1,(1,.8,.5));cam((0,-4.6,1.85),(0,14,3.1),24);shot(.35,.7)
