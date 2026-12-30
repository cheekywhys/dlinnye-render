# kr3d.py — съёмка кроватей. python3.13 kr3d.py СЦЕНА масштаб проб папка от до [шаг]   (кадр от может быть отрицательным)
import sys,os,time,pickle
AR_=sys.argv[:];SCN=AR_[1];RX_=1.5707963;AK=AR_[2:5];exec(open('/home/claude/gta/kino3d.py').read().replace('/tmp/_z.exr','/tmp/_z%d.exr'%os.getpid()))
KR='/home/claude/kr/';sys.path.insert(0,KR);import kt;Q=kt.SC[SCN];from kt import ss,li,mx,ZB,T_,ZT
D=pickle.load(open(KR+'kont.pkl','rb'));BB=pickle.load(open(KR+'m/bb.pkl','rb'));rnd=random.Random(3)
def hxl(h): return tuple((int(h[i:i+2],16)/255)**2.2 for i in(1,3,5))
def C_(n,h,r=.55,**k): return mat(n,hxl(h),r,**k)
def kart(n,f,r=.75,bump=0,sheen=.25,rep=True):                                       # материал с картинкой по развёртке
    M=mat(n,(1,1,1),r);T=M.node_tree;k=T.links;b=T.nodes['Principled BSDF'];t=nd(M,'ShaderNodeTexImage');t.image=bpy.data.images.load(KR+'m/'+f+'.png');t.extension='REPEAT' if rep else 'EXTEND';k.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Sheen Weight'].default_value=sheen
    if bump: g=nd(M,'ShaderNodeTexNoise');g.inputs['Scale'].default_value=40;B_=nd(M,'ShaderNodeBump');B_.inputs['Strength'].default_value=bump;B_.inputs['Distance'].default_value=.02;k.new(g.outputs[0],B_.inputs['Height']);k.new(B_.outputs[0],b.inputs['Normal'])
    return M
def mesh_(n,V,F,M,uv=None,sm=True):
    me=bpy.data.meshes.new(n);me.from_pydata([tuple(map(float,v)) for v in V],[],F);me.materials.append(M)
    if uv is not None:
        l=me.uv_layers.new(name='u');vi=np.zeros(len(me.loops),np.int32);me.loops.foreach_get('vertex_index',vi);l.data.foreach_set('uv',np.asarray(uv,np.float32)[vi].ravel())
    if sm: me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool))
    return link(n,me)
def smp(p,X,Y):                                                       # расстояние до берега
    x0,y0,h,d=p['sd'];u=np.clip((X-x0)/h,0,d.shape[1]-1.01);v=np.clip((Y-y0)/h,0,d.shape[0]-1.01);i=u.astype(int);j=v.astype(int);a=u-i;b=v-j;return (d[j,i]*(1-a)+d[j,i+1]*a)*(1-b)+(d[j+1,i]*(1-a)+d[j+1,i+1]*a)*b
def prof(S,X,Y):
    q=1-np.clip(S/.26,0,1);z=T_*np.sqrt(np.clip(1-q*q,0,1))+.10*np.clip(S/.9,0,1)**.7;a,b=(X+Y)/.62,(X-Y)/.62;d=np.hypot(a-np.round(a),b-np.round(b))*.62/1.414;return z-.055*np.exp(-(d/.11)**2)*np.clip((S-.2)*5,0,1)
# ---- кровать
KUS=[]
if SCN=='it': SIC=max((1,2),key=lambda i:D['it'][i]['ext'][:,0].mean())
WD=dict(cl='#b8622a',it='#e0a050',id='#c88a3a',za='#8a4a22',jp='#5a2418',eg='#ffc22a',us='#c86a34',ca='#a8582c',ak='#7a90b8')
def krov(n):
    M=kart('pr_'+n,n,.8,.15,rep=False);w=C_('drv_'+n,WD[n],.28 if n=='eg' else .38,m=1. if n=='eg' else 0,coat=.4);noise(w,scale=(1,1,1) if n=='eg' else (1.2,.35,1),sc=4,bump=.12,bd=.01) if n!='eg' else 0;kn=C_('kant_'+n,dict(cl='#e8203c',it='#0fa050',id='#d8203c',za='#ffb81c',jp='#e8204c',eg='#2a5ae0',us='#e8203c',ak='#1c6ad8',ca='#c8102c')[n],.5);x0,y0,ww,hh=BB[n]
    for i,p in enumerate(D[n]):
        h=.05 if len(D[n])<9 else .04;a,b,_,d=p['sd'];xs=np.arange(a,a+d.shape[1]*.02,h);ys=np.arange(b,b+d.shape[0]*.02,h);X,Y=np.meshgrid(xs,ys);S=smp(p,X,Y);e=.012;gx=(smp(p,X+e,Y)-smp(p,X-e,Y))/(2*e);gy=(smp(p,X,Y+e)-smp(p,X,Y-e))/(2*e)
        ok=S>-.72*h;cell=ok[:-1,:-1]&ok[1:,:-1]&ok[:-1,1:]&ok[1:,1:];m=S<.38*h;X=np.where(m,X-gx*S,X);Y=np.where(m,Y-gy*S,Y);S=np.where(m,0,S);us_=np.zeros_like(ok);us_[:-1,:-1]|=cell;us_[1:,:-1]|=cell;us_[:-1,1:]|=cell;us_[1:,1:]|=cell;ix=-np.ones(S.shape,int);ix[us_]=np.arange(us_.sum());j,k=np.where(cell);F=np.c_[ix[j,k],ix[j,k+1],ix[j+1,k+1],ix[j+1,k]].tolist();X,Y,S=X[us_],Y[us_],S[us_];Z=ZB+prof(S,X,Y)
        o=mesh_('mt',np.c_[X,Y,Z],F,M,np.c_[(X-x0)/ww,(Y-y0)/hh]);c=p['ext'].mean(0) if n!='it' else p['ext'].mean(0);L=[(o,np.c_[X,Y,Z],S)]
        def kriv(R_,ex,bv,z,M_,fill):
            cu=bpy.data.curves.new('kr','CURVE');cu.dimensions='2D' if fill else '3D'
            if fill: cu.fill_mode='BOTH';cu.extrude=ex
            cu.bevel_depth=bv;cu.bevel_resolution=2
            for r in R_:
                q=cu.splines.new('POLY');q.points.add(len(r)-1);q.points.foreach_set('co',np.c_[r,np.zeros(len(r)),np.ones(len(r))].astype(np.float32).ravel());q.use_cyclic_u=True
            o=link('kr',cu);bpy.context.view_layer.update();me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o);me.materials.clear();me.materials.append(M_);o=link('kr',me);v=np.zeros(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',v);v=v.reshape(-1,3);v[:,2]+=z;me.vertices.foreach_set('co',v.ravel());me.update();L.append((o,v.astype(float),None))
        kriv(p['ram'],.15,.045,ZB-.10,w,True);kriv([p['ext']]+p['holes'],0,.038,ZB+.10,kn,False);kriv([p['ext']]+p['holes'],0,.030,ZB+.30,kn,False) if n not in('id',) else 0
        # ножки
        P_=[];r=random.Random(i);A=p['ext'];st=max(1,len(A)//7)
        for q in A[::st]:
            v=np.array(q);g=np.array([smp(p,v[0]+.05,v[1])-smp(p,v[0]-.05,v[1]),smp(p,v[0],v[1]+.05)-smp(p,v[0],v[1]-.05)]);g=g/(np.linalg.norm(g)+1e-6)*.16;v=v+g
            if all(np.hypot(*(v-z))>.7 for z in P_) and not(n=='it' and i==0 and v[1]<-.6): P_.append(v)
        for v in P_: l=lathe(0,0,0,[(.05,0),(.09,.10),(.06,.20),(.10,.42),(.10,.72)],w,14);l.location=(v[0],v[1],0);L.append((l,np.array([[v[0],v[1],0.]]),'n'))
        KUS.append(dict(n=n,i=i,p=p,c=c,L=L))
for n in Q.beds: krov(n)
DYN=Q.defo or Q.sdvig or Q.zq
def pole(X,Y):                                                        # высота кровати под точкой
    z=np.full(X.shape,.03)
    for k in KUS: S=smp(k['p'],X,Y);z=np.where(S>-.24,np.maximum(z,ZB+.13),z);z=np.where(S>0,np.maximum(z,ZB+prof(S,X,Y)),z)
    return z
def kr_stav(t):
    sh=Q.balls(t);zq=Q.zq(t) if Q.zq else 0
    for k in KUS:
        dx,dy,dz=Q.sdvig(t,k['i'],k['c']) if Q.sdvig else (0,0,0)
        for o,V,S in k['L']:
            if isinstance(S,str): 
                if DYN: o.location=(V[0,0]+dx,V[0,1]+dy,dz+zq if not(SCN=='it' and k['i']==SIC and t>Q.HIT or SCN=='id' and k['i']==Q.MAL and t>Q.PL-.42) else -9)
                continue
            if not DYN and S is None: continue
            X,Y,Z=V[:,0],V[:,1],V[:,2]+dz+zq
            if Q.defo: X,Y=Q.defo(t,X,Y,k['i'])
            if SCN=='it' and k['i']==SIC and t>=Q.HIT:                        # Сицилия летит в стену
                sx_,sy_,sz_,az,ny,pl_=Q.sic(t);cx_,cy_=k['c'];zz_=ZB+.15;x_,y_,z_=X-cx_,Y-cy_,(Z-zz_)*(1-.75*pl_);x_,y_=x_*math.cos(az)-y_*math.sin(az),x_*math.sin(az)+y_*math.cos(az);x_,y_=x_*(1+.35*pl_),y_*(1+.35*pl_);x_,z_=x_*math.cos(ny)+z_*math.sin(ny),-x_*math.sin(ny)+z_*math.cos(ny);X,Y,Z=x_+cx_+sx_,y_+cy_+sy_,z_+zz_+sz_
            X=X+dx;Y=Y+dy
            if S is not None:
                Z=Z.copy()
                for b in (sh.values() if dz<.5 else ()):
                    x,y,z=b['P'];r=b['r'];ro=np.hypot((X-x)/b['sx'],Y-y);bt=z-r*.96
                    if bt<ZT+.05+zq and z>.9: A=min(.20,max(0,ZT+zq-bt+.02)*.5);Z-=A*np.exp(-(ro/(r*.95))**2)*np.clip(S/.3,0,1)
                    if z>.75: c=np.sqrt(np.clip(r*r-ro*ro,0,None));Z=np.where((ro<r)&(S>.05),np.maximum(np.minimum(Z,z-c*.97),ZB+.05+zq),Z)
            o.data.vertices.foreach_set('co',np.c_[X,Y,Z].astype(np.float32).ravel());o.data.update()
# ---- одеяло
OD=None
def odeyalo(t):
    global OD
    if not Q.odeyalo: return
    q=Q.odeyalo(t);N,M_=(96,96) if SCN=='us' else (60,60)
    u,v=np.meshgrid(np.linspace(0,1,N),np.linspace(0,1,M_));A,B__,C,E_=[np.array(q[k],float) for k in 'ABCD'];P_=A*((1-u)*(1-v))[...,None]+E_*(u*(1-v))[...,None]+C*(u*v)[...,None]+B__*((1-u)*v)[...,None];X,Y=P_[...,0],P_[...,1]
    r=random.Random(q['seed']);wv=sum(q['skl']*np.sin((u*r.uniform(-9,9)+v*r.uniform(-5,5)+k)*3.1*q.get('fr',1.)+r.uniform(0,6)) for k in range(5));e=np.minimum(np.minimum(u,1-u),np.minimum(v,1-v));X=X+.10*np.sin(v*17+1)*(u-.5)*2*np.clip(1-e*6,0,1);Y=Y+.10*np.sin(u*19)*(v-.5)*2*np.clip(1-e*6,0,1)
    base=pole(X,Y)
    for b in ([] if q.get('bez') else Q.balls(t).values()):
        x,y,z=b['P'];rr=b['r']*1.07;ro=np.hypot((X-x)/b['sx'],Y-y);base=np.where(ro<rr,np.maximum(base,z+np.sqrt(np.clip(rr*rr-ro*ro,0,None))),base)
    Z=base.copy();blur=lambda a:(lambda p:(p[:-2,1:-1]+p[2:,1:-1]+p[1:-1,:-2]+p[1:-1,2:]+p[1:-1,1:-1]*2)/6)(np.pad(a,1,'edge'))
    for _ in range(26): Z=np.maximum(blur(Z),base)
    Z=Z+.06+wv
    Z=np.maximum(Z,base+.035)
    if q['zc']: s_=np.clip((X-.45)/max(.3,(C[0]-.45)),0,1)*(X>.45);Z=np.where(X>.45,mx(Z,mx(ZT+.05,q['zh'],s_**1.5)+wv,q['zc']),Z)
    if q.get('fly'): f=q['fly'];K=Q.kam(t)[0];g=1+.6*f;X=mx(X.mean()+(X-X.mean())*g,K[0]+(X-X.mean())*.8,f**1.5*.8);Y=mx(Y.mean()+(Y-Y.mean())*g,K[1]+1.5+(Y-Y.mean())*.8,f**1.5*.8);Z=mx(Z,K[2]-2.5+.8*np.sin(u*7+t*9)*np.cos(v*5),f**1.5*.8)+1.0*f*np.sin(v*6+u*3-t*14)
    V=np.c_[X.ravel(),Y.ravel(),Z.ravel()]
    if OD is None:
        i,j=np.meshgrid(np.arange(N-1),np.arange(M_-1));a=(j*N+i).ravel();OD=mesh_('od',V,np.c_[a,a+N,a+N+1,a+1].tolist(),kart('od',q['tex'],.85,.2),np.c_[u.ravel()*q['uv'][0],1-v.ravel()*q['uv'][1]]);m=OD.modifiers.new('s','SOLIDIFY');m.thickness=.07;m.offset=1;m.use_rim=True
    else: OD.data.vertices.foreach_set('co',V.astype(np.float32).ravel());OD.data.update()
# ---- вещи
def podu(tex,x,y,z,a,b,h,rz=0,rx=0):                                  # подушка
    n=26;V=[];F=[];U_=[]
    for sg in(1,-1):
        for j in range(n+1):
            for i in range(n+1): u,v=i/n*2-1,j/n*2-1;pi_=1-.10*(1-abs(v)**2)*0;e=(1-abs(u)**2.6)*(1-abs(v)**2.6);V.append((a*u*(1-.10*(1-v*v)),b*v*(1-.10*(1-u*u)),sg*h*max(0,e)**.55));U_.append((i/n,j/n))
    for q in(0,1):
        o=q*(n+1)**2;F+=[(o+j*(n+1)+i,o+j*(n+1)+i+1,o+(j+1)*(n+1)+i+1,o+(j+1)*(n+1)+i)[::1 if q==0 else -1] for j in range(n) for i in range(n)]
    o=mesh_('pod',V,F,tex if not isinstance(tex,str) else (bpy.data.materials.get('t_'+tex) or kart('t_'+tex,tex,.8,.12)),U_);o.location=(x,y,z);o.rotation_mode='QUATERNION';o.rotation_quaternion=Euler((rx,0,rz)).to_quaternion();return o
def tkan(n,h): return C_(n,h,.8)
def ploskost(n,x,y,z,w,h,M,rot=None,k=(1,1)):
    o=mesh_(n,[(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)],[(0,1,2,3)],M,[(0,0),(k[0],0),k,(0,k[1])],False);o.location=(x,y,z);o.rotation_euler=rot or (0,0,0);return o
LAMPA=[]
def lampa(x,y,z,c='#ffd890',k=1.,e=160):
    m=C_('lnoga'+c,'#e8a030',.25,m=1);lathe(x,y,z,[(.24*k,0),(.24*k,.05*k),(.06*k,.10*k),(.05*k,.30*k),(.11*k,.42*k),(.04*k,.55*k),(.03*k,.75*k)],m,24);a=mat('abaj'+c,hxl(c),.6,em=hxl(c),es=1.7);lathe(x,y,z+.62*k,[(.46*k,0),(.28*k,.52*k)],a,32,cap=False);l=tochka(e,(1,.70,.36),.25);l.location=(x,y,z+.95*k);LAMPA.append(l)
def tumba(x,y,c,w=1.1,h=1.0,d=.9):
    M=C_('tum'+c,c,.4,coat=.3);box(x,y,h/2+.08,w,d,h-.1,M,.05);box(x,y,h+.03,w+.14,d+.14,.10,M,.04)
    for q in(.30,.68): box(x,y-d/2-.02,h*q,w-.16,.06,h*.32,M,.03);ball(x,y-d/2-.09,h*q,.055,C_('ruch','#ffd23a',.2,m=1))
def tapki(x,y,c,a=0):
    M=C_('tap'+c,c,.8);W_=C_('tapb','#fff4e4',.9)
    for q in(-.17,.17):
        cx,cy=x+q*math.cos(a),y+q*math.sin(a);o=ball(cx,cy,.06,.2,W_,(.62,1.15,.25));o.rotation_euler=(0,0,a);o=ball(cx-.10*math.sin(a),cy+.10*math.cos(a),.12,.2,M,(.66,.72,.55));o.rotation_euler=(0,0,a)
def okno(x,z,w=2.2,h=2.0):
    Y=Q.room[1]-.06;nb=mat('nebo',(.02,.04,.18),.5,em=hxl('#2a4ad8'),es=.9);box(x,Y,z,w,.05,h,nb,0);wm=C_('rama','#fff6e6',.4);[box(x+q*w/2,Y-.05,z,.13,.16,h+.2,wm,.02) for q in(-1,0,1)];[box(x,Y-.05,z+q*h/2,w+.2,.16,.13,wm,.02) for q in(-1,0,1)]
    m=mat('luna',(1,1,.8),.5,em=(1,.93,.62),es=3.);o=ball(x+w*.22,Y-.04,z+h*.22,.30,m,(1,.12,1));r=random.Random(5);[ball(x+r.uniform(-.45,.45)*w,Y-.04,z+r.uniform(-.45,.45)*h,r.uniform(.02,.045),m,(1,.3,1)) for _ in range(16)]
    for sg in(-1,1):
        P_=[];F=[];n=26
        for i in range(n+1): u=i/n;a=x+sg*(w/2+.42-.62*u);yy=Y-.24+.09*math.sin(u*22);P_+=[(a+sg*.10,yy,z-h/2-.5),(a,yy,z+h/2+.35)]
        F=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)];mesh_('sht',P_,F,C_('shtora',SHT,.8))
    tube([(x-w/2-.8,Y-.28,z+h/2+.38),(x+w/2+.8,Y-.28,z+h/2+.38)],.05,C_('karn','#ffc83a',.3,m=1))
SHT=dict(cl='#ff5a6a',it='#ffffff',id='#ffd24a',za='#e8283c',jp='#fff0f4',eg='#2a5ae0',us='#e8203c')[SCN]
def zagol(x,y,w,h,c1,c2,met=0):                                       # изголовье
    a=C_('zg'+c1,c1,.35,m=met,coat=.3);b=C_('zg'+c2,c2,.7);n=20;V=[(-w/2,0)]+[(-w/2+w*i/n,h*.72+h*.28*math.sin(P_I*i/n)) for i in range(n+1)]+[(w/2,0)];m=len(V);q=[(vx,-.09,vz) for vx,vz in V]+[(vx,.09,vz) for vx,vz in V];F=[tuple(range(m)),tuple(range(2*m-1,m-1,-1))]+[(i,m+i,m+(i+1)%m,(i+1)%m) for i in range(m)];o=mesh_('zag',q,F,a,None,False);o.location=(x,y,.35);bv=o.modifiers.new('b','BEVEL');bv.width=.03
    k=.80;o=mesh_('zag2',[(vx*k,-.17,vz*k+.12) for vx,vz in V]+[(vx*k,0,vz*k+.12) for vx,vz in V],F,b,None,False);o.location=(x,y,.35);bv=o.modifiers.new('b','BEVEL');bv.width=.07;bv.segments=3
    for sg in(-1,1): lathe(x+sg*(w/2+.02),y,0,[(.11,0),(.11,h*.72+.40),(.06,h*.72+.46)],a,16);ball(x+sg*(w/2+.02),y,h*.72+.58,.17,a)
P_I=math.pi
def myachik(x,y,r=.42):
    ball(x,y,r,r,C_('mya','#ffffff',.4));bl=C_('myab','#1a1626',.4)
    for a,b in((0,1.57),(.4,.45),(1.65,.45),(2.9,.45),(4.15,.45),(5.4,.45),(1.0,-.3),(2.3,-.3),(5.0,-.2),(3.7,-.2)): v=Vector((math.cos(a)*math.cos(b),math.sin(a)*math.cos(b),math.sin(b)));o=lathe(0,0,0,[(r*.36,0),(r*.30,.012)],bl,5);o.location=Vector((x,y,r))+v*r*.965;o.rotation_euler=v.to_track_quat('Z','Y').to_euler()
def gorshok(x,y,k=1.):
    lathe(x,y,0,[(.34*k,0),(.48*k,.72*k),(.54*k,.72*k),(.54*k,.86*k),(.42*k,.86*k)],C_('gor','#e8542a',.5),28);lf=C_('list','#18a04a',.45,coat=.3);r=random.Random(int(x*9+y))
    for i in range(13):
        a=i*2.4;l=r.uniform(.9,1.5)*k;h=r.uniform(.6,1.3)*k;w=.20*k;P_=[];n=10
        for j in range(n+1): u=j/n;c=(x+math.cos(a)*l*u,y+math.sin(a)*l*u,.8*k+h*math.sin(u*2.2)*1.1);q=w*math.sin(math.pi*min(1,u*.93+.07));P_+=[(c[0]-math.sin(a)*q,c[1]+math.cos(a)*q,c[2]-.05*k),(c[0]+math.sin(a)*q,c[1]-math.cos(a)*q,c[2]-.05*k)]
        mesh_('lst',P_,[(2*j,2*j+1,2*j+3,2*j+2) for j in range(n)],lf)
def komnata():
    X_,Y_=Q.room;FW,FH=22,26;k=1. if SCN!='us' else 1.25;f=kart('pol','pol_'+Q.pol,.42 if SCN not in('id','jp') else .8,.05,0);o=ploskost('pol',0,0,0,FW*k,FH*k,f)
    b=C_('stena',Q.stena,.8);T=b.node_tree;wv=nd(b,'ShaderNodeTexWave');wv.inputs['Scale'].default_value=.55;wv.bands_direction='X';g=nd(b,'ShaderNodeNewGeometry');mp=nd(b,'ShaderNodeMapping');mp.inputs['Rotation'].default_value=(0,0,0);T.links.new(g.outputs['Position'],mp.inputs[0]);sx=nd(b,'ShaderNodeSeparateXYZ');T.links.new(mp.outputs[0],sx.inputs[0]);ad=nd(b,'ShaderNodeMath');T.links.new(sx.outputs[0],ad.inputs[0]);T.links.new(sx.outputs[1],ad.inputs[1]);cx=nd(b,'ShaderNodeCombineXYZ');T.links.new(ad.outputs[0],cx.inputs[0]);T.links.new(cx.outputs[0],wv.inputs['Vector']);cr=nd(b,'ShaderNodeValToRGB');cr.color_ramp.interpolation='CONSTANT';e=cr.color_ramp.elements;c=hxl(Q.stena);e[0].color=(*c,1);e[1].position=.5;e[1].color=(*[min(1,v*1.45+.03) for v in c],1);T.links.new(wv.outputs[0],cr.inputs[0]);T.links.new(cr.outputs[0],T.nodes['Principled BSDF'].inputs['Base Color'])
    pl=C_('plint','#fff2e0',.4);box(0,Y_+.1,6,2*X_+.4,.2,12,b,0);box(0,Y_-.05,.17,2*X_,.12,.34,pl,.03)
    for sg in(-1,1): box(sg*(X_+.1),0,6,.2,2*Y_+14,12,b,0);box(sg*(X_-.05),0,.17,.12,2*Y_+14,.34,pl,.03)
    if Q.kov: kw={'us':(16,14),'cl':(5.2,7),'za':(9.6,8.4),'eg':(9.4,8.6)}[Q.kov[0]];ploskost('kov',Q.kov[1],Q.kov[2],.035,*kw,kart('kov','kov_'+Q.kov[0],.95,.5))
komnata();SHKO=[];LET=[];PODV={}
if SCN=='cl':
    zagol(.36,5.22,1.5,2.1,'#a85424','#ffb32a');podu('cl_o',.12,2.05,ZT+.10,.60,.36,.20,.05);okno(-2.6,3.0);tumba(2.35,4.6,'#18a8a0');lampa(2.35,4.6,1.08);tapki(1.75,-1.6,'#ff4a5a',.3);gorshok(-3.6,4.7,1.1);box(-3.2,-.8,.4,1.3,.9,.8,C_('sund','#e8762a',.5),.06)
if SCN=='it':
    zagol(-.75,4.95,5.0,2.3,'#e8a848','#e8283c');podu('it_p',-1.0,3.75,ZT+.16,1.15,.46,.26,.03);okno(2.3,3.3);tumba(3.55,4.6,'#e8283c',1.2);lampa(3.55,4.6,1.08);myachik(3.2,-3.6,.5);tapki(2.5,1.8,'#1c50d8',-.4)
    KAR=link('kart',None);KAR.rotation_mode='QUATERNION';zz_=[box(-.02,0,0,.10,1.7,1.7,C_('kar','#ffc83a',.3,m=1),.04),box(.05,0,0,.08,1.4,1.4,C_('kar2','#6ad0ff',.6),.01),lathe(.09,0,0,[(.56,0),(.56,.05)],C_('pz1','#e08a3a',.6),32,rot=(0,RX_,0)),lathe(.13,0,0,[(.47,0),(.47,.03)],C_('pz2','#ffd24a',.5),32,rot=(0,RX_,0))]+[lathe(.15,.28*math.cos(a),.28*math.sin(a),[(.10,0),(.10,.03)],C_('pz3','#e0283c',.5),16,rot=(0,RX_,0)) for a in(0,1.26,2.5,3.8,5.0)]
    for o in zz_: o.parent=KAR
    lathe(-4.0,-3.4,0,[(.30,0),(.34,.1),(.08,.3),(.08,.55),(.40,.95),(.46,1.4),(.40,1.4)],C_('kub','#ffc83a',.18,m=1),32)
if SCN=='id': gorshok(-5.2,4.6,1.6);gorshok(5.0,4.9,1.5);okno(0,3.4,3.,1.9);gorshok(3.6,-3.9,1.15);tapki(-1.6,-4.0,'#ffb32a',.3)
if SCN=='za':
    zagol(1.8,3.5,2.6,2.2,'#7a3a1a','#ffc21a');podu('za_p',-1.1,1.62,ZT+.18,.95,.46,.24,.05);okno(-2.4,3.2);lathe(4.3,2.0,0,[(.34,0),(.24,.55),(.52,1.05),(.52,1.12)],C_('bar','#b84a1a',.5),28);lathe(4.3,2.0,1.12,[(.50,0),(.50,.03)],C_('bar2','#fff0d0',.7),28);lampa(4.3,2.0,1.15,'#ffb84a',.9);gorshok(-4.4,3.9,1.2);PODV['z']=podu('za_p',0,0,0,.74,.52,.30)
if SCN=='jp':
    okno(-3.0,3.2,2.0,1.8);podu('jp_o',1.75,1.52,ZT+.14,.80,.36,.20,-.05);dk=C_('jpd','#2a1a24',.35,coat=.4);w=C_('sht2','#c8562a',.4,coat=.3);tapki(3.6,-2.0,'#e8203c',.2)
    SH=link('shk',None);SH.location=(5.5,.62,0);SH.rotation_mode='QUATERNION';W_,HH_,DP=2.75,5.75,.85;pr=[]
    pr+=[box(q*W_/2,0,HH_/2,.14,DP,HH_,w,.03) for q in(-1,1)]+[box(0,0,z,W_,DP,.14,w,.03) for z in(.07,1.05,2.05,3.10,HH_-.07)]
    cs=['#e8203c','#1c50d8','#ffc21a','#18a878','#ffffff','#8a3ad8'];r=random.Random(3)
    for z in(.14,1.12,2.12):
        x=-1.25
        while x<1.1:
            bw=r.uniform(.13,.24);bh=r.uniform(.55,.80);o=box(x+bw/2,0,z+bh/2,bw,.6,bh,C_('kn%d'%int(r.random()*1e6),r.choice(cs),.6),.015);x+=bw+.02;(pr if r.random()<.62 else LET).append(o)
    for o in LET: o['p']=tuple(o.location);o.rotation_mode='QUATERNION'
    for o in pr: o.parent=SH
    # бумажный фонарь на ножках
    AN=link('andon',None);AN.location=(-3.2,.6,0);AN.rotation_mode='QUATERNION';fp=mat('bum',hxl('#ffe2a0'),.7,em=hxl('#ffcf70'),es=1.6);z=[box(0,0,1.0,.72,.72,1.3,fp,.02)]+[box(a*.38,b*.38,.95,.07,.07,1.9,dk,.01) for a in(-1,1) for b in(-1,1)]+[box(0,b*.39,q,.76,.05,.05,dk,0) for b in(-1,1) for q in(.4,1.0,1.65)]+[box(b*.39,0,q,.05,.76,.05,dk,0) for b in(-1,1) for q in(.4,1.0,1.65)]
    for o in z: o.parent=AN
if SCN=='eg':
    zagol(-.1,3.75,6.9,2.5,'#ffc62a','#2a50d8',1);podu('eg_o',-.55,1.62,ZT+.18,1.35,.5,.26);okno(0,3.9,2.4,1.5);g=C_('zol','#ffc62a',.2,m=1)
    for sg in(-1,1): # светильник-лотос
        lathe(sg*4.6,3.6,0,[(.34,0),(.38,.1),(.10,.3),(.09,1.7),(.42,2.2),(.46,2.35),(.30,2.35)],g,28);ball(sg*4.6,3.6,2.45,.26,mat('ogon',(1,.6,.1),.5,em=(1,.55,.12),es=5.),(1,1,1.5));l=tochka(170,(1,.62,.25),.3);l.location=(sg*4.6,3.6,2.9)
    # золотая кошка
    X0,Y0=4.2,-1.9;ball(X0,Y0,.52,.42,C_('kot','#241a34',.25,coat=.6),(.9,1.1,1.25));ball(X0,Y0-.18,1.22,.32,C_('kot','#241a34',.25,coat=.6));[lathe(X0+q*.18,Y0-.16,1.42,[(.12,0),(.01,.30)],C_('kot','#241a34',.25,coat=.6),4) for q in(-1,1)];lathe(X0,Y0-.1,.90,[(.34,0),(.34,.12)],g,24);[ball(X0+q*.13,Y0-.47,1.26,.055,mat('kg',(1,.8,.1),.3,em=(1,.8,.1),es=2),(1,.4,1)) for q in(-1,1)]
if SCN=='us':
    podu('us_p',.55,-1.05,ZT+.24,1.65,.62,.34,.02);podu('ca_p',-1.40,4.35,ZT+.22,1.45,.58,.32,-.03);podu('us_p',-4.9,4.5,ZT+.18,.72,.36,.24,.3);okno(-5.2,3.6);okno(3.6,3.6);tumba(6.1,-3.2,'#e8a030',1.6,1.3,1.3);lampa(6.1,-3.2,1.38,k=1.5,e=420);tapki(3.2,-6.4,'#e8203c',.2)
    br=C_('mish','#a8622a',.9);b2=C_('mish2','#ffdca8',.9);bk=C_('mish3','#1a1220',.3);x,y,z=-4.75,3.75,ZT+.25   # мишка на Аляске
    ball(x,y,z+.10,.40,br,(1,1,.9));ball(x,y-.05,z+.62,.33,br);[ball(x+q*.27,y,z+.88,.13,br) for q in(-1,1)];ball(x,y-.30,z+.56,.16,b2,(1.1,.8,.8));ball(x,y-.43,z+.62,.05,bk);[ball(x+q*.12,y-.32,z+.74,.045,bk) for q in(-1,1)];[ball(x+q*.36,y-.12,z+.18,.15,br,(1,1.3,1)) for q in(-1,1)];[ball(x+q*.24,y-.42,z-.06,.17,br) for q in(-1,1)]
# ---- свет
EX=dict(cl=.55,it=.42,id=.45,za=.45,jp=.45,eg=.35,us=.55)[SCN]
nastr(EX,.55);W_=s.world.node_tree;[W_.links.remove(l) for l in list(W_.links) if l.to_node.name=='Background' and l.to_socket.name=='Color'];W_.nodes['Background'].inputs[0].default_value=(.52,.60,1.,1);W_.nodes['Background'].inputs[1].default_value=.62
s.view_settings.look='AgX - Medium High Contrast' if 0 else 'AgX - Punchy';s.render.resolution_x,s.render.resolution_y=1080,1920;s.render.image_settings.quality=95;s.cycles.max_bounces=3
kk=2.4 if SCN=='us' else 1.;area((-4*kk**.5,-5*kk**.5,8.5*kk**.5),(0,0,1),900*kk**1.5,3.5,(1,.86,.66));L_=bpy.data.lights.new('sun','SUN');L_.energy=1.9;L_.color=(.55,.70,1);L_.angle=.05;o=link('sun',L_);o.rotation_euler=(Vector((-1.6,-1.3,-2.6))).to_track_quat('-Z','Y').to_euler()
CV=dict(cl=(.6,.1,.15),it=(.3,.5,.3),id=(.7,.3,.3),za=(.1,.4,.2),ls=(.1,.3,.6),jp=(.8,.5,.55),eg=(.8,.7,.5),us=(.4,.3,.6),ca=(.8,.3,.3));PRX={n:prok(1.,CV[n]) for n in Q.balls(0)}
KM=bpy.data.cameras.new('k');KM.sensor_width=36;KM.clip_end=900;CA=link('k',KM);s.camera=CA;CA.rotation_mode='QUATERNION'
def stav(t,fr):
    out=[]
    for n,b in Q.balls(t).items(): o=PRX[n];o.location=b['P'];o.scale=(b['r']*.96*b['sx'],b['r']*.96,b['r']*.96*b['sy']);out.append(o)
    if 'z' in PODV: q=Q.pod(t);o=PODV['z'];o.location=q[:3];o.scale=q[3:6];o.rotation_quaternion=Euler((q[7],0,q[6])).to_quaternion();out.append(o)
    if SCN=='it': w=t-Q.ST;u=ss(t,Q.ST+.05,Q.ST+.45);KAR.location=(-4.60+.5*u,2.75,2.75-1.85*u);KAR.rotation_quaternion=Euler((.9*u+.25*math.exp(-6*max(0,w))*math.sin(w*22)*(w>0),.35*u,0)).to_quaternion();out.append(KAR)
    if SCN=='jp':
        a=Q.shk(t);zq=Q.zq(t);RZ=Euler((0,0,-RX_)).to_matrix();SH.rotation_quaternion=(RZ@Euler((a,0,0)).to_matrix()).to_quaternion();SH.location=(5.5,.62,zq*.4);out.append(SH);f=ss(t,.18,.62);AN.rotation_quaternion=Euler((0,-1.52*f+.10*math.sin(t*28)*(t<.2),.5*f)).to_quaternion();AN.location=(-.75,3.0,zq*.5+.39*f);out.append(AN);M=RZ@Euler((a,0,0)).to_matrix();r=random.Random(9);t0=.80
        for i,o in enumerate(LET):
            p=Vector(o['p']);q=[r.uniform(-1,1) for _ in range(6)]
            if t<t0: o.location=SH.location+M@p;o.rotation_quaternion=M.to_quaternion()
            else:
                d=t-t0;aa=Q.shk(t0);p0=SH.location*1.+RZ@Euler((aa,0,0)).to_matrix()@p;vz=2.5+2*abs(q[2]);g=11.;z0=p0.z;T1=(vz+math.sqrt(vz*vz+2*g*max(.01,z0-.1)))/g;u=min(d,T1);x=p0.x-(1.5+2.5*abs(q[1])+p.z*.7)*u;y=p0.y+(q[0]*2.4+(1.9 if q[0]>0 else -1.9))*u;z=max(.1,z0+vz*u-g*u*u/2);o.location=(x,y,z);o.rotation_quaternion=Euler((aa+q[3]*7*u,q[4]*7*u,q[5]*5*u)).to_quaternion() if d<T1 else Euler((0,1.57,q[5]*5*T1)).to_quaternion()
            out.append(o)
    C,TT,fl=Q.kam(t);a=Vector(C);CA.location=a;q=(Vector(TT)-a).to_track_quat('-Z','Y')
    if fr==0: stav.q=q
    elif stav.q.dot(q)<0: q=-q
    CA.rotation_quaternion=q;KM.lens=fl;out.append(CA);return out
os.makedirs(AK[2],exist_ok=True);A_,B__=int(AR_[5]),int(AR_[6]);STEP=int(AR_[7]) if len(AR_)>7 else 1
for f in range(A_,B__,STEP):
    p='%s/%05d'%(AK[2],f+100)
    if os.path.exists(p+'.npz'): continue
    t=f/60;tt=time.time();kr_stav(t);odeyalo(t);snyat(p,stav,t-.0025,t+.0025,None);print(f,round(time.time()-tt,1),flush=True)
