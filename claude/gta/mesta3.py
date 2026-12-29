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
    sky=nebo2([(0,(.95,.42,.30)),(.05,(.70,.28,.42)),(.16,(.28,.16,.40)),(.45,(.06,.08,.22)),(1,(.02,.03,.12))]);box(0,-300,-.1,260,1400,.2,voda('bvo',(.010,.045,.050),(.03,.11,.09),.045,.5),0);koll('bo',_derevya)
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
    for k in range(k0-1,k1+2): ekz('mb').location=(0,-70.*k,0)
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
