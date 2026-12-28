# gorod.py — ночной город для погони (Блендер). python3.13 gorod.py масштаб проб папка вид(pered|bok|perek|tupik) от до
# улица повторяется каждые L метров, поэтому NF кадров вида «pered»/«bok» складываются в бесконечный круг
import sys,os;sys.path.insert(0,'/home/claude/z');AR=sys.argv[:];VID=AR[4];sys.argv=AR[:1]+AR[1:3]+['x']
exec(open('/home/claude/z/lib3d.py').read().split('# ---- материалы')[0])
lerp=lambda a,b,t:a+(b-a)*t
def area(loc,to,e,sz,c):
    L_=bpy.data.lights.new('a','AREA');L_.energy=e;L_.size=sz;L_.color=c;o=link('a',L_);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();o.visible_glossy=False;return o
L=96.;NF=64                                                            # 96 м за 64 кадра = 45 м/с
random.seed(11)
def E(n,c,e): return mat(n,c,.5,em=c,es=e)
road=noise(mat('road',r=.16,coat=.35),scale=(1,1,1),sc=.9,c0=(.012,.010,.020),c1=(.045,.036,.060),bump=.10,bd=.01)
walk=noise(mat('walk',r=.45),sc=2.,c0=(.16,.11,.17),c1=(.30,.20,.28),bump=.12,bd=.01)
kerb=mat('kerb',(.55,.42,.50),.5);line=mat('line',(.95,.85,.55),.45,em=(1,.85,.5),es=.35);wl=mat('wl',(.9,.9,.95),.45,em=(.9,.9,1),es=.25)
dark=mat('dark',(.02,.018,.03),.4,.5);pal=noise(mat('trunk',r=.8),scale=(1,1,6),sc=3,c0=(.10,.05,.05),c1=(.30,.16,.12),bump=.5,bd=.03)
leaf=mat('leaf',(.03,.30,.13),.45,em=(.03,.16,.13),es=.5);leaf2=mat('leaf2',(.10,.42,.12),.45,em=(.10,.16,.06),es=.5)
NE=[('pink',(1,.06,.42)),('cy',(.04,.75,1)),('or',(1,.32,.05)),('vi',(.45,.10,1)),('gr',(.10,1,.45)),('ye',(1,.75,.10))]
NEON={k:E('n_'+k,c,3.2) for k,c in NE}
FONT=bpy.data.fonts.load('/home/claude/f/a.ttf')
WALLS=[noise(mat('w%d'%i,r=.7),sc=1.5,c0=tuple(v*.62 for v in c),c1=c,bump=.12,bd=.02) for i,c in enumerate(((.62,.20,.36),(.12,.36,.46),(.66,.34,.16),(.32,.18,.50),(.60,.52,.36),(.14,.40,.32)))]
def nutro(M,col,sc,mp):                                              # пятна мебели и штор внутри окна
    T=M.node_tree;k=T.links;b=T.nodes['Principled BSDF'];g=nd(M,'ShaderNodeNewGeometry');m=nd(M,'ShaderNodeMapping');m.inputs['Scale'].default_value=mp;k.new(g.outputs['Position'],m.inputs[0]);v=nd(M,'ShaderNodeTexVoronoi');v.distance='CHEBYCHEV';v.inputs['Scale'].default_value=sc;k.new(m.outputs[0],v.inputs['Vector']);sp=nd(M,'ShaderNodeSeparateColor');k.new(v.outputs['Color'],sp.inputs[0]);mr=nd(M,'ShaderNodeMapRange');mr.inputs['To Min'].default_value=.18;mr.inputs['To Max'].default_value=1.15;k.new(sp.outputs[0],mr.inputs[0]);x=nd(M,'ShaderNodeVectorMath');x.operation='SCALE';k.new(col,x.inputs[0]);k.new(mr.outputs[0],x.inputs['Scale']);k.new(x.outputs[0],b.inputs['Emission Color'])
def shopmat(n,c):
    M=mat(n,(.02,.02,.03),.06,.1,em=c,es=1.35);rgb=nd(M,'ShaderNodeRGB');rgb.outputs[0].default_value=(*c,1);nutro(M,rgb.outputs[0],1.9,(1,1,1.5));return M
def txt(t,loc,rot,size,M,ext=.05):
    c=bpy.data.curves.new('t','FONT');c.body=t;c.font=FONT;c.size=size;c.extrude=ext;c.align_x='CENTER';c.align_y='CENTER';c.materials.append(M);o=link('t',c);o.location=loc;o.rotation_euler=rot;return o
SHOPS=['DONUTS','SURF SHOP','PAWN','TACOS','LASER TAG','CAR WASH','ICE CREAM','BOWLING','FLAMINGO','PIZZA','ARCADE','SNEAKERS','JUICE BAR','VINYL','KARAOKE','BURGERS'];BLD=['HOTEL','MOTEL','DINER','CLUB'];_n=[0]
def winmat(n,cw,seed):                                                 # окна: часть горит, внутри мягкий свет
    M=mat(n,(.03,.03,.05),.08,.2);T=M.node_tree;k=T.links;b=T.nodes['Principled BSDF'];g=nd(M,'ShaderNodeNewGeometry');r=nd(M,'ShaderNodeValToRGB');r.color_ramp.interpolation='CONSTANT';e=r.color_ramp.elements;e[0].color=(.01,.012,.03,1);e[1].position=.42;e[1].color=(*cw,1);q=e.new(.66);q.color=(cw[0]*.35,cw[1]*.35,cw[2]*.4,1);q=e.new(.80);q.color=(1,.35,.55,1);q=e.new(.88);q.color=(.2,.7,1,1)
    k.new(g.outputs['Random Per Island'],r.inputs[0]);nutro(M,r.outputs[0],1.5,(1.4,.9,.8));b.inputs['Emission Strength'].default_value=1.25;return M
WM=[winmat('wm0',(1,.62,.24),1),winmat('wm1',(1,.78,.42),2)]
def quads(Q,M):
    v=[];f=[]
    for q in Q: a=len(v);v+=q;f.append((a,a+1,a+2,a+3))
    me=bpy.data.meshes.new('q');me.from_pydata(v,[],f);me.materials.append(M);return link('q',me)
def build(sg,y0,w,d,h,style,x=11.):                                   # дом у тротуара: sg сторона, y0 начало вдоль улицы
    W_=WALLS[style%6];X=sg*(x+d/2);box(X,y0+w/2,h/2,d,w,h,W_,.06);face=sg*x;Q=[];nz_=max(1,int((h-4.4)/3));ny=max(1,int(w/2.6));fx=face-sg*.03
    n1=list(NEON.values())[(style*2+1)%6];n2=list(NEON.values())[(style*3+2)%6]
    for i in range(nz_):
        z=4.6+i*3
        for j in range(ny):
            y=y0+w*(j+.5)/ny;Q.append([(fx,y-.78,z),(fx,y+.78,z),(fx,y+.78,z+1.7),(fx,y-.78,z+1.7)]);box(face-sg*.06,y,z-.1,.22,1.9,.12,kerb,0)
        if style%3==0: box(face-sg*.5,y0+w/2,z-.35,1.0,w*.94,.14,W_,.03);box(face-sg*.98,y0+w/2,z+.12,.05,w*.94,.05,n2,0)
    for j in range(max(1,int(d/2.6))):                                 # торцы видно вдоль улицы
        for i in range(nz_):
            xx=face+sg*(1.4+j*2.6);z=4.6+i*3
            if abs(xx)<x+d-1.: [Q.append([(xx-.75,yy,z),(xx+.75,yy,z),(xx+.75,yy,z+1.7),(xx-.75,yy,z+1.7)]) for yy in(y0-.03,y0+w+.03)]
    quads(Q,WM[style%2])
    # первый этаж: витрина, козырёк, вывеска
    quads([[(fx,y0+.5+k*(w-1)/3+.12,.5),(fx,y0+.5+(k+1)*(w-1)/3-.12,.5),(fx,y0+.5+(k+1)*(w-1)/3-.12,2.9),(fx,y0+.5+k*(w-1)/3+.12,2.9)] for k in range(3)],shopmat('shop%d%d'%(style,int(y0)),[(1,.42,.12),(.18,.62,1),(1,.25,.55)][_n[0]%3]))
    box(face-sg*.75,y0+w/2,3.25,1.5,w*.92,.16,W_,.03);box(face-sg*1.5,y0+w/2,3.25,.07,w*.92,.10,n1,0)
    for zz in(h-.05,): box(face-sg*.05,y0+w/2,zz,.12,w,.12,n1,0);[box(X,yy,zz,d,.12,.12,n1,0) for yy in(y0,y0+w)]
    quads([[(fx-sg*.02,y0+.5+k*(w-1)/3-.06+q,.5),(fx-sg*.02,y0+.5+k*(w-1)/3+.06+q,.5),(fx-sg*.02,y0+.5+k*(w-1)/3+.06+q,2.9),(fx-sg*.02,y0+.5+k*(w-1)/3-.06+q,2.9)] for k in range(3) for q in((w-1)/6,)]+[[(fx-sg*.02,q[0][1]+.73,q[0][2]),(fx-sg*.02,q[0][1]+.83,q[0][2]),(fx-sg*.02,q[0][1]+.83,q[0][2]+1.7),(fx-sg*.02,q[0][1]+.73,q[0][2]+1.7)] for q in Q if q[0][0]==q[1][0]],dark)
    name=SHOPS[_n[0]%16];_n[0]+=1;Rz=(math.pi/2,0,-sg*math.pi/2);box(face-sg*.12,y0+w/2,3.85,.12,w*.62,.92,dark,.03);txt(name,(face-sg*.22,y0+w/2,3.85),Rz,.86,n1)
    if style%2:                                                        # вертикальная вывеска поперёк улицы, читается вдоль дороги
        wd=BLD[_n[0]%4];hh=len(wd)*.95+.4;box(face-sg*1.05,y0+w*.5,5.0+hh/2,1.25,.18,hh,dark,.05);[box(face-sg*1.05+q,y0+w*.5,5.0+hh/2,.06,.26,hh+.1,n2,0) for q in(-.66,.66)]
        for k_,ch in enumerate(wd): txt(ch,(face-sg*1.05,y0+w*.5-.14,5.0+hh-.67-k_*.95),(math.pi/2,0,0),.98,n1,.03)
    for k in range(3):                                                 # полосатая маркиза и кадки
        if style%3!=0: [box(face-sg*.8,y0+w*.06+(j+.5)*w*.88/12,3.02,1.5,w*.88/12,.05,(kerb if j%2 else W_),0,(0,sg*.16,0)) for j in range(12)] if k==0 else None
    box(X,y0+w*.3,h+.8,2,2,1.6,dark,.05)
def palm(x,y,h,sd):
    r=random.Random(sd);lx=r.uniform(-.5,.5);P=[(x+lx*(k/6)**2,y,h*k/6) for k in range(7)];tube(P,.17,pal);tx,tz=x+lx,h;v=[];f=[];n=16
    for a in range(17):
        A=a*6.283/13+r.uniform(-.2,.2);le=r.uniform(2.3,3.1);dr=r.uniform(1.1,2.2);up=r.uniform(.5,1.2);dx,dy=math.cos(A),math.sin(A);C=[(tx+dx*le*u,y+dy*le*u,tz+up*math.sin(u*2.2)*.8-dr*u*u) for u in[i/n for i in range(n+1)]]
        for i in range(1,n):                                          # пёрышки по обе стороны
            u=i/n;w=.62*math.sin(math.pi*min(1,u*.9+.08))+.08;p=C[i];q=C[min(n,i+1)];ww=.10
            for s2 in(1,-1):
                sx,sy=-dy*s2,dx*s2;b=len(v);v+=[p,(p[0]+dx*.34,p[1]+dy*.34,p[2]-.02),(p[0]+dx*.42+sx*w,p[1]+dy*.42+sy*w,p[2]-.38*w-.1)];f.append((b,b+1,b+2))
    me=bpy.data.meshes.new('pl');me.from_pydata(v,[],f);me.materials.append(leaf if sd%2 else leaf2);link('pl',me)
def lamp(x,y,sg,c=(1,.72,.40)):
    tube([(x,y,0),(x,y,5.6),(x-sg*.5,y,6.3),(x-sg*1.7,y,6.4)],.07,dark);box(x-sg*1.7,y,6.34,.8,.26,.08,E('lamp',c,7),.02)
def parked(x,y,col,sg):                                               # припаркованная машина, простая, но с формой
    m=mat('pc%d'%int(y*10+x*7),col,.18,.3,coat=1.);g=mat('pg',(.02,.03,.05),.04);box(x,y,.62,1.8,4.2,.62,m,.20);box(x,y+.15,1.12,1.5,2.2,.55,g,.22);box(x,y+.15,1.36,1.36,1.7,.12,m,.05)
    for a in(-1,1):
        for b in(-1.3,1.3): o=lathe(x+a*.82-.1,y+b,.34,[(.34,0),(.34,.2)],dark,24,rot=(0,math.pi/2,0))
    for a in(-.6,.6): box(x+a,y-2.1,.68,.34,.05,.14,E('tl',(1,.03,.02),7),.02);box(x+a,y+2.1,.68,.34,.05,.14,E('hl',(1,.92,.75),7),.02)
PLAN=[(1,0,11,9,16,1),(1,11.8,9,9,10.5,0),(1,21.6,12,10,22,3),(1,34.6,12.6,9,13.5,5),(-1,0,13,9,13.5,2),(-1,13.8,9,10,20,4),(-1,23.6,11.4,9,10.5,3),(-1,35.8,11.4,10,17,0),(1,48,13,10,13.5,2),(1,61.8,10,9,19,4),(1,72.6,11,9,10.5,1),(1,84.4,10.8,10,17,0),(-1,48,10,9,17,5),(-1,58.8,13,10,10.5,1),(-1,72.6,9,9,22,3),(-1,82.4,12.8,9,13.5,2)]
def street(k0,k1):
    for k in range(k0,k1):
        y=k*L
        for sg,y0,w,d,h,st in PLAN: build(sg,y+y0,w,d,h,st)
        for i in range(12):
            for sg in(-1,1): box(sg*2.3,y+4+i*8,.012,.16,3.6,.012,line,0)
        for sg in(-1,1):
            box(sg*6.9,y+L/2,.012,.14,L,.012,wl,0);box(sg*7.35,y+L/2,.08,.22,L,.18,kerb,0)
            for i in range(8): palm(sg*8.2,y+3+i*12+(3 if sg<0 else 0),7.2+1.3*((i*7+sg)%3),i*2+(sg>0))
            for i in range(4): lamp(sg*7.8,y+9+i*24+(6 if sg<0 else 0),sg)
        parked(6.0,y+15,(.05,.35,.75),1);parked(6.0,y+38,(.85,.65,.10),1);parked(-6.0,y+27,(.55,.10,.55),-1);parked(6.0,y+71,(.10,.55,.40),1);parked(-6.0,y+58,(.85,.80,.75),-1);parked(-6.0,y+84,(.70,.12,.12),-1)
        for sg,yy,c in((1,8,(1,.2,.55)),(-1,20,(.15,.7,1)),(1,30,(.6,.25,1)),(-1,42,(1,.45,.15)),(1,56,(.1,.8,.9)),(-1,66,(1,.15,.5)),(1,80,(1,.4,.1)),(-1,90,(.5,.25,1))): area((sg*8.8,y+yy,3.0),(0,y+yy,0),300,4,c)
    ym=(k0+k1)/2*L;le=(k1-k0)*L;box(0,ym,-.1,15,le,.2,road,0)
    for sg in(-1,1): box(sg*12.4,ym,.05,10,le,.2,walk,0)
def sky(W):                                                           # закатное небо градиентом
    T=W.node_tree;k=T.links;b=T.nodes['Background'];tc=T.nodes.new('ShaderNodeTexCoord');sx=T.nodes.new('ShaderNodeSeparateXYZ');r=T.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.0;e[0].color=(1,.40,.16,1);e[1].position=1;e[1].color=(.025,.012,.11,1)
    for p,c in((.07,(.95,.20,.25)),(.20,(.50,.07,.34)),(.42,(.13,.03,.24))): q=e.new(p);q.color=(*c,1)
    k.new(tc.outputs['Generated'],sx.inputs[0]);k.new(sx.outputs[2],r.inputs[0]);k.new(r.outputs[0],b.inputs[0])
def cam(loc,to,lens): 
    C=bpy.data.cameras.new('c');C.sensor_width=36;C.lens=lens;o=link('c',C);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();s.camera=o;return o
def setup(ex=.3,ws=.55):
    W=bpy.data.worlds.new('w');s.world=W;W.use_nodes=True;sky(W);W.node_tree.nodes['Background'].inputs[1].default_value=ws
    s.render.resolution_x,s.render.resolution_y=1920,1080;s.render.resolution_percentage=int(SC*100);c=s.cycles;c.samples=SPP;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.use_adaptive_sampling=True;c.adaptive_threshold=.12;c.adaptive_min_samples=4;c.max_bounces=3;c.diffuse_bounces=1;c.glossy_bounces=2;c.transmission_bounces=0;c.use_light_tree=True;c.sample_clamp_indirect=3;c.caustics_reflective=c.caustics_refractive=False
    s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Very High Contrast';s.view_settings.exposure=ex;s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=95;s.render.use_persistent_data=True
def move(o,axis_y,n):                                                 # камера едет вдоль улицы, смаз настоящий
    y=o.location.y
    for f in(-1,n+1): o.location.y=y+axis_y*f*L/NF;o.keyframe_insert('location',frame=f)
    ac=o.animation_data.action
    try: fc=ac.fcurves
    except AttributeError: fc=[c for l_ in ac.layers for st in l_.strips for b in st.channelbags for c in b.fcurves]
    for c in fc:
        for k in c.keyframe_points: k.interpolation='LINEAR'
    s.render.use_motion_blur=True;s.render.motion_blur_shutter=.5
if VID in('tupik','tupik2'):                                          # глухой переулок: темно / залит фарами
    bw=[noise(mat('bw%d'%i,r=.8),scale=(1,1,1),sc=6,c0=a_,c1=b_,bump=.4,bd=.02) for i,(a_,b_) in enumerate((((.10,.035,.045),(.30,.10,.10)),((.05,.06,.10),(.16,.17,.26)),((.09,.05,.12),(.26,.15,.32))))]
    def kirp(x0,x1,y0,y1,zt,M,ax):                                    # кирпичная стена рядами
        z=0;j=0
        while z<zt:
            u=(x0 if ax=='x' else y0)-(j%2)*.22;e=(x1 if ax=='x' else y1)
            V_=[]
            while u<e: V_.append(u);u+=.46
            for u in V_: 
                if random.random()<.985: (box(u+.21,y0,z+.09,.43,.14,.17,M,0) if ax=='x' else box(x0,u+.21,z+.09,.14,.43,.17,M,0))
            z+=.2;j+=1
    kirp(-7,7,15,15,6.4,bw[0],'x');box(0,15.2,3.4,15,.3,7,dark,0)
    for sg in(-1,1): box(sg*6.4,6,4.5,.5,20,9,bw[1 if sg<0 else 2],0);kirp(sg*6.1,sg*6.1,3,15,4.4,bw[1 if sg<0 else 2],'y')
    box(0,6,-.05,14,24,.1,road,0)
    gz=mat('gz',(.03,.22,.14),.45,.4);yl=mat('yl',(.85,.6,.05),.5);pk=mat('pk',(1,.18,.45),.35,coat=.6,em=(1,.12,.4),es=.35)
    def bak(x,y,r): o=[box(x,y,.75,2.0,1.2,1.2,gz,.05),box(x,y-.1,1.45,2.1,1.35,.16,dark,.05,(-.12,0,0))]+[box(x+k*.6,y-.62,.75,.10,.06,1.1,gz,.02) for k in(-1,0,1)]
    bak(-4.6,11.6,0);bak(4.7,9.4,0)
    for x,y,k in((-3.2,12.6,.55),(-2.5,13.1,.45),(3.4,12.8,.5),(5.3,11.4,.42)): ball(x,y,k*.7,k,mat('bag%d'%int(x*10),(.02,.02,.03),.25,coat=.5),(1,1,.95))
    for x,y,w in((2.2,13.6,.9),(2.9,13.9,.7),(2.4,13.7,.6)): box(x,y,w/2+(.9 if w<.65 else 0),w,w,w,noise(mat('cb%d'%int(w*10),r=.8),sc=4,c0=(.25,.14,.07),c1=(.42,.26,.14)),.01,(0,0,.3*w))
    for z in(3.0,5.4):                                                # пожарная лестница
        box(5.3,10.5,z,1.5,4.2,.08,dark,0);[box(4.6,8.5+k*.35,z+.5,.03,.03,1.,dark,0) for k in range(13)];box(4.6,10.5,z+1.,.05,4.2,.05,dark,0)
    for k in range(9): box(4.9,9.2+k*.28,3.1+k*.27,.9,.24,.04,dark,0)
    box(0,14.86,4.35,4.6,.12,1.35,dark,.04);txt('NO EXIT',(0,14.72,4.35),(math.pi/2,0,0),1.15,NEON['pink'],.05);[box(0,14.74,4.35+q,4.7,.06,.06,NEON['cy'],0) for q in(-.68,.68)]
    tube([(-6,9,4.6),(-3,9,4.2),(0,9,4.05),(3,9,4.2),(6,9,4.6)],.015,dark)
    for i,(x,c) in enumerate(((-4.6,(.62,.62,.7)),(-3.5,(.7,.18,.14)),(3.4,(.12,.32,.62)),(4.5,(.7,.5,.12)))): box(x,9,3.78+abs(x)*.045,.62,.03,.78,mat('cl%d'%i,c,.8),.01,(.05,0,.03*i))
    # розовый фламинго из пластика, спрятан у ящиков
    fx,fy=-4.75,7.2;tube([(fx,fy,0),(fx,fy,.62)],.018,dark);ball(fx,fy,.80,.20,pk,(1.35,.7,.85));tube([(fx-.18,fy,.88),(fx-.36,fy,1.05),(fx-.24,fy,1.25),(fx-.30,fy,1.42),(fx-.42,fy,1.40)],.045,pk);ball(fx-.42,fy,1.40,.07,pk);box(fx-.50,fy,1.36,.10,.04,.05,dark,.01)
    o=cam((0,-5.2,1.75),(0,12,2.35),25);setup(1.0 if VID=='tupik' else .45,.3);area((0,13,4.0),(0,8,1),420,3,(1,.12,.45));area((-3,2,6),(0,9,0),420,3,(.25,.45,1));area((3.4,5,5.6),(1,11,0),420,1.6,(1,.62,.30))
    for sg in(-1,1): quads([[(sg*6.14,y,5.2),(sg*6.14,y+1.3,5.2),(sg*6.14,y+1.3,7.0),(sg*6.14,y,7.0)] for y in(4.2,7.4,12.2)],WM[sg>0])
    if VID=='tupik2': area((-3,-5,2.4),(0,14,2),950,1.0,(1,.90,.72));area((3,-5,2.4),(0,14,2),950,1.0,(.85,.90,1))
OUTD,a,b=AR[3],int(AR[5]),int(AR[6]);os.makedirs(OUTD,exist_ok=True)
if VID=='pered':  street(-1,3);o=cam((0,0,1.75),(0,40,2.75),24);setup();move(o,-1,NF)     # смотрим назад, на полицию: дома уходят
if VID=='bok':    street(-1,2);o=cam((6.4,30,1.75),(-11,30,3.1),19);setup();move(o,1,NF)    # сбоку: город летит влево
if VID in('stoit','stoit2'): street(-1,2);o=cam((6.4,30,1.75),(-11,30,3.1),19) if VID=='stoit' else cam((-6.2,46,1.75),(11,46,3.1),19);setup()
if VID=='proba': street(-1,1);o=cam((3,14,1.75),(-11,34,5.1),19);setup()
if VID=='perek':  street(-3,0);street(1,3);o=cam((0,-14,3.0),(0,30,2.2),24);setup()
for f in range(a,b):
    p='%s/%03d.jpg'%(OUTD,f)
    if os.path.exists(p): continue
    s.frame_set(f);s.render.filepath=p;bpy.ops.render.render(write_still=True)
