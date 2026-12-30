# mesta3.py — новые места движка: болото, больничный коридор, большой мост, небо над городом
def nebo2(P):
    def f(W):
        T_w=W.node_tree;k=T_w.links;b=T_w.nodes['Background'];tc=T_w.nodes.new('ShaderNodeTexCoord');sx=T_w.nodes.new('ShaderNodeSeparateXYZ');r=T_w.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=P[0][0];e[0].color=(*P[0][1],1);e[1].position=P[-1][0];e[1].color=(*P[-1][1],1)
        for p,c in P[1:-1]: q=e.new(p);q.color=(*c,1)
        k.new(tc.outputs['Generated'],sx.inputs[0]);k.new(sx.outputs[2],r.inputs[0]);k.new(r.outputs[0],b.inputs[0])
    return f
def _derevya():
    LB=38.4;rnd=random.Random(3);kor=noise(mat('kor',r=.85),scale=(1,1,.3),sc=2,c0=(.10,.07,.06),c1=(.34,.24,.17),bump=.6,bd=.05);mh=[mat('mh%d'%i,c,.8) for i,c in enumerate(((.08,.34,.14),(.18,.42,.10),(.05,.28,.22)))]
    TT=[]
    for i in range(16): sg=-1 if i%2 else 1;TT.append((sg*rnd.uniform(8.6,11.5),i*LB/16,rnd.uniform(6,9.5),rnd.random()*6,i))
    for i in range(18): sg=-1 if i%2 else 1;TT.append((sg*rnd.uniform(13,21),i*LB/18+.7,rnd.uniform(8,13),rnd.random()*6,i+40))
    for x,y,h,a,sd in TT:
        r=random.Random(sd);lx=-x*.10;tube([(x,y,.9),(x+lx*.3,y,h*.4),(x+lx,y,h)],.30,kor)
        for j in range(7): b=a+j*.9;R=r.uniform(1.0,1.9);tube([(x+lx*.1,y,r.uniform(1.0,2.0)),(x+R*.6*math.cos(b),y+R*.6*math.sin(b),.95),(x+R*math.cos(b),y+R*math.sin(b),-.2)],.08,kor)
        V_=[];F_=[]
        for j in range(7):
            b=a+j*2.4;R=r.uniform(.3,2.4);cx,cy,cz=x+lx+R*math.cos(b),y+R*math.sin(b),h+r.uniform(-.9,1.0);rr_=r.uniform(1.1,1.8)
            for _ in range(110):
                u=r.uniform(-1,1);q=r.uniform(0,6.283);w=math.sqrt(1-u*u);k_=r.uniform(.75,1.12)*rr_;n_=Vector((w*math.cos(q),w*math.sin(q),u));p=Vector((cx+n_.x*k_*1.35,cy+n_.y*k_*1.2,cz+n_.z*k_*.62));t1=n_.cross(Vector((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-1,1)))).normalized();t2=(n_.cross(t1)+n_*r.uniform(-.5,.7)).normalized();l1,l2=r.uniform(.34,.54),r.uniform(.12,.19);e_=len(V_);V_+=[p-t1*l1,p+t2*l2,p+t1*l1,p-t2*l2];F_.append((e_,e_+1,e_+2,e_+3))
        me=bpy.data.meshes.new('kr');me.from_pydata([tuple(v) for v in V_],[],F_);me.materials.append(mh[sd%3]);link('kr',me)
        for j in range(4): b=r.random()*6;R=r.uniform(.6,2.0);X,Y=x+lx+R*math.cos(b),y+R*math.sin(b);tube([(X,Y,h-.3),(X+.1,Y,h-1.4),(X,Y,h-r.uniform(1.8,3.4))],.035,mh[0])
    for i in range(12): sg=-1 if i%2 else 1;x=sg*random.Random(i).uniform(6.2,8.2);y=i*LB/12;[lathe(x+.6*math.cos(q),y+.6*math.sin(q),.0,[(.50,.0),(.48,.03)],mh[1],14) for q in(0,2,4)];(ball(x,y,.10,.14,mat('lot',(1,.35,.6),.5,em=(1,.2,.5),es=.5),(1,1,.7),10) if i%3==0 else None)
    for i in range(3): area(((-1)**i*3,4+i*LB/3,10.5),(0,4+i*LB/3,0),1100,5,((.25,.9,.75),(.45,.6,1),(1,.55,.35))[i])
def boloto(k0,k1):
    global sky
    sky=nebo2([(0,(.95,.42,.30)),(.05,(.70,.28,.42)),(.16,(.28,.16,.40)),(.45,(.06,.08,.22)),(1,(.02,.03,.12))]);box(0,-800,-.1,260,2600,.2,voda('bvo',(.010,.045,.050),(.03,.11,.09),.045,.5),0);koll('bo',_derevya)
    for k in range(k0-1,k1+2): e=ekz('bo');e.location=(0,-38.4*k,0);k%2 and (setattr(e,'rotation_euler',(0,0,math.pi)),setattr(e,'location',(0,-38.4*k+38.4,0)))
def _kor():
    L=14.;fl=plitka('bf',(.72,.80,.80),(.55,.70,.72),.8,'xy',.08);wl=noise(mat('bw',r=.6),sc=1.2,c0=(.42,.66,.66),c1=(.52,.76,.74),bump=.04);lo=mat('blo',(.10,.38,.42),.4);kr_=mat('bkr',(.85,.06,.10),.4,em=(1,.03,.06),es=.8);w2=5.6
    box(0,L/2,-.05,2*w2+.4,L,.1,fl,0);box(0,L/2,4.7,2*w2+.4,L,.2,white,0)
    for sg in(-1,1):
        box(sg*(w2+.15),L/2,2.3,.3,L,4.8,wl,0);box(sg*w2,L/2,.6,.06,L,1.2,lo,0);box(sg*(w2-.04),L/2,1.24,.10,L,.12,steel,.02);box(sg*(w2-.02),L/2,1.55,.03,L,.10,kr_,0)
        for y in(3.2,9.6):                                            # двери палат
            Y=y+(1.6 if sg>0 else 0);box(sg*(w2-.02),Y,1.45,.10,1.9,2.9,steel,.05);box(sg*(w2-.09),Y,1.95,.06,.9,.9,E('okno_b',(.55,.85,1),.9),.03);box(sg*(w2-.02),Y,3.25,.12,1.5,.42,dark,.04);txt(('X-RAY','EXIT','SURGERY','CAFE')[int(y>5)+2*(sg>0)],(sg*(w2-.10),Y,3.25),(RX,0,-sg*RX),.32,E('tb',(.6,1,.9),2.4),.01)
    for x in(-2.6,2.6): box(x,L/2,4.56,.9,3.4,.06,E('lb',(.95,1,1),3),.01)
    for i in range(3): X=w2-.75;box(X,6.4+i*.95,.55,.85,.85,.10,mat('st',(.95,.45,.12),.45),.04);box(X+.36,6.4+i*.95,1.05,.10,.85,.9,mat('st2',(.95,.45,.12),.45),.04)
    lathe(-w2+.8,6.4,0,[(.35,0),(.45,.7)],mat('gor',(.65,.28,.15),.7),24)
    for a in range(11): tube([(-w2+.8,6.4,.6),(-w2+.8+.4*math.cos(a*.57),6.4+.4*math.sin(a*.57),1.3),(-w2+.8+.75*math.cos(a*.57),6.4+.75*math.sin(a*.57),1.25-.05*(a%3))],.05,leaf2)
    box(-w2+.7,12.6,.62,1.0,1.6,1.25,white,.06);box(-w2+.7,12.6,1.35,.5,.6,.3,dark,.04);area((0,L/2,4.4),(0,L/2,0),150,4,(.95,1,1));area((3,2,3.2),(-2,4,1),40,2.5,(1,.6,.7))
def koridor(k0,k1):
    global sky
    sky=nebo2([(0,(.10,.16,.20)),(1,(.3,.42,.5))]);koll('kor',_kor)
    for k in range(k0-4,k1+5): ekz('kor').location=(0,-14.*k,0)
def _mostb():
    L=70.;ph=mat('ph',(.62,.12,.16),.4,.3);asf=noise(mat('as',r=.30),sc=1.5,c0=(.03,.028,.045),c1=(.08,.07,.10),bump=.08);ka=mat('kab',(.55,.10,.14),.4,.3)
    box(0,L/2,-.25,16.6,L,.5,asf,0);box(0,L/2,-1.3,14,L,1.6,ph,.1)
    for sg in(-1,1):
        box(sg*7.9,L/2,.35,.30,L,1.0,ph,.04);box(sg*7.9,L/2,1.5,.16,L,.14,ph,.02);[box(sg*7.9,j*2.8+.7,1.0,.14,.14,1.0,ph,.02) for j in range(25)];box(sg*6.9,L/2,.012,.14,L,.012,wl,0)
        box(sg*8.7,35,9,1.5,2.0,42,ph,.1);[box(sg*8.7,33.95,3+j*4.,.8,.06,.35,E('okb',(1,.7,.35),3),0) for j in range(6)];ball(sg*8.7,35,30.6,.4,E('kl',(1,.05,.05),12))
        P=[(sg*8.1,35+u*35/10,27.5*(u/10.)**2*0+4.2+24*(1-abs(u)/10.)**2) for u in range(-10,11)];tube(P,.18,ka);[tube([(p[0],p[1],p[2]),(sg*8.0,p[1],1.5)],.035,steel) for p in P[1:-1]]
        lamp(sg*7.4,14,sg);lamp(sg*7.4,56,sg)
    for z in(13,22,28.5): box(0,35,z,18.6,1.2,1.4,ph,.08)
    for i in range(12): box(-2.3,2+i*5.9,.012,.16,3.2,.012,line,0);box(2.3,2+i*5.9,.012,.16,3.2,.012,line,0)
    for yy,sg,c in((10,1,(1,.35,.55)),(34,-1,(.4,.5,1)),(58,1,(1,.55,.3))): area((sg*7.8,yy,5.0),(0,yy,0),420,5,c)
def _bereg_g():
    r=random.Random(9)
    for i in range(16): dom(r.uniform(-12,12),i*17-128,r.uniform(12,15),r.uniform(12,15),r.uniform(22,58),r.randrange(12))
    box(0,0,-6.2,60,290,12,mat('ber',(.10,.06,.12),.8),0)
def most_b(k0,k1):
    koll('mb',_mostb)
    for k in range(k0-1,k1+2):
        if k not in(T.karta[3] if len(T.karta)>3 else ()): ekz('mb').location=(0,-70.*k,0)
    ym=-(k0+k1)*35.;box(0,ym,-12.,5000,5000,.3,voda('more',(.02,.03,.12),(.18,.07,.22),.05,.6),0);koll('bg',_bereg_g)
    for j in range(-3,4):
        for sg in(-1,1): e=ekz('bg');e.location=(sg*(175+(j%2)*18),ym+j*285,-6.);e.rotation_euler=(0,0,0 if sg>0 else math.pi)
    me=bpy.data.meshes.new('so');v=[(70*math.cos(a*math.pi/32),0,70*math.sin(a*math.pi/32)) for a in range(64)];me.from_pydata(v,[],[tuple(range(64))]);me.materials.append(E('soln',(1,.40,.09),1.6));o=link('so',me);o.location=(60,ym+850,12);o2=link('so2',me);o2.location=(-60,ym-850,12)
def nebo_g(k0,k1): ulica('centr',k0,k1)
MESTA=dict(boloto=boloto,koridor=koridor,most=most_b,nebo=nebo_g)
def _vyrez(q,nxt):                                                    # кусок mesta.py без камеры и съёмки
    m=open(GDR+'mesta.py').read();a=m.index("if Q=='%s':"%q);b=m.index("if Q=='%s':"%nxt) if nxt else len(m);src=m[m.index('\n',a)+1:b];src=re_.sub(r'^    ','',src,flags=re_.M);src=re_.sub(r"cam\(\(.*?\),\(.*?\),\d+\);shot\([^\n]*\)","pass",src);return src
def klub(k0,k1):
    global sky
    sky=nebo2([(0,(.02,.01,.04)),(1,(.03,.02,.06))]);src=_vyrez('klub','kassa');i=src.index("bpy.ops.mesh.primitive_uv_sphere_add");j=src.index('\n',i);sh=src[i:j];src=src[:i]+'pass'+src[j:];g=globals();exec(src,g)
    def _sh(): exec(sh,g)
    koll('shar',_sh);akt('shar','shar')
    # левая стена: целая вставка и дыра
    for o in list(s.collection.objects):
        if o.type=='MESH' and abs(o.location.x+8.6)<.02 and o.dimensions.y>20: bpy.data.objects.remove(o);break
    w_=noise(mat('kw2',r=.6),sc=1.,c0=(.05,.02,.10),c1=(.12,.04,.20));box(-8.6,-1.0,4,.3,16-6+4,9,w_,0) if 0 else None
    box(-8.6,-2.6,4,.3,12.8,9,w_,0);box(-8.6,13.6,4,.3,14.8,9,w_,0);box(-8.6,5.,6.4,.3,2.6,4.4,w_,0);koll('tsel',lambda:box(-8.6,5.,2.,.3,2.6,4.6,w_,0));akt('tsel','tsel');koll('dyra',lambda:(area((-11,5,3),(-6,5,1),900,3,(1,.45,.2)),box(-12,5,2,.2,6,6,E('zar',(1,.5,.25),1.2),0)));akt('dyra','dyra')
    # судейский стол на сцене
    box(0,12.2,1.35,3.2,.8,.9,dark,.05);box(0,11.78,1.35,3.0,.05,.7,mat('sto',(.10,.02,.16),.4),.02);txt('JUDGE',(0,11.74,1.36),(RX,0,0),.52,NEON['cy'],.02)
MESTA['klub']=klub
def oknam(n,c,e,sx=.42,sy=.36):                                       # стена с горящими окнами (дальние небоскрёбы)
    m=mat(n,(.03,.03,.06),.35);nt=m.node_tree;L=nt.links;ge=nt.nodes.new('ShaderNodeNewGeometry');sp=nt.nodes.new('ShaderNodeSeparateXYZ');L.new(ge.outputs['Position'],sp.inputs[0]);ad=nt.nodes.new('ShaderNodeMath');L.new(sp.outputs[0],ad.inputs[0]);L.new(sp.outputs[1],ad.inputs[1]);co=nt.nodes.new('ShaderNodeCombineXYZ');L.new(ad.outputs[0],co.inputs[0]);L.new(sp.outputs[2],co.inputs[1])
    b=nt.nodes.new('ShaderNodeTexBrick');b.offset=0.;b.inputs['Scale'].default_value=1.;b.inputs['Brick Width'].default_value=2.6;b.inputs['Row Height'].default_value=3.2;b.inputs['Mortar Size'].default_value=.55;b.inputs['Mortar Smooth'].default_value=0.;b.inputs['Bias'].default_value=-.15;b.inputs['Color1'].default_value=(.01,.01,.02,1);b.inputs['Color2'].default_value=(*c,1);b.inputs['Mortar'].default_value=(0,0,0,1);L.new(co.outputs[0],b.inputs['Vector']);B=nt.nodes['Principled BSDF'];L.new(b.outputs['Color'],B.inputs['Emission Color']);B.inputs['Emission Strength'].default_value=e;return m
def bashnya(k0,k1):                                                   # фасад небоскрёба, вдоль него кабина; внизу город
    global sky
    sky=nebo2([(0,(1.,.45,.25)),(.06,(.85,.30,.45)),(.22,(.38,.18,.55)),(.55,(.10,.08,.30)),(1,(.03,.03,.14))]);M_=[oknam('ok%d'%i,c,e) for i,(c,e) in enumerate((((1,.62,.25),2.2),((.35,.75,1),2.),((1,.35,.60),2.)))]
    r=random.Random(12)
    for i in range(130):
        a=r.uniform(-math.pi,0)+(.0);R=r.uniform(45,420);x,y=R*math.cos(a)*1.25,R*math.sin(a)-6;h=r.uniform(60,190)*(1.25 if R>120 else .6)+(R>200)*r.uniform(0,160);w=r.uniform(16,30);box(x,y,h/2,w,r.uniform(16,30),h,M_[i%3],.0)
        if i%3==0: box(x,y,h+.6,w+1,w,1.2,list(NEON.values())[i%4],0)
    for sg in(-1,1):
        for i in range(8): h=r.uniform(120,380);box(sg*(36+i*26),14+i*9,h/2,20,24,h,M_[i%3],0)
    box(0,-300,-.5,1600,900,1,mat('zem',(.03,.02,.06),.4),0)
    for i in range(-9,10): box(i*34,-300,.1,3.,800,.1,E('ul',(1,.55,.25),1.6),0)
    for i in range(20): box(0,-20-i*36,.1,700,3.,.1,E('ul2',(1,.75,.55),1.4),0)
    st_=noise(mat('fst2',(.04,.10,.18),.06,.3,coat=1.),sc=.4,c0=(.03,.08,.16),c1=(.07,.16,.26),bump=.02);go=mat('gold2',(.95,.58,.12),.22,1.)
    def mod(q):
        rr_=random.Random(q);box(0,3.0,4,30,1.,8,st_,0)
        for x in range(-7,8): box(x*2.1+(.0),2.42,4,.12,.22,8,go if x in(-1,1) else dark,0)
        for z in(0,4): box(0,2.40,z+.2,30,.28,.42,dark,0)
        for z in(0,4):
            for x in range(-7,7):
                if rr_.random()<.42 and x not in(-1,0): box(x*2.1+1.05,2.47,z+2.2,1.8,.02,2.9,E('fo%d'%(rr_.randrange(3)),((1,.62,.25),(1,.32,.45),(.3,.65,1))[rr_.randrange(3)],.62),0)
        for sg in(-1,1): box(sg*.8,2.2,4,.14,.3,8,go,0)
        if q==0: [area((sg*6,-5,4),(0,2,4),260,4,c) for sg,c in((-1,(1,.45,.65)),(1,(.45,.65,1)))]
    for q in range(3): koll('fm%d'%q,mod,q)
    for i in range(k0,k1+1): ekz('fm%d'%(i%3)).location=(0,0,8*i)
MESTA['bashnya']=bashnya
ZT=40.
def terrasa(k0,k1):                                                   # терраса с бассейном на 12-м этаже
    bashnya(k0,k1);pl=plitka('tpl',(.80,.62,.50),(.70,.50,.42),.9,'xy',.2);wh=mat('tbo',(.93,.92,.90),.4);cy=NEON['cy']
    box(0,-20.5,ZT-.9,34,13,1.6,wh,.1);box(-14.5,-7,ZT-.9,5,14,1.6,wh,.1);box(14.5,-7,ZT-.9,5,14,1.6,wh,.1);box(0,1.,ZT-.9,34,3,1.6,wh,.1)
    box(0,-20.5,ZT-.06,33.6,12.6,.12,pl,0);box(-14.5,-7,ZT-.06,4.6,14,.12,pl,0);box(14.5,-7,ZT-.06,4.6,14,.12,pl,0);box(0,1.,ZT-.06,33.6,2.8,.12,pl,0)
    box(0,-7,ZT-1.6,24,14,.2,mat('dnob',(.05,.45,.60),.3,em=(.04,.55,.80),es=.9),0);box(0,-7,ZT-.42,24,13.4,.1,voda('vbas',(.02,.35,.50),(.10,.65,.80),.05,.5),0)
    [box(0,-14.05+i*13.6,ZT+.03,24,.35,.16,wh,.04) for i in(0,1)]
    for sg in(-1,1): box(sg*17,-13,ZT+.55,.08,28,1.1,E('trl%d'%sg,(.15,.9,1),1.1),0);palm(sg*13.6,-17,7.,1+sg);palm(sg*14.2,-9,6.4,2+sg);[area((sg*9,-15,ZT+5),(0,-9,ZT),420,5,c) for c in(((1,.5,.7),(.5,.8,1))[sg>0],)]
    for o in list(s.collection.objects):
        if o.name.startswith('palm') : pass
    for i in range(4): zont(-10.5+i*1.0*7,-22.5,('pink','cy','ye','gr')[i])
def _podnyat(fn,dz):                                                  # построить на земле и поднять
    H_,_=novye(fn);bpy.context.view_layer.update()
    for o in H_:
        if o.parent is None: o.location.z+=dz
_p0,_z0=palm,zont
def palm(x,y,h,a): _podnyat(lambda:_p0(x,y,h,a),ZT) if y<0 and T.karta[0]=='terrasa' else _p0(x,y,h,a)
def zont(x,y,c): _podnyat(lambda:_z0(x,y,c),ZT) if T.karta[0]=='terrasa' else _z0(x,y,c)
MESTA['terrasa']=terrasa
def osobnyak(k0,k1):                                                  # вилла главаря: фасад, балкон отдельно, фонтан, лужайка, пальмы, забор
    global sky
    sky=nebo2([(0,(1.,.42,.22)),(.07,(.88,.30,.45)),(.25,(.38,.18,.55)),(.55,(.10,.08,.30)),(1,(.03,.03,.14))]);st_=noise(mat('vst',r=.75),sc=.8,c0=(.62,.36,.34),c1=(.80,.50,.44),bump=.12);wh=mat('vwh2',(.90,.84,.76),.5);go=mat('gold2',(.95,.58,.12),.22,1.);ok=E('vok',(1,.58,.20),.62)
    gr=noise(mat('gaz',r=.9),sc=3.,c0=(.04,.17,.05),c1=(.12,.32,.08),bump=.5);box(0,-4,-.10,70,60,.2,gr,0);box(0,0,-.25,400,400,.3,asph if 'asph' in globals() else mat('asz',(.06,.05,.09),.4),0);pl=plitka('dor',(.78,.58,.46),(.62,.42,.34),1.1,'xy',.22);box(0,-12,.015,8,34,.05,pl,0);cyl_=lathe(0,1.5,0,[(8.6,.0),(8.6,.05),(0,.05)],pl,96)
    box(0,16.5,5.2,30,9,10.4,st_,.1);box(0,16.5,10.6,31.4,10.4,.5,wh,.06);box(0,16.5,11.4,20,8,1.2,st_,.08);box(0,16.5,12.1,21,9,.3,wh,.05)
    for x in(-12.6,-9.4,-6.2,6.2,9.4,12.6):
        for z,h in((2.2,2.8),(7.2,2.6)): box(x,11.98,z,1.9,.12,h,ok,.02);box(x,11.93,z,.10,.16,h,wh,0);box(x,11.93,z,1.9,.16,.10,wh,0);box(x,11.9,z+h/2+.15,2.4,.3,.25,wh,.04);box(x,11.9,z-h/2-.12,2.3,.3,.18,wh,.04)
    box(0,11.98,2.1,3.0,.14,4.0,mat('dvr',(.20,.07,.03),.4),.05);box(0,11.95,6.9,3.6,.14,3.2,ok,.02);txt('EL JEFE',(0,11.8,9.35),(RX,0,0),1.0,E('elj',(1,.75,.2),1.6),.06)
    for x in(-4.4,-1.9,1.9,4.4): lathe(x,10.9,0,[(.42,0),(.42,.25),(.28,.35),(.25,3.9),(.38,4.1),(.42,4.3)],wh,28) if abs(x)>2 else None
    # фонтан: чаша, вода; на вершине замок (отдельно)
    lathe(0,1.5,0,[(3.3,0),(3.35,.75),(3.1,.85),(2.95,.72),(2.9,.2),(0,.2)],wh,72);cyl_=lathe(0,1.5,.52,[(2.95,0),(0,0)],voda('vfo',(.02,.25,.35),(.10,.50,.60),.05,.6),64);lathe(0,1.5,.2,[(.7,0),(.45,.4),(.5,1.0),(1.7,1.25),(1.75,1.4),(0,1.35)],wh,48)
    for sg in(-1,1):
        for i in range(1,5): [ball(sg*5.6+q*.55,-8-i*4.4+w*.5,.62+.18*(q==w),.72,mat('kst%d'%(i%2),((.05,.26,.10),(.10,.34,.08))[i%2],.8),(1,1,.95),24) for q,w in((-1,0),(1,0),(0,-1),(0,1),(0,0))]
        for i in range(3): palm(sg*(10.5+i*3),-1-i*6.5,7.5+i%2,i+sg)
        lamp(sg*6.,-5,-sg);box(sg*27,-6,1.6,.6,46,3.2,st_,.05);box(sg*17,-27,1.6,22,.6,3.2,st_,.05);box(sg*5.2,-27,2.2,1.1,1.1,4.4,wh,.05);lathe(sg*5.2,-27,4.4,[(.3,0),(.6,.3),(.5,.9),(0,1.1)],go,24)
        area((sg*9,2,7),(0,8,3),210,5,((1,.45,.35),(.6,.5,1))[sg>0]);area((sg*5,-14,6),(0,-6,0),200,5,((.5,.7,1),(1,.5,.65))[sg>0])
    area((0,6,2.2),(0,12,6.5),50,3,(1,.7,.4))
    for i in range(9): dom(-60+i*15,40+(i%3)*9,13,13,16+(i*7)%5*7,i)
    for i in range(9): dom(-60+i*15,-50-(i%3)*9,13,13,16+(i*7)%5*7,i+3)
MESTA['osobnyak']=osobnyak
def _mojka():
    L=18.;fl=noise(mat('mf',(.1,.15,.2),.05,coat=.8),sc=1.4,c0=(.03,.07,.11),c1=(.08,.16,.22),bump=.12,bd=.01);wt=plitka('wt',(.10,.42,.55),(.14,.52,.62),3.,'yz');box(0,L/2,-.05,14,L,.1,fl,0)
    for sg in(-1,1):
        box(sg*4.6,L/2,2.6,.3,L,5.4,wt,0)
        for z,c in((.9,'pink'),(3.9,'cy'),(4.6,'ye')): box(sg*4.40,L/2,z,.05,L,.09,NEON[c],0)
        for k in range(3):
            y=2+k*6.;box(sg*4.2,y,2.5,.35,.35,5,steel,.05);tube([(sg*4.0,y,.4),(sg*3.7,y,1.5),(sg*3.7,y,3.5),(sg*3.9,y,4.8)],.07,chrome);[lathe(sg*3.66,y,.9+j*.55,[(.07,0),(.03,.16)],mat('noz',(1,.7,.1),.3),12,rot=(0,-sg*RX,0)) for j in range(5)]
        box(sg*4.35,11,2.2,.06,3.2,1.5,dark,.04);txt('FOAM' if sg<0 else 'SHINE',(sg*4.28,11,2.2),(RX,0,-sg*RX),1.15,NEON['pink' if sg<0 else 'ye'],.02)
    box(0,L/2,5.35,9.4,L,.3,dark,0)
    for k in range(3): y=2+k*6.;box(0,y,4.95,8.6,.45,.35,steel,.06);[box(x,y+.05,4.72,.9,.22,.06,E('lm',(.75,.92,1),4),.02) for x in(-2.6,0,2.6)]
    for sg in(-1,1): tube([(sg*2.4,0,.06),(sg*2.4,L,.06)],.06,mat('rel',(1,.75,.05),.4))
    area((0,4,4.6),(0,6,0),120,3,(.7,.92,1));area((0,13,4.6),(0,11,0),110,3,(1,.55,.85))
def _sch(c,n):                                                        # щётка: стержень и щетина
    def f():
        r=random.Random(n);M=noise(mat('scm%s'%n,c,.8),sc=6.,c0=tuple(q*.55 for q in c),c1=c,bump=.6);tube([(0,0,0),(0,0,4.8)],.12,steel)
        for i in range(34):
            z=.35+i*.128
            for j in range(12): a=j*.5236+i*.27;l=r.uniform(.72,.98);x,y=l*math.cos(a+.22),l*math.sin(a+.22);tube([(.1*math.cos(a),.1*math.sin(a),z),(.5*math.cos(a+.05),.5*math.sin(a+.05),z-.02),(x,y,z-.12)],.055,M)
    return f
def mojka(k0,k1):
    global sky
    sky=nebo2([(0,(.10,.20,.30)),(1,(.2,.4,.55))]);koll('mo',_mojka);koll('scr',_sch((1.,.10,.40),1));koll('scs',_sch((.05,.45,.95),2))
    for k in range(k0-1,k1+2): ekz('mo').location=(0,-18.*k,0)
    for j,(sg,y) in enumerate(T.SCH): akt('sc%d'%j,'scr' if j%4 in(0,3) else 'scs')
    yv=T.YVX;box(0,yv+.2,2.6,9.4,.3,5.4,E('vyh2',(1,.45,.60),.9),0) if 0 else None
    koll('arka',lambda:[box(sg*3.3,0,2.3,.5,.9,4.6,mat('arp',(.95,.15,.45),.3),.08) for sg in(-1,1)]+[box(0,0,4.45,7.1,.9,.55,mat('arp',(.95,.15,.45),.3),.08),txt('PREMIUM',(0,.5,4.45),(RX,0,math.pi),.55,E('prt',(1,.9,.95),3.),.02),txt('PREMIUM',(0,-.5,4.45),(RX,0,0),.55,E('prt',(1,.9,.95),3.),.02)]);akt('ark','arka')
MESTA['mojka']=mojka
def komnata(k0,k1):                                                   # гостиная Германии: диван, торшер, телевизор, окно, вешалка
    global sky
    sky=nebo2([(0,(.10,.08,.18)),(1,(.03,.03,.10))]);wl=noise(mat('kow',r=.8),sc=1.6,c0=(.12,.20,.26),c1=(.17,.27,.33),bump=.08);fl=plitka('kof',(.32,.17,.09),(.24,.12,.06),.9,'xy',.35);wo=mat('wod',(.30,.15,.07),.45);cr=mat('kcr',(.85,.80,.70),.7)
    box(0,0,-.05,12,12,.1,fl,0);box(0,3.6,2.4,12,.2,5,wl,0);box(-6,0,2.4,.2,12,5,wl,0);box(6,0,2.4,.2,12,5,wl,0);box(0,3.46,.10,12,.08,.2,cr,.01);box(.4,.6,.012,5.4,3.6,.03,noise(mat('kov',r=.95),sc=4,c0=(.45,.10,.10),c1=(.62,.18,.14),bump=.4),.01)
    so=noise(mat('div2',r=.85),sc=5,c0=(.40,.25,.08),c1=(.60,.38,.12),bump=.25)                 # диван
    box(1.1,2.2,.42,3.6,1.3,.5,so,.12);box(1.1,2.85,1.05,3.6,.45,1.2,so,.16);[box(1.1+sg*1.85,2.2,.70,.45,1.35,.95,so,.16) for sg in(-1,1)];[box(1.1+sg*.82,2.05,.74,1.58,1.1,.24,so,.10) for sg in(-1,1)];box(2.35,2.35,1.12,.62,.25,.62,mat('pod',(.75,.08,.10),.8),.12,(-.25,.15,0))
    tube([(3.75,2.6,0),(3.75,2.6,2.3)],.03,wo);lathe(3.75,2.6,0,[(.32,0),(.30,.05),(0,.07)],wo,32);lathe(3.75,2.6,2.15,[(.48,0),(.30,.62)],mat('abj',(1,.80,.50),.8,em=(1,.62,.28),es=2.2),40);L_=bpy.data.lights.new('tor','POINT');L_.energy=95;L_.color=(1,.66,.36);L_.shadow_soft_size=.3;o=link('tor',L_);o.location=(3.6,2.2,2.2)
    box(1.1,3.44,2.75,3.0,.08,1.7,E('knoch',(.10,.10,.28),.9),0);[box(1.1+x,3.38,2.75,.08,.08,1.8,cr,.01) for x in(-1.5,0,1.5)];[box(1.1,3.38,2.75+z,3.1,.08,.08,cr,.01) for z in(-.88,.88)]
    r=random.Random(4);[box(1.1-1.35+i*.27,3.395,2.1+r.uniform(0,.35),.2,.01,.5+r.uniform(0,.5),mat('kdom',(.03,.03,.08),.6),0) for i in range(11)];[box(1.1+r.uniform(-1.4,1.4),3.385,2.0+r.uniform(0,.6),.05,.01,.06,E('koo',(1,.75,.35),3),0) for i in range(26)]
    for sg in(-1,1): box(1.1+sg*1.85,3.30,2.55,.55,.14,2.5,mat('sht',(.50,.08,.10),.8),.06)
    # тумба и телевизор слева, развёрнут к нам
    tv=link('tvk',None);tv.location=(-2.35,1.55,0);tv.rotation_euler=(0,0,.42);n0=set(s.collection.objects)
    box(0,.1,.32,2.6,.7,.64,wo,.04);box(0,.05,1.50,2.44,.12,1.44,dark,.05);box(0,.05,.72,.5,.3,.14,dark,.03);box(0,-.02,1.50,2.28,.02,1.28,E('tve',(.55,.45,.75),.55),0);flam(1.05,.05,.64,.42)
    for o in set(s.collection.objects)-n0: o.parent=tv
    area((-1.7,.2,1.6),(.8,1.6,1.),60,1.2,(.65,.60,1.))
    box(.35,.35,.36,1.6,.8,.08,wo,.04);[box(.35+a*.7,.35+b*.3,.17,.07,.07,.34,wo,.01) for a in(-1,1) for b in(-1,1)];lathe(.0,.30,.40,[(.12,0),(.14,.22),(.12,.22),(.10,.03),(0,.03)],mat('kru',(.90,.85,.20),.3,coat=1.),32);lathe(.8,.35,.40,[(.20,0),(.30,.16),(.27,.16),(0,.05)],cr,32)
    for i in range(9): ball(.8+.13*math.cos(i*2.4)*(i%3)/2,.35+.13*math.sin(i*2.4)*(i%3)/2,.55+.02*(i%2),.06,mat('pop',(.95,.88,.62),.8),(1,1,.9),12)
    box(4.9,3.40,2.35,1.3,.08,.16,wo,.02);[tube([(4.55+i*.7,3.36,2.30),(4.55+i*.7,3.2,2.32),(4.55+i*.7,3.2,2.42)],.02,steel) for i in(0,1)];box(-.95,3.44,2.75,.75,.06,.95,wo,.03);box(-.95,3.40,2.75,.60,.03,.80,cr,.01);txt('COP OF',(-.95,3.38,2.90),(RX,0,0),.15,dark,.004);txt('THE YEAR',(-.95,3.38,2.70),(RX,0,0),.13,dark,.004)
    area((1.2,-3.0,3.4),(1.0,2.0,.9),120,2.5,(1,.80,.62));area((-3,-2.5,3.),(0,2,1.),50,2.5,(.6,.7,1))
MESTA['komnata']=komnata
