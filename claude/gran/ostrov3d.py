# island
exec(open('/home/claude/gran/bl0.py').read())
import random;R=random.Random(7);rs=np.random.RandomState(4)
def fb(x,y,s,o=4,sd=0):
    r=np.zeros_like(x);a=1.
    for i in range(o): p=rs.uniform(0,6.28,6);f=2**i/s;r+=a*(np.sin(x*f*1.3+p[0]+1.3*np.sin(y*f+p[1]))*np.cos(y*f*1.1+p[2]+np.sin(x*f*.8+p[3])));a*=.5
    return r
gr,_=noise(mat('trava',r=.85),2.6,(.085,.30,.030),(.26,.56,.070),.5,.05,det=8);zem,_=noise(mat('zemlya',r=.95),5,(.20,.10,.045),(.42,.25,.12),.7,.06)
def setka(x0,x1,y0,y1,n,m,fz,M):
    X,Y=np.meshgrid(np.linspace(x0,x1,n),np.linspace(y0,y1,m));Z=fz(X,Y);i=np.arange(n*m).reshape(m,n);return mesh('g',np.c_[X.ravel(),Y.ravel(),Z.ravel()],np.c_[i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel()],M)
def smes(a,b,z0,z1):                                               # земля у воды, трава выше
    M=bpy.data.materials.new('mx');M.use_nodes=True;T=M.node_tree;N=T.nodes.new;L=T.links.new;out=[q for q in T.nodes if q.type=='OUTPUT_MATERIAL'][0]
    def col(c0,c1,sc):
        g=N('ShaderNodeNewGeometry');n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=8;L(g.outputs['Position'],n.inputs['Vector']);r=N('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.36;e[1].position=.64;e[0].color=(*c0,1);e[1].color=(*c1,1);L(n.outputs[0],r.inputs[0]);return r,n,g
    ra,na,g=col(*a);rb,_,_=col(*b);sx=N('ShaderNodeSeparateXYZ');L(g.outputs['Position'],sx.inputs[0]);mr=N('ShaderNodeMapRange');mr.inputs['From Min'].default_value=z0;mr.inputs['From Max'].default_value=z1;L(sx.outputs['Z'],mr.inputs[0]);mx=N('ShaderNodeMixRGB');L(mr.outputs[0],mx.inputs[0]);L(ra.outputs[0],mx.inputs[1]);L(rb.outputs[0],mx.inputs[2]);b_=T.nodes['Principled BSDF'];b_.inputs['Roughness'].default_value=.88;L(mx.outputs[0],b_.inputs['Base Color']);B_=N('ShaderNodeBump');B_.inputs['Strength'].default_value=.45;B_.inputs['Distance'].default_value=.05;L(na.outputs[0],B_.inputs['Height']);L(B_.outputs[0],b_.inputs['Normal']);return M
MG=smes(((.30,.17,.08),(.62,.42,.22),5),((.10,.34,.035),(.30,.62,.08),2.4),.16,.34)
sm=lambda u:(lambda u:u*u*(3-2*u))(np.clip(u,0,1))
def ost(X,Y): d=np.hypot(X/5.1,Y/2.35)+.05*np.sin(np.arctan2(Y,X)*5+1);return -.35+.87*sm((1.12-d)/.24)+.02*fb(X,Y,.6)*sm((1-d)/.2)
setka(-7,7,-4,4,280,160,ost,MG)
def ber(sg):
    def f(X,Y): x=sg*X;k=8.4+.5*np.sin(Y*.33+sg)+.25*np.sin(Y*.9);u=x-k;return -.5+1.15*sm(u/.8)+.06*fb(X,Y,1.4)*sm(u)+sm((u-9)/26)*3.2*(1+.25*fb(X,Y,9))
    return f
for sg in(-1,1): setka(min(sg*7,sg*50),max(sg*7,sg*50),-12,60,300,420,ber(sg),MG)
# Пиренеи
GM=smes(((.16,.34,.16),(.26,.46,.20),.5),((.40,.44,.58),(.60,.64,.78),.35),6,15)
def gory(X,Y): return -2+(9+7*np.exp(-((X-3)/16)**2)+5*np.exp(-((X+26)/12)**2))*sm((Y-46)/34)*(1+.34*fb(X,Y,9,6))
setka(-110,110,44,120,420,200,gory,GM)
# вода
V=mat('voda',(.02,.30,.42),.06,Coat_Weight=.6);T=V.node_tree;nz=T.nodes.new('ShaderNodeTexNoise');nz.noise_dimensions='4D';nz.inputs['Scale'].default_value=1.5;nz.inputs['Detail'].default_value=4;g=T.nodes.new('ShaderNodeNewGeometry');T.links.new(g.outputs['Position'],nz.inputs['Vector']);B_=T.nodes.new('ShaderNodeBump');B_.inputs['Strength'].default_value=.35;B_.inputs['Distance'].default_value=.10;T.links.new(nz.outputs[0],B_.inputs['Height']);T.links.new(B_.outputs[0],T.nodes['Principled BSDF'].inputs['Normal'])
mesh('v',[(-120,-20,0),(120,-20,0),(120,130,0),(-120,130,0)],[(0,1,2,3)],V)
# деревья
kora,_=noise(mat('kora',r=.9),6,(.10,.05,.025),(.30,.17,.09),.6,.03,(1,1,.3));LI=[]
for c0,c1 in(((.035,.22,.025),(.17,.50,.055)),((.06,.28,.02),(.34,.60,.06)),((.03,.17,.05),(.10,.40,.12))): LI.append(noise(mat('l%d'%len(LI),r=.7),7,c0,c1,.9,.10,det=6)[0])
def krona(M):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5,radius=1);o=bpy.context.object;n=len(o.data.vertices);v=np.zeros(n*3,np.float32);o.data.vertices.foreach_get('co',v);v=v.reshape(-1,3);w=1+.13*fb(v[:,0]*1+v[:,2],v[:,1]*1+v[:,2]*.7,.28,4);v*=w[:,None];v[:,2]*=.86;o.data.vertices.foreach_set('co',v.ravel());o.data.polygons.foreach_set('use_smooth',np.ones(len(o.data.polygons),bool));o.data.materials.append(M);me=o.data;bpy.data.objects.remove(o);return me
KR=[krona(M) for M in LI for _ in range(2)]
bpy.ops.mesh.primitive_cone_add(vertices=14,radius1=1,radius2=.55,depth=1,location=(0,0,.5));STV=bpy.context.object;bpy.ops.object.transform_apply(location=True);STV.data.materials.append(kora);bpy.data.objects.remove(STV,do_unlink=False) if 0 else None;STV.hide_render=True
def derevo(x,y,z,h,k=None):
    k=R.randrange(6) if k is None else k;o=link('st',STV.data);o.location=(x,y,z-.15);o.scale=(.10*h**.8,.10*h**.8,h*.62)
    for i in range(7 if y<30 else 3): a=R.uniform(0,6.28);d=R.uniform(.0,.30)*h;r=R.uniform(.19,.30)*h;q=link('kr',KR[k-k%2+R.randrange(2)]);q.location=(x+d*math.cos(a),y+d*math.sin(a),z+h*R.uniform(.55,.92));q.scale=(r,r,r);q.rotation_euler=(0,0,R.uniform(0,6.28))
def zv(f,x,y): return float(f(np.array([[x]],float),np.array([[y]],float))[0,0])
for x,y,h in((-4.2,1.0,3.0),(-3.0,1.55,2.5),(3.7,1.25,3.2),(4.45,.45,2.2),(5.0,-.2,1.5)): derevo(x,y,.48,h)
for sg in(-1,1):
    f=ber(sg);n=0
    while n<95:
        x,y=sg*R.uniform(9.8,46),R.uniform(3,58)
        if abs(x)<13.5 and y<10: continue
        derevo(x,y,zv(f,x,y),R.uniform(2.2,4.2));n+=1
# трава и цветы на острове
b=[(-.02,0,0),(.02,0,0),(.0,.03,.26)];me=bpy.data.meshes.new('b');v=[];fc=[]
for i in range(9): a=R.uniform(0,6.28);dx,dy=R.uniform(-.09,.09),R.uniform(-.09,.09);n=len(v);v+=[(dx-.018*math.cos(a),dy-.018*math.sin(a),0),(dx+.018*math.cos(a),dy+.018*math.sin(a),0),(dx+R.uniform(-.07,.07),dy+R.uniform(-.07,.07),R.uniform(.13,.27))];fc.append((n,n+1,n+2))
me.from_pydata(v,[],fc);me.materials.append(mat('bl',(.20,.56,.05),.6))
for i in range(1500):
    x,y=R.uniform(-4.9,4.9),R.uniform(-2.2,2.2);z=zv(ost,x,y)
    if z>.40: o=link('t',me);o.location=(x,y,z-.02);o.rotation_euler=(0,0,R.uniform(0,6));k=R.uniform(.6,1.15);o.scale=(k,k,k)
def sph(x,y,z,r,M,sz=1):
    k='s'+M.name
    if k not in bpy.data.meshes: bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=8);o=bpy.context.object;o.data.name=k;[setattr(p,'use_smooth',True) for p in o.data.polygons];o.data.materials.append(M);bpy.data.objects.remove(o)
    o=link('s',bpy.data.meshes[k]);o.location=(x,y,z);o.scale=(r,r,r*sz);return o
CV=[mat('c%d'%i,c,.5) for i,c in enumerate(((1,.75,.05),(1,.25,.35),(1,1,1),(.45,.3,1)))]
for i in range(70):
    x,y=R.uniform(-4.6,4.6),R.uniform(-2.1,2.0);z=zv(ost,x,y)
    if z>.42 and abs(x)>1.0: sph(x,y,z+.17,.055,R.choice(CV),.7)
KA,_=noise(mat('kamen',r=.8),4,(.36,.36,.40),(.70,.69,.68),.6,.04)
def box(x,y,z,w,d,h,M,bev=.03,rz=0):
    bpy.ops.mesh.primitive_cube_add(size=1);o=bpy.context.object;o.location=(x,y,z);o.scale=(w,d,h);o.rotation_euler=(0,0,rz);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);o.data.materials.append(M);m=o.modifiers.new('b','BEVEL');m.width=bev;m.segments=3;return o
for a,h,z in((1.15,.16,.56),(.90,.16,.72),(.62,1.15,1.35),(.80,.12,1.98)): box(-1.95,1.25,z,a,a,h,KA)    # памятник 1861 года
bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=.46,radius2=0,depth=.5,location=(-1.95,1.25,2.28),rotation=(0,0,.785));bpy.context.object.data.materials.append(KA)
for i in range(26):
    a=R.uniform(0,6.28);x,y=5.15*math.cos(a)*1.02,2.36*math.sin(a)*1.02;k=R.uniform(.10,.26);sph(x,y,.03,k,KA,.7)
# стойка календаря и флагшток
DR,_=noise(mat('derevo',r=.6),3,(.24,.10,.035),(.52,.27,.11),.4,.02,(6,6,.8))
for x in(-1.02,1.02): box(.55+x,1.45,1.45,.13,.13,2.3,DR)
box(.55,1.45,2.30,2.36,.10,1.72,DR,.05);box(.55,1.38,2.27,1.98,.04,1.40,mat('bum',(.93,.91,.86),.8),.01)
bpy.ops.mesh.primitive_cylinder_add(radius=.045,depth=4.0,location=(2.45,.85,2.4));bpy.context.object.data.materials.append(mat('met',(.85,.87,.9),.25,Metallic=.7));sph(2.45,.85,4.45,.10,mat('zol',(1,.68,.12),.2,Metallic=.8))
# домики на берегах
BE=mat('belyj',(.92,.88,.80),.8);KR_,_=noise(mat('krysha',r=.8),3,(.50,.11,.04),(.78,.26,.10),.5,.05,(1,8,1));ST_=mat('stavni',(.55,.06,.05),.6);OK=mat('okno',(.12,.22,.34),.15)
def dom(x,y,z,w,d,h):
    box(x,y,z+h/2,w,d,h,BE);e=.35;v=[(x-w/2-e,y-d/2-e,z+h-.1),(x+w/2+e,y-d/2-e,z+h-.1),(x+w/2+e,y+d/2+e,z+h-.1),(x-w/2-e,y+d/2+e,z+h-.1),(x,y-d/2-e,z+h+w*.36),(x,y+d/2+e,z+h+w*.36)];mesh('kr',v,[(0,1,4,4),(2,3,5,5)],BE,False) if 0 else None
    me=bpy.data.meshes.new('kr');me.from_pydata(v,[],[(0,4,5,3),(4,1,2,5),(0,1,4),(3,5,2)]);me.materials.append(KR_);link('kr',me)
    for i in(-1,0,1):
        for j in range(int(h//1.5)): box(x+i*w*.29,y-d/2-.02,z+1+j*1.4,.42,.06,.7,OK,.01);[box(x+i*w*.29+q*.32,y-d/2-.05,z+1+j*1.4,.18,.05,.76,ST_,.01) for q in(-1,1)]
for sg in(-1,1):
    f=ber(sg)
    for x,y,w,h in((12.8,17,4.2,3.4),(17.5,21,4.6,4.4),(14.5,29,4.4,3.2),(23,26,5,4.6),(20,38,5,4)): dom(sg*x,y,zv(f,sg*x,y)-.2,w,3.8,h)
solnce(4.2,(math.radians(50),math.radians(14),math.radians(28)),(1,.93,.80),.02);w=nebo((.45,.70,1),1.);T=w.node_tree;N=T.nodes.new;L=T.links.new;tc=N('ShaderNodeTexCoord');sx=N('ShaderNodeSeparateXYZ');r=N('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.0;e[0].color=(.80,.92,1,1);e[1].position=.45;e[1].color=(.10,.38,.92,1);L(tc.outputs['Generated'],sx.inputs[0]);L(sx.outputs['Z'],r.inputs[0]);cn=N('ShaderNodeTexNoise');cn.inputs['Scale'].default_value=3.2;cn.inputs['Detail'].default_value=7;mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,3.2);L(tc.outputs['Generated'],mp.inputs[0]);L(mp.outputs[0],cn.inputs['Vector']);cr=N('ShaderNodeValToRGB');e=cr.color_ramp.elements;e[0].position=.54;e[1].position=.66;L(cn.outputs[0],cr.inputs[0]);mx=N('ShaderNodeMixRGB');mx.inputs[2].default_value=(1,1,1,1);L(cr.outputs[0],mx.inputs[0]);L(r.outputs[0],mx.inputs[1]);L(mx.outputs[0],T.nodes['Background'].inputs[0])
def DV(t): nz.inputs['W'].default_value=t*.7
zapusk(DV)
