# om3d.py — съёмка. python3.13 om3d.py СЦЕНА масштаб проб папка от до [шаг]
import sys,os,time
AR_=sys.argv[:];SCN=AR_[1];AK=AR_[2:5];exec(open('/home/claude/gta/kino3d.py').read().replace('/tmp/_z.exr','/tmp/_z%d.exr'%os.getpid()))
OM='/home/claude/om/';sys.path.insert(0,OM);import ot;Q=ot.SC[SCN];from ot import ss,li,mx,dz,dy,VZ;from verb import KOST;from skel import *
from mathutils import noise as MN
rnd=random.Random(3);NR=np.random.default_rng(5);P_I=math.pi
hxl=lambda h:tuple((int(h[i:i+2],16)/255)**2.2 for i in(1,3,5))
VAL={}
def val(T,n):                                                          # число, которое меняется по кадрам
    q=nd_(T,'ShaderNodeValue');VAL.setdefault(n,[]).append(q);return q.outputs[0]
def nd_(T,k,**w):
    q=T.nodes.new(k)
    for a,b in w.items(): setattr(q,a,b)
    return q
def M_(T,op,a,b=None,c=None,clamp=False):
    q=nd_(T,'ShaderNodeMath',operation=op,use_clamp=clamp)
    for i,v in enumerate((a,b,c)):
        if v is None: continue
        if isinstance(v,(int,float)): q.inputs[i].default_value=v
        else: T.links.new(v,q.inputs[i])
    return q.outputs[0]
def ns(T,sc,det=4,vec=None,ob=False):
    n=nd_(T,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=det
    T.links.new(vec or nd_(T,'ShaderNodeNewGeometry').outputs['Position'],n.inputs['Vector']);return n.outputs[0]
def mixc(T,f,a,b):
    q=nd_(T,'ShaderNodeMix',data_type='RGBA');T.links.new(f,q.inputs[0]) if not isinstance(f,(int,float)) else setattr(q.inputs[0],'default_value',f)
    for s_,v in((q.inputs[6],a),(q.inputs[7],b)):
        if isinstance(v,tuple): s_.default_value=(*v,1)
        else: T.links.new(v,s_)
    return q.outputs[2]
LED,LED2,SNEG=(.36,.72,.98),(.86,.95,1.),(.88,.94,1.)
def moroz(M,sneg=.55,led=1.,imya='YF'):                                  # накрыть материал морозом: лёд, снег сверху, светящийся край
    T=M.node_tree;L=T.links;b=T.nodes['Principled BSDF'];g=nd_(T,'ShaderNodeNewGeometry');p=nd_(T,'ShaderNodeSeparateXYZ');L.new(g.outputs['Position'],p.inputs[0]);nn=nd_(T,'ShaderNodeSeparateXYZ');L.new(g.outputs['Normal'],nn.inputs[0])
    yf=val(T,imya);d=M_(T,'SUBTRACT',M_(T,'ADD',p.outputs[1],M_(T,'MULTIPLY',M_(T,'SUBTRACT',ns(T,1.6,6),.5),2.6)),yf);fr=M_(T,'DIVIDE',d,.32,clamp=True);dal=M_(T,'DIVIDE',d,2.4,clamp=True)
    v=nd_(T,'ShaderNodeTexVoronoi',feature='DISTANCE_TO_EDGE');v.inputs['Scale'].default_value=1.7;L.new(g.outputs['Position'],v.inputs['Vector']);tr_=M_(T,'SUBTRACT',1,M_(T,'DIVIDE',v.outputs[0],.035,clamp=True))
    ice=mixc(T,M_(T,'MULTIPLY',ns(T,2.2,5),1.1,clamp=True),LED,LED2);ice=mixc(T,M_(T,'MULTIPLY',tr_,.75),ice,(1,1,1));sn=M_(T,'MULTIPLY',M_(T,'MULTIPLY',M_(T,'GREATER_THAN',nn.outputs[2],.0),M_(T,'DIVIDE',M_(T,'SUBTRACT',ns(T,.8,5),1-sneg-.06),.10,clamp=True)),dal);ice=mixc(T,sn,ice,SNEG)
    old=b.inputs['Base Color'];src=old.links[0].from_socket if old.links else tuple(old.default_value)[:3];L.new(mixc(T,M_(T,'MULTIPLY',fr,led),src,ice),old)
    r0=b.inputs['Roughness'].default_value;L.new(M_(T,'ADD',M_(T,'MULTIPLY',fr,M_(T,'SUBTRACT',M_(T,'MULTIPLY',sn,.6),r0-.10)),r0),b.inputs['Roughness'])
    kr=M_(T,'MULTIPLY',M_(T,'MULTIPLY',fr,M_(T,'SUBTRACT',1,M_(T,'DIVIDE',d,.75,clamp=True))),3.2);b.inputs['Emission Color'].default_value=(.25,.75,1,1);L.new(kr,b.inputs['Emission Strength']);return M
def kart_xy(n,f,o,w,h,r=.8,bump=0,bs=60,loc=True):                         # картинка по координатам предмета
    M=mat(n,(1,1,1),r);T=M.node_tree;L=T.links;b=T.nodes['Principled BSDF'];c=nd_(T,'ShaderNodeTexCoord');mp=nd_(T,'ShaderNodeMapping',vector_type='TEXTURE');mp.inputs['Location'].default_value=(o[0],o[1],0);mp.inputs['Scale'].default_value=(w,h,1);L.new(c.outputs['Object'],mp.inputs[0]);t=nd_(T,'ShaderNodeTexImage');t.image=bpy.data.images.load(OM+'m/'+f+'.png');t.extension='EXTEND';L.new(mp.outputs[0],t.inputs[0]);L.new(t.outputs[0],b.inputs['Base Color'])
    if bump: B_=nd_(T,'ShaderNodeBump');B_.inputs['Strength'].default_value=bump;B_.inputs['Distance'].default_value=.03;L.new(ns(T,bs,3,c.outputs['Object']),B_.inputs['Height']);L.new(B_.outputs[0],b.inputs['Normal'])
    return M
def mesh_(n,V,F,MM,sm=True,mi=None):
    me=bpy.data.meshes.new(n);V=np.asarray(V,np.float32);F=np.asarray(F,np.int32);me.vertices.add(len(V));me.vertices.foreach_set('co',V.ravel());me.loops.add(F.size);me.loops.foreach_set('vertex_index',F.ravel());me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,F.size,F.shape[1],dtype=np.int32))
    for m in (MM if isinstance(MM,list) else [MM]): me.materials.append(m)
    if mi is not None: me.polygons.foreach_set('material_index',np.asarray(mi,np.int32))
    if sm is not False: me.polygons.foreach_set('use_smooth',np.ones(len(F),bool) if sm is True else np.asarray(sm,bool))
    me.update();return link(n,me)
def upd(o,V): o.data.vertices.foreach_set('co',np.asarray(V,np.float32).ravel());o.data.update()
def bil(a,x,y): x=np.clip(x,0,a.shape[1]-1.01);y=np.clip(y,0,a.shape[0]-1.01);i=x.astype(int);j=y.astype(int);u=x-i;v=y-j;return (a[j,i]*(1-u)+a[j,i+1]*u)*(1-v)+(a[j+1,i]*(1-u)+a[j+1,i+1]*u)*v
PL={}
def obryv(n,c=('#e8b45a','#b8743a','#8a4a28','#6a3420')):                  # обрыв: слои породы
    M=mat(n,hxl(c[1]),.85);T=M.node_tree;L=T.links;b=T.nodes['Principled BSDF'];c0=nd_(T,'ShaderNodeTexCoord');p=nd_(T,'ShaderNodeSeparateXYZ');L.new(c0.outputs['Object'],p.inputs[0]);z=M_(T,'ADD',M_(T,'MULTIPLY',p.outputs[2],.62),M_(T,'ADD',.38,M_(T,'MULTIPLY',M_(T,'SUBTRACT',ns(T,1.5,4,c0.outputs['Object']),.5),.35)))
    r=nd_(T,'ShaderNodeValToRGB');r.color_ramp.interpolation='EASE';e=r.color_ramp.elements;e[0].position=.0;e[0].color=(*hxl(c[3]),1);e[1].position=1.;e[1].color=(*hxl(c[0]),1)
    for q,k in((.30,c[2]),(.48,c[1]),(.60,c[2]),(.72,c[1]),(.86,c[0])): x=e.new(q);x.color=(*hxl(k),1)
    L.new(z,r.inputs[0]);L.new(r.outputs[0],b.inputs['Base Color']);B_=nd_(T,'ShaderNodeBump');B_.inputs['Strength'].default_value=.7;B_.inputs['Distance'].default_value=.06;L.new(ns(T,6,6,c0.outputs['Object']),B_.inputs['Height']);L.new(B_.outputs[0],b.inputs['Normal']);return M
def plita(n,Mt,Mb,h=.055,dno=1.1,verh=VZ):                                 # плита страны: верх, обрыв, рваное дно; одно тело
    Z=np.load(OM+f'm/{n}.npz');s0,z0=Z['s'],Z['z'];ox,oy,st=Z['o'];w,hh=s0.shape[1]*st,s0.shape[0]*st;xs=np.arange(0,w,h);ys=np.arange(0,hh,h);X,Y=np.meshgrid(xs,ys);f=lambda x,y:bil(s0,x/st,y/st);S=f(X,Y);e=st*1.5;gx=(f(X+e,Y)-f(X-e,Y))/2/e;gy=(f(X,Y+e)-f(X,Y-e))/2/e
    ok=S>-.72*h;cell=ok[:-1,:-1]&ok[1:,:-1]&ok[:-1,1:]&ok[1:,1:];m=S<.38*h;X=np.where(m,X-gx*S,X);Y=np.where(m,Y-gy*S,Y);S=np.where(m,0,S);us=np.zeros_like(ok);us[:-1,:-1]|=cell;us[1:,:-1]|=cell;us[:-1,1:]|=cell;us[1:,1:]|=cell;ix=-np.ones(S.shape,int);ix[us]=np.arange(us.sum());j,i=np.where(cell);F=np.c_[ix[j,i],ix[j,i+1],ix[j+1,i+1],ix[j+1,i]]
    x,y,q=X[us],Y[us],S[us];zv=verh+bil(z0,x/st,y/st)-.10*(1-np.sqrt(1-(1-np.clip(q/.10,0,1))**2));V=np.c_[x+ox,y+oy,zv];N=len(V)
    nz=np.array([MN.fractal(Vector((a*.55,b*.55,3.)),1.,2.,5) for a,b in zip(x,y)]);Vb=V.copy();Vb[:,2]=-.12-dno*np.clip(q/1.4,0,1)**.7*(.55+.8*np.clip(nz+.35,0,1.2))
    p=np.pad(cell,1);E=[]
    a,b=np.nonzero(cell&~p[:-2,1:-1]);E.append(np.c_[ix[a,b],ix[a,b+1]]);a,b=np.nonzero(cell&~p[2:,1:-1]);E.append(np.c_[ix[a+1,b+1],ix[a+1,b]]);a,b=np.nonzero(cell&~p[1:-1,:-2]);E.append(np.c_[ix[a+1,b],ix[a,b]]);a,b=np.nonzero(cell&~p[1:-1,2:]);E.append(np.c_[ix[a,b+1],ix[a+1,b+1]]);E=np.vstack(E)
    kr=np.unique(E);no=-np.ones(N,int);no[kr]=np.arange(len(kr));gxk=(f(V[kr,0]-ox+e,V[kr,1]-oy)-f(V[kr,0]-ox-e,V[kr,1]-oy))/2/e;gyk=(f(V[kr,0]-ox,V[kr,1]-oy+e)-f(V[kr,0]-ox,V[kr,1]-oy-e))/2/e
    R_=[];lv=[.86,.66,.44,.20];AV=[V,Vb]
    for li_,l in enumerate(lv): d=np.array([MN.noise(Vector((a*2.2,b*2.2,l*5)))*.10+(.05 if li_%2 else -.02) for a,b in V[kr,:2]]);AV.append(np.c_[V[kr,0]-gxk*d,V[kr,1]-gyk*d,np.full(len(kr),l*verh)])
    r0=lambda k:(E[:,k]) ;ring=[lambda k:E[:,k]]+[(lambda o:(lambda k:o+no[E[:,k]]))(2*N+i*len(kr)) for i in range(4)]+[lambda k:N+E[:,k]];FF=[F,F[:,::-1]+N]
    for a_,b_ in zip(ring,ring[1:]): FF.append(np.c_[a_(1),a_(0),b_(0),b_(1)])
    mi=np.concatenate([np.zeros(len(F)),np.ones(sum(len(k) for k in FF[1:]))]);o=mesh_(n,np.vstack(AV),np.vstack(FF),[Mt,Mb],True,mi);PL[n]=dict(o=o,vys=lambda a,b:VZ+float(bil(z0,np.array([(a-ox)/st]),np.array([(b-oy)/st]))[0]),sd=lambda a,b:bil(s0,(np.asarray(a)-ox)/st,(np.asarray(b)-oy)/st),w=(ox,oy,w,hh));return o
def tkart(n,**k): Z=np.load(OM+f'm/{n}.npz');s0=Z['s'];st=Z['o'][2];return kart_xy('t_'+n,n,Z['o'][:2],s0.shape[1]*st,s0.shape[0]*st,**k)
# ---- пирамида из блоков
def piramida(x,y,z,a,M,n=11,par=None):
    h=a*.64;V=[];F=[];r=random.Random(int(a*100))
    for j in range(n):
        w=a*(1-j/n);m=max(1,int(round((n-j)*1.0)));c=w/m
        for i in range(m):
            for q in range(m):
                if 0<i<m-1 and 0<q<m-1: continue
                k=len(V);cx,cy=-w/2+(i+.5)*c,-w/2+(q+.5)*c;e=c/2*.955;d=r.uniform(-.02,.02)*a*.5;z0,z1=j*h/n,(j+1)*h/n*.995+0*d;g=.12*e
                V+=[(cx+d*.3+sx*e,cy+sy*e,z0) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]+[(cx+d*.3+sx*e,cy+sy*e,z1-g) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]+[(cx+d*.3+sx*(e-g),cy+sy*(e-g),z1) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]
                F+=[(k+u,k+(u+1)%4,k+4+(u+1)%4,k+4+u) for u in range(4)]+[(k+4+u,k+4+(u+1)%4,k+8+(u+1)%4,k+8+u) for u in range(4)]+[(k+8,k+9,k+10,k+11)]
    o=mesh_('pir',V,F,M,False);o.location=(x,y,z-.12);o.rotation_euler=(0,0,.35);o.parent=par;t=lathe(0,0,0,[(a/n*.72,0),(.004,a/n*.80)],GLD,4);t.location=(x,y,z-.12+h*.955);t.rotation_euler=(0,0,.35+P_I/4);t.parent=par;return o
# ---- пальма: ствол кольцами, листья с перьями; гнётся
class Palma:
    def __init__(k,x,y,z,h,par,sd=1):
        r=random.Random(sd);k.h=h;V=[];F=[];n=14;kr=16
        for j in range(kr):
            for q,(rr,zz) in enumerate(((.105-.045*j/kr,0),(.135-.05*j/kr,.75),(.10-.045*j/kr,1.))): V+=[(rr*h/3*math.cos(6.2832*i/n),rr*h/3*math.sin(6.2832*i/n),(j+zz)*h/kr) for i in range(n)]
        F=[(a*n+i,a*n+(i+1)%n,(a+1)*n+(i+1)%n,(a+1)*n+i) for a in range(kr*3-1) for i in range(n)];k.s=mesh_('stv',V,F,STV);k.sV=np.array(V);LV=[];LF=[]
        for i in range(13):
            a=i*2.39996+r.uniform(-.2,.2);l=r.uniform(.42,.55)*h;up=r.uniform(.15,1.15);m=22
            for j in range(m):
                u=(j+.5)/m
                for s_ in(-1,1):
                    c=lambda q:np.array([l*q*math.cos(a)*(1-.25*q),l*q*math.sin(a)*(1-.25*q),h+l*(up*q*.75-1.0*q*q*(.45+up*.5))]);p=c(u);tg=c(min(1,u+.05))-p;tg/=np.linalg.norm(tg)+1e-9;sd_=np.array([-math.sin(a),math.cos(a),0])*s_;ll=l*.34*math.sin(P_I*min(1,.12+u*.86))**.7;tip=p+(sd_*.80+tg*.62+np.array([0,0,-.34-.2*u]))*ll;w=tg*ll*.085;q=len(LV);mid=(p+tip)/2+np.array([0,0,.05*ll]);LV+=[p-w*.6,p+w*.6,mid+w,mid-w,tip];LF+=[(q,q+1,q+2,q+3),(q+3,q+2,q+4,q+4)]
        LF2=[(a,b,c,d) for a,b,c,d in LF];me=bpy.data.meshes.new('l');me.from_pydata([tuple(v) for v in LV],[],[f if f[2]!=f[3] else f[:3] for f in LF2]);me.materials.append(LST);k.l=link('l',me);k.lV=np.array(LV);k.p=(x,y,z);[setattr(o,'parent',par) or setattr(o,'location',(x,y,z-.05)) for o in(k.s,k.l)]
        for i in range(5): a=i*1.26;ball(0,0,0,.085*h/3,FIN,(1,1,1.2)).parent=par;o=bpy.context.object if 0 else s.collection.objects[-1];o.location=(x+.13*h/3*math.cos(a),y+.13*h/3*math.sin(a),z+h*.955)
    def gnut(k,bx,by,dr,t):
        for o,V in((k.s,k.sV),(k.l,k.lV)):
            q=np.clip(V[:,2]/k.h,0,1.1);W=V.copy();ro=np.hypot(V[:,0],V[:,1]);tp=np.clip((ro-.15)/(.5*k.h),0,1);W[:,0]+=bx*q*q*k.h;W[:,1]+=by*q*q*k.h;W[:,2]-=(bx*bx+by*by)*q*q*k.h*.5
            if o is k.l: W[:,2]+=dr*tp*np.sin(t*23+np.arctan2(V[:,1],V[:,0])*3)*.22+abs(dr)*tp*.15
            upd(o,W)
# ---- верблюд
class Verb:
    def __init__(k,par):
        k.Z=Z=np.load(OM+'verb.npz');k.S=Skel(KOST);k.par=par;sh='#c8802e';k.m=mat('kozha',hxl('#b8722a'),.75);nt=hxl('#e8b070');T=k.m.node_tree
        k.t=mesh_('vt',Z['v'],np.c_[Z['f']],k.m);k.c=mesh_('vc',Z['v2'],Z['f2'],mat('guba',hxl('#c88a4a'),.5));n=len(Z['hk']);H=bpy.data.hair_curves.new('h');H.add_curves([3]*n);r=H.attributes.new('radius','FLOAT','POINT');k.rr=np.tile([.0040,.0030,.0006],n)*np.repeat(np.clip(Z['hl']/.05,.6,1.2),3);r.data.foreach_set('value',(k.rr*Q.VS).astype(np.float32))
        M=mat('sherst',hxl(sh),.55);T=M.node_tree;hi=nd_(T,'ShaderNodeHairInfo');cr=nd_(T,'ShaderNodeValToRGB');e=cr.color_ramp.elements;e[0].color=(*hxl('#a8621e'),1);e[1].color=(*hxl('#f0b05a'),1);T.links.new(M_(T,'ADD',M_(T,'MULTIPLY',hi.outputs['Intercept'],.65),M_(T,'MULTIPLY',hi.outputs['Random'],.35)),cr.inputs[0]);T.links.new(cr.outputs[0],T.nodes['Principled BSDF'].inputs['Base Color'])
        for q in(k.m,M): moroz(q,.35,.55,'YV')
        H.materials.append(M);k.h=link('h',H)
        # глаза: белок, радужка, зрачок; веки с ресницами
        k.gl=[];bl=mat('belok',(.92,.90,.86),.08,coat=1.);ra=mat('radu',hxl('#7a3c10'),.1,coat=1.);zr=mat('zra',(.008,.005,.004),.05,coat=1.);bk=mat('blik',(1,1,1),.3,em=(1,1,1),es=3.);vk=mat('veko',hxl('#b8702a'),.7);rs=mat('resn',(.02,.012,.01),.5)
        for s_ in(1,-1):
            e=link('glaz',None);e.rotation_mode='QUATERNION';z=link('zr',None);z.parent=e;z.rotation_mode='QUATERNION';o=ball(0,0,0,.100,bl);o.parent=e
            for rr,d,mm in((.064,.062,ra),(.040,.074,zr)): o=ball(0,0,0,rr,mm,(1,.55,1));o.parent=z;o.location=(0,d,0)
            for a,b,rr in((.020,.026,.014),(-.016,-.018,.007)): o=ball(0,0,0,rr,bk);o.parent=e;o.location=(a,.103,b)
            V_=[];F_=[];n1,n2=20,10
            for j in range(n2+1):
                for i in range(n1+1): a=P_I*i/n1;b=P_I/2*j/n2;V_.append((.110*math.cos(a),.110*math.sin(a)*math.sin(b),.110*math.sin(a)*math.cos(b)))
            F_=[(j*(n1+1)+i,j*(n1+1)+i+1,(j+1)*(n1+1)+i+1,(j+1)*(n1+1)+i) for j in range(n2) for i in range(n1)];v=mesh_('veko',V_,F_,vk);v.parent=e;v.rotation_mode='QUATERNION';w=mesh_('vekon',V_,F_,vk);w.parent=e;w.rotation_mode='QUATERNION'
            for i in range(11): a=P_I*(.14+.72*i/10);p0=Vector((.112*math.cos(a),.112*math.sin(a),0));d=Vector((math.cos(a)*.75,math.sin(a)*.8,.0));o=tube([p0,p0+d*.045+Vector((0,0,.006)),p0+d*.085+Vector((0,0,.038))],.0052,rs);o.parent=v
            k.gl.append((s_,e,z,v,w))
        k.gM=Z['v'][np.argmin(np.linalg.norm(Z['v']-np.array([1.80,.21,2.6]),axis=1))]
        # попона, уздечка, кисточки: точки держатся за туловище и голову
        k.vesch=[];po=popona();N=36;M2=30;Vp=[];from verb import vse
        for j in range(M2+1):
            for i in range(N+1):
                x=-.52+.86*i/N;u=(j/M2*2-1)*1.62;d=np.array([math.sin(u),math.cos(u)*1.0]);c=np.array([x,0,1.62]);l=np.linspace(.2,1.05,60);pt=c+np.c_[np.zeros(60),l*d[0],l*d[1]];f=vse(pt);q=np.argmax(f>.028);Vp.append(pt[q] if f[q]>.028 else pt[-1])
        Vp=np.array(Vp);Fp=[(j*(N+1)+i,j*(N+1)+i+1,(j+1)*(N+1)+i+1,(j+1)*(N+1)+i) for j in range(M2) for i in range(N)];o=mesh_('pop',Vp,Fp,po);uv=o.data.uv_layers.new(name='u');vi=np.array(Fp).ravel();uv.data.foreach_set('uv',np.c_[(vi%(N+1))/N,(vi//(N+1))/M2].astype(np.float32).ravel());so=o.modifiers.new('s','SOLIDIFY');so.thickness=.035;so.offset=1;W=np.zeros((len(Vp),len(KOST)));W[:,0]=1;k.vesch.append((o,Vp,W))
        cz=['#e8203c','#1c56d8','#ffc21a','#18a878'];K_=[];
        for s_ in(0,M2):
            for i in range(0,N+1,2): K_.append((Vp[s_*(N+1)+i],cz[(i//2)%4],0,.16))
        gi=[q[0] for q in KOST].index('golova')
        for x0,rz,ry in((1.98,.158,.163),(1.70,.20,.225)):
            R=[];
            for i in range(29): a=6.2832*i/28;c=np.array([x0,0,2.50 if x0>1.9 else 2.55]);d=np.array([0,math.sin(a),math.cos(a)]);l=np.linspace(.05,.4,70);pt=c+l[:,None]*d;f=vse(pt);q=np.argmax(f>.018);R.append(pt[q])
            V_=np.array(R);t=np.array([[p+np.array([dx,0,0])+(p-[x0,0,2.52])*dd for dx,dd in((-.022,0),(-.022,.09),(.022,.09),(.022,0))] for p in V_]).reshape(-1,3);F_=[(4*i+a,4*i+(a+1)%4,4*i+4+(a+1)%4,4*i+4+a) for i in range(28) for a in range(4)];o=mesh_('uzd',t,F_,mat('uzd','#',.5) if 0 else C2('#d81e3a',.5));W=np.zeros((len(t),len(KOST)));W[:,gi]=1;k.vesch.append((o,t,W))
            if x0>1.9:
                for s_ in(1,-1): K_.append((V_[7 if s_>0 else 21]+np.array([0,.012*s_,-.02]),'#ffc21a',gi,.13))
        for p,c,b,l in K_:
            n=10;pr=[(.012,0),(.030,-.02),(.022,-.045),(.034,-.075),(.044,-l*.8),(.030,-l)];V_=np.array([(r*math.cos(6.2832*i/n),r*math.sin(6.2832*i/n),z) for r,z in pr for i in range(n)]);F_=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(pr)-1) for i in range(n)];o=mesh_('kis',V_,F_,C2(c,.8));k.vesch.append((o,V_,(p,b)))
        k.sos=lathe(0,0,0,[(.045,0),(.036,-.10),(.022,-.28),(.003,-.46)],LEDM,12);k.sos2=lathe(0,0,0,[(.030,0),(.022,-.08),(.003,-.26)],LEDM,12);[setattr(o,'parent',par) or setattr(o,'rotation_mode','QUATERNION') for o in(k.sos,k.sos2)]
        for o in [k.t,k.c,k.h]+[q[0] for q in k.vesch]+[g[1] for g in k.gl]: o.parent=par
        # ледяная корка и её осколки
        v,n,f=Z['v'],Z['n'],Z['f'];nz=np.array([MN.fractal(Vector(q*3.2),1.,2.,3) for q in v]);k.ko=v+n*(.055+.035*nz)[:,None];sd=v[NR.choice(len(v),230,replace=False)];cn=v[f].mean(1);ce=np.argmin(((cn[:,None]-sd[None])**2).sum(-1),1);uf=f.ravel();k.ki=uf;k.kc=np.repeat(ce,3);k.k=mesh_('korka',k.ko[uf],np.arange(len(uf)).reshape(-1,3),LEDK,False);k.k.parent=par;so=k.k.modifiers.new('s','SOLIDIFY');so.thickness=.03;so.offset=1;r=NR;k.no3=np.array([MN.noise(Vector(q*2.5)) for q in cn])*.5;m=230;k.sv=r.normal(0,1,(m,3));k.sx=r.normal(0,1,(m,3));k.sx/=np.linalg.norm(k.sx,axis=1)[:,None];k.sw=r.uniform(5,16,m);k.cz=None
    def kadr(k,t):
        Z=k.Z;p=Q.verb(t);Mx=k.S.poza(p);g=Q.VS;c,s_=math.cos(Q.VR),math.sin(Q.VR);G=np.array([[c,-s_,0],[s_,c,0],[0,0,1]])*g;o=np.array([Q.VP[0],Q.VP[1],VERBZ]);f=lambda v:v@G.T+o
        v,_=k.S.ten(Mx,Z['v'],Z['w']);upd(k.t,f(v));q,_=k.S.ten(Mx,Z['v2'],Z['w2']);upd(k.c,f(q));h,A=k.S.ten(Mx,Z['hk'],Z['hw']);d=napr(A,Z['hd']);n=napr(A,Z['hn']);L=Z['hl'][:,None];zm=Q.zamerz(t) if t<Q.CH else 0;ve=np.zeros(3)
        if t<Q.UD: d=d+np.array([0,0,1.2])*.8;d/=np.linalg.norm(d,axis=1)[:,None]
        if t>=Q.CH: w=t-Q.CH;d=d+n*.9*math.exp(-w*5)+np.array([-.9,0,0])*math.exp(-w*7)+.35*np.sin(w*60+h[:,:1]*9)*n*math.exp(-w*5);d/=np.linalg.norm(d,axis=1)[:,None]
        pu=1+(.9*math.exp(-(t-Q.CH)*4) if t>=Q.CH else 0);pt=np.stack([h-n*.004,h+d*L*.55*pu+n*L*.12,h+d*L*pu+np.array([0,0,-.22])*L],1);k.h.data.position_data.foreach_set('vector',f(pt.reshape(-1,3)).astype(np.float32).ravel());k.h.data.update_tag()
        gi=k.S.i['golova'];MG=Mx[gi];RG=MG[:,:3];ve_,lx,ly=Q.vek(t)
        for sg,e,z,ve,vn in k.gl:
            c0=np.array([1.800,sg*.158,2.605]);e.location=f((RG@c0+MG[:,3])[None])[0];ax=Matrix((G/g@RG@R('z',-sg*0)@np.array([[sg*.0+1,0,0],[0,sg,0],[0,0,1.]])@R('z',-.34)).tolist());e.scale=(g,g,g)
            B_=G/g@RG;fy=B_@np.array([.46,sg*.88,.10]);fy/=np.linalg.norm(fy);fz=B_@np.array([0,0,1.]);fx=np.cross(fy,fz);fx/=np.linalg.norm(fx);fz=np.cross(fx,fy);e.rotation_quaternion=Matrix(np.c_[fx,fy,fz].tolist()).to_quaternion()
            z.rotation_quaternion=Euler((ly*.5,0,-lx*.6)).to_quaternion();ve.rotation_quaternion=Euler((-(P_I/2)*(.18+.92*ve_)+.0,0,0)).to_quaternion();vn.rotation_quaternion=Euler((P_I+.42-.55*ve_*0-.25*ve_,0,0)).to_quaternion()
        for o_,V,W in k.vesch:
            if isinstance(W,tuple): P0,b=W;q=Mx[b][:,:3]@P0+Mx[b][:,3];sw=.5*math.sin(t*14+P0[0]*7)*(1-zm);r_=R('y',sw*.6)@R('x',sw*.4);upd(o_,f(V@r_.T+q))
            else: q,_=k.S.ten(Mx,V,W);upd(o_,f(q))
        ic=ss(t,1.46,1.92)*(t<Q.CH);
        for o_,p0 in((k.sos,(2.30,.03,2.34)),(k.sos2,(2.27,-.09,2.35))): o_.location=f((RG@np.array(p0)+MG[:,3])[None])[0];o_.scale=(max(1e-3,ic**.5),)*2+(max(1e-3,ic*1.15),)
        # корка
        vk=k.S.ten(Mx,k.ko,Z['w'])[0];VAL_KO=1. if 1.30<t else 0.
        if t<Q.CH:
            k.k.location=(0,0,0) if VAL_KO else (0,0,-90);q=f(vk[k.ki]).reshape(-1,3,3);c0=q.mean(1);a=np.clip((c0[:,1]-.35*c0[:,2]+k.no3-(Q.moroz(t)-.45))/.5,0,1);q=np.where((a>0)[:,None,None],c0[:,None]+(q-c0[:,None])*np.where(a<1,a,1.)[:,None,None],np.array([0,0,-50.]));upd(k.k,q.reshape(-1,3))
        else:
            if k.cz is None:
                q,_=k.S.ten(k.S.poza(Q.verb(Q.CH-1e-4)),k.ko,Z['w']);k.last=f(q[k.ki]);k.cz=np.stack([np.bincount(k.kc,k.last[:,i],230)/np.maximum(1,np.bincount(k.kc,minlength=230)) for i in range(3)],1)
            w=t-Q.CH;ce=k.cz;C0=np.array([Q.VP[0],Q.VP[1],VERBZ+1.5]);d=ce-C0;d/=np.linalg.norm(d,axis=1)[:,None]+.2;vv=d*5.2+k.sv*1.5+np.array([1.6,-2.8,3.4]);e=(1-math.exp(-1.5*w))/1.5;pc=ce+vv*e+np.array([0,0,-1.])*5.2*w*w;pc[:,2]=np.maximum(pc[:,2],VZ+.12);an=k.sw*w;ax=k.sx;ca,sa=np.cos(an),np.sin(an);ii=k.kc;x=k.last-ce[ii];a=ax[ii];x=x*ca[ii,None]+np.cross(a,x)*sa[ii,None]+a*(x*a).sum(1)[:,None]*(1-ca[ii,None]);k.k.location=(0,0,0);upd(k.k,x*.92+pc[ii])
_C={}
def C2(h,r=.5,**k):
    if (h,r) not in _C: _C[h,r]=mat('c'+h,hxl(h),r,**k)
    return _C[h,r]
def popona():                                                          # узор попоны рисуем картинкой
    import numpy as np;n=512;y,x=np.mgrid[0:n,0:n]/n;c=lambda h:np.array(hxl(h))**(1/2.2);im=np.ones((n,n,3))*c('#d81e3a');u=(y*18)%18;st=np.floor(y*18).astype(int)
    for k,col in((1,'#ffc21a'),(3,'#1c46c4'),(5,'#ffffff'),(9,'#1c46c4'),(12,'#ffffff'),(14,'#1c46c4'),(16,'#ffc21a')): im[st==k]=c(col)
    z=np.abs(((x*10)%1)-.5)*2;f=y*18-np.floor(y*18);m=((st==7)|(st==10)|(st==3)|(st==14))&(np.abs(f-.5)<z*.42);im[m]=c('#ffd84a');e=np.minimum(np.minimum(x,1-x),np.minimum(y,1-y));im[e<.03]=c('#ffc21a');im*=(.93+.07*np.sin(x*700)*np.sin(y*700))[...,None]
    I=bpy.data.images.new('pop',n,n);I.pixels.foreach_set(np.dstack([im,np.ones((n,n))]).astype(np.float32).ravel());I.pack();M=mat('popona',(1,1,1),.85);T=M.node_tree;t=nd_(T,'ShaderNodeTexImage');t.image=I;T.links.new(t.outputs[0],T.nodes['Principled BSDF'].inputs['Base Color']);T.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value=.4;return moroz(M,.4,.8,'YV')
# ---- лёд
GLD=mat('zoloto',hxl('#ffc62a'),.22,m=1.);LEDM=mat('led',(.55,.82,1),.06,coat=1.);b_=LEDM.node_tree.nodes['Principled BSDF'].inputs;b_['Transmission Weight'].default_value=.55;b_['IOR'].default_value=1.2;b_['Emission Color'].default_value=(.35,.75,1,1);b_['Emission Strength'].default_value=.42
def korka_mat():                                                       # корка: прозрачная, блик по краям, иней пятнами, проявляется с морозом
    M=bpy.data.materials.new('korka');M.use_nodes=True;T=M.node_tree;L=T.links;T.nodes.clear();o=nd_(T,'ShaderNodeOutputMaterial');tr=nd_(T,'ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(.66,.88,1,1);g=nd_(T,'ShaderNodeBsdfPrincipled');g.inputs['Base Color'].default_value=(.42,.78,1,1);g.inputs['Roughness'].default_value=.07;g.inputs['Coat Weight'].default_value=1;g.inputs['Emission Color'].default_value=(.4,.8,1,1);g.inputs['Emission Strength'].default_value=.16
    fr=nd_(T,'ShaderNodeLayerWeight');fr.inputs[0].default_value=.42;f=M_(T,'ADD',M_(T,'MULTIPLY',fr.outputs['Facing'],.75),M_(T,'DIVIDE',M_(T,'SUBTRACT',ns(T,3.2,5),.52),.22,clamp=True),clamp=True);f=M_(T,'ADD',M_(T,'MULTIPLY',f,.66),.05);m=nd_(T,'ShaderNodeMixShader');L.new(f,m.inputs[0]);L.new(tr.outputs[0],m.inputs[1]);L.new(g.outputs[0],m.inputs[2])
    ge=nd_(T,'ShaderNodeNewGeometry');p=nd_(T,'ShaderNodeSeparateXYZ');L.new(ge.outputs['Position'],p.inputs[0]);k=M_(T,'DIVIDE',M_(T,'SUBTRACT',M_(T,'ADD',M_(T,'ADD',p.outputs[1],M_(T,'MULTIPLY',p.outputs[2],-.35)),M_(T,'MULTIPLY',ns(T,1.6,5),1.4)),val(T,'YK')),.25,clamp=True);t2=nd_(T,'ShaderNodeBsdfTransparent');q=nd_(T,'ShaderNodeMixShader');q.inputs[0].default_value=1.;L.new(t2.outputs[0],q.inputs[1]);L.new(m.outputs[0],q.inputs[2]);L.new(q.outputs[0],o.inputs[0]);return M
LEDK=korka_mat()
STV=mat('stvol',hxl('#9a5a28'),.8);LST=mat('list',hxl('#2fae3a'),.45,coat=.3);FIN=mat('finik',hxl('#c8501a'),.4)
# ---- сцена А
if SCN=='A':
    KRN=link('koren',None);KRN.rotation_mode='QUATERNION';MT=moroz(tkart('egy',r=.85,bump=.25,bs=90),.55);MB=moroz(obryv('obr'),.2);eg=plita('egy',MT,MB);eg.parent=KRN;E_=PL['egy'];VERBZ=E_['vys'](*Q.VP)-.02
    VERBZ=max(E_['vys'](Q.VP[0]+a,Q.VP[1]+b) for a in(-.6,0,.6) for b in(-.2,.2))-.10
    # ровная площадка под верблюдом и шаром
    me=eg.data;V=np.zeros(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',V);V=V.reshape(-1,3);u=V[:,2]>.9
    for (x,y),r,z in((Q.VP,2.3,VERBZ),(Q.BP,1.7,VZ+.06)): d=np.hypot(V[:,0]-x,(V[:,1]-y)*1.25);k=np.clip((r-d)/(r*.5),0,1);k=k*k*(3-2*k)*u;V[:,2]=V[:,2]*(1-k)+(z+.02*np.sin(V[:,0]*9+V[:,1]*7))*k
    me.vertices.foreach_set('co',V.ravel());me.update()
    kam_=mat('kam',hxl('#f0b85a'),.8);noise(kam_,scale=(1,1,1),sc=7,bump=.35,bd=.03);moroz(kam_,.55);moroz(STV,.35);moroz(LST,.62);piramida(-2.35,2.05,E_['vys'](-2.35,2.05),2.9,kam_,13,KRN);piramida(-.35,2.75,E_['vys'](-.35,2.75),1.75,kam_,9,KRN);PAL=[Palma(3.05,.75,E_['vys'](3.05,.75),2.9,KRN,2),Palma(2.15,1.55,E_['vys'](2.15,1.55),2.2,KRN,5)]
    VE=Verb(KRN)
    snm=lambda n:moroz_vsegda(tkart(n,r=.85,bump=.2))
    def moroz_vsegda(M): moroz(M,.80);VAL['YF'].remove(VAL['YF'][-1]) if 0 else None;q=VAL['YF'].pop();q.outputs[0].default_value=-60;return M
    MBS=moroz_vsegda(obryv('obr2',('#b8c8d8','#8a98a8','#6a7484','#4a5464')))
    for n in('swe','fin','dnk'): plita(n,snm(n),MBS,h=.07)
    # ёлки в снегу на соседях
    el=moroz_vsegda(mat('elka',hxl('#1c6a4a'),.8));r=random.Random(7);EV=[];EF=[]
    for n,m in(('swe',95),('fin',60),('dnk',8)):
        p=PL[n];ox,oy,w,h=p['w'];c=0;it=0
        while c<m and it<4000:
            it+=1;x,y=ox+r.random()*w,oy+r.random()*h
            if p['sd'](np.array([x]),np.array([y]))[0]<.22: continue
            z=p['vys'](x,y);g=r.uniform(.32,.62);c+=1
            for a_,(r0,z0,r1,z1) in enumerate(((.42,.18,.05,.62),(.33,.45,.04,.86),(.22,.70,.0,1.12))):
                k=len(EV);n1=10;EV+=[(x+r0*g*(1+.12*(i%2))*math.cos(6.2832*i/n1),y+r0*g*(1+.12*(i%2))*math.sin(6.2832*i/n1),z+z0*g) for i in range(n1)]+[(x+r1*g*math.cos(6.2832*i/n1),y+r1*g*math.sin(6.2832*i/n1),z+z1*g) for i in range(n1)];EF+=[(k+i,k+(i+1)%n1,k+n1+(i+1)%n1,k+n1+i) for i in range(n1)]
    mesh_('elki',EV,EF,el,False)
    # льдины
    lm=moroz_vsegda(mat('ldina',(.8,.92,1),.3))
    LDN=[]
    for i in range(60):
        a=r.uniform(0,6.28);d=r.uniform(5.2,10);x,y=d*math.cos(a)*1.05,d*math.sin(a)*.9-1
        if y>7 or max(p['sd'](np.array([x]),np.array([y]))[0] if (p['w'][0]<x<p['w'][0]+p['w'][2] and p['w'][1]<y<p['w'][1]+p['w'][3]) else -1 for p in PL.values())>-.4: continue
        n1=r.randint(6,9);q=r.uniform(.3,.95)
        if any(math.hypot(x-a_,y-b_)<q*1.15+c_*1.15 for a_,b_,c_ in LDN) or PL['egy']['w'][0]-.9<x<PL['egy']['w'][0]+PL['egy']['w'][2]+.6 and y>-5.2: continue
        LDN.append((x,y,q));A_=[(q*r.uniform(.75,1.1)*math.cos(6.2832*j/n1),q*r.uniform(.75,1.1)*math.sin(6.2832*j/n1)) for j in range(n1)];V_=[(x+u*1.0,y+v,.16) for u,v in A_]+[(x+u*1.06,y+v*1.06,-.1) for u,v in A_];me=bpy.data.meshes.new('ld');me.from_pydata(V_,[],[tuple(range(n1))]+[(j,n1+j,n1+(j+1)%n1,(j+1)%n1) for j in range(n1)]);me.materials.append(lm);o=link('ld',me);bv=o.modifiers.new('b','BEVEL');bv.width=.03
    # море: глубина от берега, пена; кольца от удара
    sd=np.full((420,420),-9.,np.float32);X,Y=np.meshgrid(np.linspace(-14,14,420),np.linspace(-14,14,420))
    for n in('swe','fin','dnk'): q=PL[n]['sd'](X,Y);ox,oy,w,h=PL[n]['w'];q=q-np.hypot(np.maximum(np.maximum(ox+.05-X,X-ox-w+.05),0),np.maximum(np.maximum(oy+.05-Y,Y-oy-h+.05),0));sd=np.maximum(sd,q)
    qe=PL['egy']['sd'](X,Y);ox,oy,w,h=PL['egy']['w'];dx=np.maximum(np.maximum(ox-X,X-ox-w),0);dyy=np.maximum(np.maximum(oy-Y,Y-oy-h),0);qe=qe-np.hypot(dx,dyy);I=bpy.data.images.new('sd',420,420,float_buffer=True);I.colorspace_settings.name='Non-Color';I.pixels.foreach_set(np.dstack([np.clip(-sd/6,0,1),np.clip(-qe/8,0,1),X*0,X*0+1]).astype(np.float32).ravel());I.pack()
    M=mat('more',hxl('#0a5ab8'),.12,coat=.6);T=M.node_tree;L=T.links;b=T.nodes['Principled BSDF'];g=nd_(T,'ShaderNodeNewGeometry');mp=nd_(T,'ShaderNodeMapping',vector_type='TEXTURE');mp.inputs['Location'].default_value=(-14,-14,0);mp.inputs['Scale'].default_value=(28,28,1);L.new(g.outputs['Position'],mp.inputs[0]);t=nd_(T,'ShaderNodeTexImage');t.image=I;t.extension='EXTEND';L.new(mp.outputs[0],t.inputs[0]);se=nd_(T,'ShaderNodeSeparateColor');L.new(t.outputs[0],se.inputs[0]);nn=ns(T,2.4,5)
    ds=M_(T,'ADD',M_(T,'MULTIPLY',se.outputs[0],6),M_(T,'MULTIPLY',M_(T,'SUBTRACT',nn,.5),.35));de=M_(T,'ADD',M_(T,'MULTIPLY',se.outputs[1],8),M_(T,'MULTIPLY',M_(T,'SUBTRACT',nn,.5),.55))
    lin=lambda d,c,w:M_(T,'SUBTRACT',1,M_(T,'DIVIDE',M_(T,'ABSOLUTE',M_(T,'SUBTRACT',d,c)),w,clamp=True));ME=M_(T,'MINIMUM',ds,M_(T,'ADD',de,M_(T,'MULTIPLY',M_(T,'SUBTRACT',1,val(T,'EST')),9)))
    c1=mixc(T,M_(T,'DIVIDE',ME,.9,clamp=True),hxl('#5ae0f0'),hxl('#1f8ae0'));c1=mixc(T,M_(T,'DIVIDE',ME,5,clamp=True),c1,hxl('#0a4ab0'));pe=M_(T,'ADD',lin(ds,.10,.10),M_(T,'MULTIPLY',lin(ds,.42,.05),.7),clamp=True);rk=val(T,'KOL');ks=val(T,'KOS');pe=M_(T,'ADD',pe,M_(T,'MULTIPLY',M_(T,'ADD',lin(de,rk,M_(T,'ADD',.12,M_(T,'MULTIPLY',rk,.10))),M_(T,'MULTIPLY',lin(de,M_(T,'MULTIPLY',rk,.55),.22),.7)),ks),clamp=True);pe=M_(T,'ADD',pe,M_(T,'MULTIPLY',lin(de,.10,.12),val(T,'EST')),clamp=True)
    L.new(mixc(T,pe,c1,(.95,.99,1)),b.inputs['Base Color']);w4=nd_(T,'ShaderNodeTexNoise',noise_dimensions='4D');w4.inputs['Scale'].default_value=1.6;w4.inputs['Detail'].default_value=4;L.new(g.outputs['Position'],w4.inputs['Vector']);L.new(val(T,'VOL'),w4.inputs['W']);B_=nd_(T,'ShaderNodeBump');B_.inputs['Strength'].default_value=.35;B_.inputs['Distance'].default_value=.25;L.new(w4.outputs[0],B_.inputs['Height']);L.new(B_.outputs[0],b.inputs['Normal']);mesh_('more',[(-700,-700,0),(700,-700,0),(700,700,0),(-700,700,0)],[(0,1,2,3)],M,False)
    # ледяные иглы, растут вместе с фронтом мороза
    IG=[];r=random.Random(12)
    while len(IG)<330:
        x,y=r.uniform(-4.4,4.4),r.uniform(-4,4)
        if PL['egy']['sd'](np.array([x]),np.array([y]))[0]<.12 or math.hypot(x-Q.VP[0],(y-Q.VP[1])*1.5)<1.75 or math.hypot(x-Q.BP[0],y-Q.BP[1])<1.35 or math.hypot(x-Q.VP[0]-1.4,y-Q.VP[1]+.8)<.8: continue
        z=PL['egy']['vys'](x,y);m=r.choice((1,1,3,4))
        for _ in range(m): IG.append((x+r.gauss(0,.10)*(m>1),y+r.gauss(0,.10)*(m>1),z-.05,r.uniform(.14,.42)*(1.5 if m>1 else 1),r.gauss(0,.32),r.gauss(0,.32)-.15,r.uniform(0,6)))
    n1=6;b0=np.array([(.17*math.cos(6.2832*i/n1),.17*math.sin(6.2832*i/n1),0) for i in range(n1)]+[(.15*math.cos(6.2832*i/n1),.15*math.sin(6.2832*i/n1),.72) for i in range(n1)]+[(0,0,1.)]);bf=[(i,(i+1)%n1,n1+(i+1)%n1,n1+i) for i in range(n1)]+[(n1+i,n1+(i+1)%n1,2*n1,2*n1) for i in range(n1)];IGR=np.array([(R('z',q[6])@R('x',q[4])@R('y',q[5])) for q in IG]);IGP=np.array([q[:3] for q in IG]);IGH=np.array([q[3] for q in IG])
    IGV=np.einsum('nij,vj->nvi',IGR,b0);me=bpy.data.meshes.new('igly');me.from_pydata(np.zeros((len(IG)*13,3)).tolist(),[],[tuple(k*13+v for v in (f if f[2]!=f[3] else f[:3])) for k in range(len(IG)) for f in bf]);me.materials.append(LEDM);IGO=link('igly',me)
    # снег в воздухе и комья от удара
    sn=mat('sneg',(.95,.98,1),.7,em=(.8,.9,1),es=.35);oc=np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],float);of=[(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)]
    def roy(n,m,M): me=bpy.data.meshes.new(n);me.from_pydata(np.zeros((m*6,3)).tolist(),[],[tuple(k*6+v for v in f) for k in range(m) for f in of]);me.materials.append(M);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));return link(n,me)
    SF=roy('hlop',700,sn);SP0=NR.uniform((-9,-9,0),(9,7,9),(700,3));SPr=NR.uniform(.012,.034,700);KM_=roy('kom',900,sn);qa=NR.uniform(0,6.283,900);KMv=np.c_[np.cos(qa),np.sin(qa),NR.uniform(.5,2.6,900)]*NR.uniform(1.2,4.6,900)[:,None]
    e=[];ii=np.where((V[:,2]>.15)&(V[:,2]<.25))[0];ii=NR.choice(ii,900);KMp=V[ii]*[1.03,1.03,0];cc=KMp[:,:2]/(np.linalg.norm(KMp[:,:2],axis=1)[:,None]+.1);KMv[:,:2]=cc*NR.uniform(.8,3.8,900)[:,None]+NR.normal(0,.6,(900,2));KMr=NR.uniform(.02,.095,900)
    PS=roy('pesok',1300,mat('pes',hxl('#f6b84a'),.9));PSi=NR.choice(np.where((V[:,2]>.5)&(V[:,2]<1.05))[0],1300);PSp=V[PSi];PSd=NR.uniform(0,.55,1300);PSr=NR.uniform(.015,.050,1300);PSv=NR.normal(0,.5,(1300,3))
    PRB=prok(1.,(.8,.7,.5))
# ---- сцена Б
if SCN=='B':
    VOD=mat('voda',hxl('#2a9af0'),.05,coat=1.);b=VOD.node_tree.nodes['Principled BSDF'].inputs;b['Emission Color'].default_value=(.25,.65,1,1);b['Emission Strength'].default_value=.12
    KRN=link('koren',None);KRN.rotation_mode='QUATERNION';KRN.location=(*Q.OF,0);MT=tkart('nor',r=.8,bump=.3,bs=30);T=MT.node_tree;L=T.links;b=T.nodes['Principled BSDF'];g=nd_(T,'ShaderNodeNewGeometry');oc_=nd_(T,'ShaderNodeTexCoord');p=nd_(T,'ShaderNodeSeparateXYZ');L.new(oc_.outputs['Object'],p.inputs[0]);nn=nd_(T,'ShaderNodeSeparateXYZ');L.new(g.outputs['True Normal'],nn.inputs[0]);z=p.outputs[2];zs=val(T,'ZS');nz=M_(T,'SUBTRACT',ns(T,3.2,6,oc_.outputs['Object']),.5);old=b.inputs['Base Color'].links[0].from_socket
    ska=M_(T,'DIVIDE',M_(T,'SUBTRACT',.80,nn.outputs[2]),.16,clamp=True);ska=M_(T,'MAXIMUM',ska,M_(T,'DIVIDE',M_(T,'SUBTRACT',M_(T,'ADD',z,M_(T,'MULTIPLY',nz,.5)),1.62),.25,clamp=True));c1=mixc(T,ska,old,mixc(T,ns(T,5,6,oc_.outputs['Object']),hxl('#5a5a72'),hxl('#a8a4b0')))
    v=nd_(T,'ShaderNodeTexVoronoi',feature='DISTANCE_TO_EDGE');v.inputs['Scale'].default_value=2.1;mp=nd_(T,'ShaderNodeMapping');mp.inputs['Scale'].default_value=(1.5,1.,.35);L.new(oc_.outputs['Object'],mp.inputs[0]);L.new(mp.outputs[0],v.inputs['Vector']);ru=M_(T,'SUBTRACT',1,M_(T,'DIVIDE',v.outputs[0],.075,clamp=True));ni=M_(T,'SUBTRACT',M_(T,'ADD',zs,M_(T,'MULTIPLY',nz,.55)),z);zon=M_(T,'MULTIPLY',M_(T,'DIVIDE',ni,.10,clamp=True),val(T,'RUC'));w=M_(T,'MULTIPLY',ru,zon)
    c1=mixc(T,M_(T,'MULTIPLY',zon,.22),c1,(.02,.05,.08));c1=mixc(T,w,c1,hxl('#3aa8ff'));sn=M_(T,'DIVIDE',M_(T,'MULTIPLY',ni,-1),.07,clamp=True);c1=mixc(T,sn,c1,(.93,.97,1));L.new(c1,b.inputs['Base Color']);L.new(M_(T,'SUBTRACT',.8,M_(T,'MULTIPLY',M_(T,'MAXIMUM',w,M_(T,'MULTIPLY',zon,.4)),.74)),b.inputs['Roughness'])
    no=plita('nor',MT,obryv('obrN',('#9ab07a','#8a7a6a','#5a5060','#3a3444')));no.parent=KRN;E_=PL['nor'];me=no.data;V=np.zeros(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',V);V=V.reshape(-1,3);x,y=Q.BP[0]-Q.OF[0],Q.BP[1]-Q.OF[1];d=np.hypot(V[:,0]-x,(V[:,1]-y)*1.2);k=np.clip((1.75-d)/.8,0,1);k=k*k*(3-2*k)*(V[:,2]>.9);V[:,2]=V[:,2]*(1-k)+(VZ+.05)*k;me.vertices.foreach_set('co',V.ravel());me.update();NV=V.copy()
    # ёлки
    el=mat('elka',hxl('#127a4a'),.75);noise(el,8,hxl('#0e6a40'),hxl('#2a9a5a')) if 0 else None;r=random.Random(7);EV=[];EF=[];ox,oy,w_,h_=E_['w'];c=0;it=0
    while c<150 and it<9000:
        it+=1;X,Y=ox+r.random()*w_,oy+r.random()*h_
        if E_['sd'](np.array([X]),np.array([Y]))[0]<.16 or math.hypot(X-x,Y-y)<1.55: continue
        z=E_['vys'](X,Y)
        if z>1.42: continue
        g_=r.uniform(.30,.58);c+=1
        for r0,z0,r1,z1 in((.05,-.1,.04,.25),(.42,.18,.05,.62),(.33,.45,.04,.86),(.22,.70,.0,1.12)):
            k=len(EV);n1=11;EV+=[(X+r0*g_*(1+.16*(i%2))*math.cos(6.2832*i/n1),Y+r0*g_*(1+.16*(i%2))*math.sin(6.2832*i/n1),z+z0*g_) for i in range(n1)]+[(X+r1*g_*math.cos(6.2832*i/n1),Y+r1*g_*math.sin(6.2832*i/n1),z+z1*g_) for i in range(n1)];EF+=[(k+i,k+(i+1)%n1,k+n1+(i+1)%n1,k+n1+i) for i in range(n1)]
    mesh_('elki',EV,EF,el,False).parent=KRN
    # пустыня вокруг: соседи и дно
    MO=obryv('obrP')
    for n in('lby','sdn','sau','isr','jor'): plita(n,tkart(n,r=.85,bump=.25,bs=70),MO,h=.08)
    xs=np.linspace(-7,7,240);X,Y=np.meshgrid(xs,xs);pz=(X*.8+Y*.6)/1.25+.35*np.sin(Y*.9)+.2*np.sin(X*1.7+Y);f_=pz-np.floor(pz);Zd=.50+.26*np.where(f_<.68,(f_/.68)**1.5,((1-f_)/.32)**1.1);n_=240;ix=np.arange(n_*n_).reshape(n_,n_);PM_=mat('pesd',hxl('#f6b84a'),.9);noise(PM_,scale=(9,14,9),sc=1.4,bump=.3,bd=.03);T=PM_.node_tree;[T.links.remove(l) for l in list(T.links) if l.to_socket.name=='Base Color'];mesh_('dno',np.c_[X.ravel(),Y.ravel(),Zd.ravel()],np.c_[ix[:-1,:-1].ravel(),ix[:-1,1:].ravel(),ix[1:,1:].ravel(),ix[1:,:-1].ravel()],PM_)
    xs=np.linspace(-90,90,300);ys=np.linspace(-20,150,280);X,Y=np.meshgrid(xs,ys);pz=(X*.35+Y*.94)/7.5+.55*np.sin(X*.11+Y*.05)+.3*np.sin(X*.23-Y*.09);f_=pz-np.floor(pz);Zd=.25+2.0*np.where(f_<.70,(f_/.70)**1.6,((1-f_)/.30)**1.1)*np.clip((np.hypot(X,Y)-11)/16,0,1)*(.6+.4*np.sin(X*.07+Y*.13));ix=np.arange(X.size).reshape(X.shape);mesh_('dal',np.c_[X.ravel(),Y.ravel(),Zd.ravel()],np.c_[ix[:-1,:-1].ravel(),ix[:-1,1:].ravel(),ix[1:,1:].ravel(),ix[1:,:-1].ravel()],mat('dald',hxl('#f4b04a'),.9))
    # водопады с края плиты
    e=np.where((V[:,2]>.80)&(V[:,2]<.90))[0];P_=V[e]+[*Q.OF,0];ok=(P_[:,1]<1.2);P_=P_[ok];cen=np.array([.2,-1.6]);an=np.arctan2(P_[:,1]-cen[1],P_[:,0]-cen[0]);FL=[]
    for i,a in enumerate((-2.75,-2.35,-2.0,-1.72,-1.38,-1.08,-.75,-.40,-.02)):
        j=np.argmin(np.abs(an-a)-.05*np.linalg.norm(P_[:,:2]-cen,axis=1));p=P_[j];dr=(p[:2]-cen)/np.linalg.norm(p[:2]-cen);FL.append((p,dr,.16+.13*((i*7)%5)/4,.05*((i*3)%4)))
    WM=mat('vodop',(.75,.90,1),.08,coat=1.);T=WM.node_tree;L=T.links;b=T.nodes['Principled BSDF'];g=nd_(T,'ShaderNodeNewGeometry');sp_=nd_(T,'ShaderNodeSeparateXYZ');L.new(g.outputs['Position'],sp_.inputs[0]);cb=nd_(T,'ShaderNodeCombineXYZ');L.new(M_(T,'MULTIPLY',sp_.outputs[0],11),cb.inputs[0]);L.new(M_(T,'MULTIPLY',sp_.outputs[1],11),cb.inputs[1]);L.new(M_(T,'ADD',M_(T,'MULTIPLY',sp_.outputs[2],1.6),val(T,'TEK')),cb.inputs[2]);nq=ns(T,1.,4,cb.outputs[0]);L.new(mixc(T,M_(T,'DIVIDE',M_(T,'SUBTRACT',nq,.40),.22,clamp=True),hxl('#3aa8f8'),(.95,.99,1)),b.inputs['Base Color']);b.inputs['Emission Color'].default_value=(.4,.75,1,1);b.inputs['Emission Strength'].default_value=.22
    n1,n2=10,16;WF=mesh_('vodop',np.zeros((len(FL)*(n1+1)*(n2+1),3)),[(k+j*(n1+1)+i,k+j*(n1+1)+i+1,k+(j+1)*(n1+1)+i+1,k+(j+1)*(n1+1)+i) for k in range(0,len(FL)*(n1+1)*(n2+1),(n1+1)*(n2+1)) for j in range(n2) for i in range(n1)],WM);LU=[]
    for p,dr,w,d in FL: n=48;r_=p[0]*7.1;me=bpy.data.meshes.new('lu');me.from_pydata([((1+.12*math.sin(6.2832*i/n*3+r_)+.07*math.sin(6.2832*i/n*5+2*r_))*math.cos(6.2832*i/n)*1.2,(1+.12*math.sin(6.2832*i/n*2+r_))*math.sin(6.2832*i/n)*.8,0) for i in range(n)],[],[tuple(range(n))]);me.materials.append(VOD);o=link('lu',me);o.location=(p[0]+dr[0]*.55,p[1]+dr[1]*.55,.80);LU.append(o)
    LB=bpy.data.meshes.new('lb');LB.from_pydata([((1+.10*math.sin(6.2832*i/60*3)+.06*math.sin(6.2832*i/60*5+1))*math.cos(6.2832*i/60),(1+.10*math.sin(6.2832*i/60*2+1))*math.sin(6.2832*i/60)*.55,0) for i in range(60)],[],[tuple(range(60))]);LB.materials.append(VOD);LBO=link('lb',LB)
    # драккар
    SH=link('ship',None);SH.rotation_mode='QUATERNION';dm=mat('dub',hxl('#8a4a1e'),.55);noise(dm,scale=(1,9,9),sc=2.5,bump=.3,bd=.02);T=dm.node_tree;[T.links.remove(l) for l in list(T.links) if l.to_socket.name=='Base Color'];dt=C2('#5a2c10',.6);V_=[];F_=[];nu,nv=40,16;HW=lambda u:.50*max(0,1-abs(u)**2.6)**.75;KZ=lambda u:.52*abs(u)**3.2;BZ=lambda u:.46+.62*abs(u)**3
    for j in range(nu+1):
        u=j/nu*2-1
        for i in range(nv+1): a=P_I*i/nv;st=.014*((i*1.0)%2);V_.append((1.75*u,-(HW(u)+st)*math.cos(a),mx(BZ(u),KZ(u),math.sin(a)**.75)))
    F_=[(j*(nv+1)+i,j*(nv+1)+i+1,(j+1)*(nv+1)+i+1,(j+1)*(nv+1)+i) for j in range(nu) for i in range(nv)];h=mesh_('korp',V_,F_,dm,True);h.parent=SH;so=h.modifiers.new('s','SOLIDIFY');so.thickness=.05;so.offset=0
    for sg in(-1,1): o=tube([(1.75*u,sg*HW(u),BZ(u)+.02) for u in np.linspace(-1,1,40)],.035,dt);o.parent=SH
    for k in range(5): u=-.6+.3*k;o=box(1.75*u,0,BZ(u)-.10,.16,HW(u)*1.9,.04,dt,.01);o.parent=SH
    sh_c=['#e8203c','#ffc21a','#1c56d8','#ffffff','#18a878'];
    for k in range(7):
        u=-.66+.22*k
        for sg in(-1,1): o=lathe(0,0,0,[(.155,0),(.15,.03),(.05,.05),(.045,.08)],C2(sh_c[k%5],.5),24);o.parent=SH;o.location=(1.75*u,sg*(HW(u)+.045),BZ(u)-.05);o.rotation_euler=(-sg*P_I/2,0,0);o=lathe(0,0,0,[(.052,.045),(.03,.095)],GLD,16);o.parent=SH;o.location=(1.75*u,sg*(HW(u)+.045),BZ(u)-.05);o.rotation_euler=(-sg*P_I/2,0,0)
    for sg in(-1,1): # нос и корма
        o=tube([(sg*(1.70+.30*math.sin(a*1.5)),0,.98+.95*a) for a in np.linspace(0,1,14)],.075,dm);o.parent=SH
        if sg<0: o=tube([(sg*(2.0-.20*math.sin(a)*(1-a/9)),0,1.93+.20*(1-math.cos(a))*(1-a/9)) for a in np.linspace(0,7,30)],.055,dm);o.parent=SH
    dr_=C2('#c8202c',.45)
    for q,sc,o0 in(((2.06,0,2.02),(1.25,.72,.82),.19),((2.28,0,1.99),(1.35,.62,.55),.14)): o=ball(0,0,0,o0,dr_,sc);o.parent=SH;o.location=q
    o=ball(0,0,0,.12,dr_,(1.4,.6,.35));o.parent=SH;o.location=(2.24,0,1.86);o.rotation_euler=(0,.35,0)
    for sg in(-1,1):
        o=ball(0,0,0,.055,C2('#fff6d0',.2));o.parent=SH;o.location=(2.13,sg*.115,2.10);o=ball(0,0,0,.028,C2('#1a1020',.2));o.parent=SH;o.location=(2.16,sg*.155,2.11);o=tube([(1.98,sg*.08,2.13),(1.88,sg*.14,2.28),(1.90,sg*.17,2.42)],.030,GLD);o.parent=SH
        for i in range(4): o=lathe(0,0,0,[(.022,0),(.0,-.07)],C2('#ffffff',.3),6);o.parent=SH;o.location=(2.20+.075*i,sg*.06,1.94)
    o=lathe(0,0,0,[(.055,.2),(.045,2.9)],dt,16);o.parent=SH;ball(0,0,0,.09,GLD).parent=SH;s.collection.objects[-1].location=(0,0,2.95);o=tube([(0,-1.05,2.65),(0,1.05,2.65)],.045,dt);o.parent=SH
    N_=36;PV=np.array([(0,-1+2*i/N_,j/N_) for j in range(N_+1) for i in range(N_+1)]);PAR=mesh_('parus',PV,[(j*(N_+1)+i,j*(N_+1)+i+1,(j+1)*(N_+1)+i+1,(j+1)*(N_+1)+i) for j in range(N_) for i in range(N_)],[C2('#e8203c',.8),C2('#fff6ea',.8)],True,[(i//4)%2 for j in range(N_) for i in range(N_)]);PAR.parent=SH;so=PAR.modifiers.new('s','SOLIDIFY');so.thickness=.02
    # песок от удара
    PES=mat('pes',hxl('#f6b84a'),.9);oc=np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],float);of=[(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)];me=bpy.data.meshes.new('ps');NP=1100;me.from_pydata(np.zeros((NP*6,3)).tolist(),[],[tuple(k*6+v for v in f) for k in range(NP) for f in of]);me.materials.append(PES);PS=link('ps',me);ii=NR.choice(len(P_),NP);PSp=P_[ii]*[1,1,0]+[0,0,.7];cc=PSp[:,:2]-cen;cc/=np.linalg.norm(cc,axis=1)[:,None];PSv=np.c_[cc*NR.uniform(.8,4.2,NP)[:,None]+NR.normal(0,.5,(NP,2)),NR.uniform(1.,6.5,NP)];PSr=NR.uniform(.015,.07,NP)
    PRB=prok(1.,(.8,.3,.3))
    def kadr(t):
        h,rx,ry,rz=Q.plita(t);KRN.location=(*Q.OF,h);KRN.rotation_quaternion=Euler((rx,ry,rz)).to_quaternion();w=t-Q.UD;m=Q.tayan(t)
        for n,x in dict(ZS=Q.sneg(t),RUC=ss(t,.30,.50),TEK=t*7.).items():
            for q in VAL.get(n,()): q.outputs[0].default_value=float(x)
        W=[]
        for (p,dr,wd,d) in FL:
            u=li(t,.42+d,.68+d);g=ss(t,.42+d,.95+d);tn=np.array([-dr[1],dr[0]])
            for j in range(n2+1):
                v=j/n2*u
                for i in range(n1+1): a=i/n1*2-1;q=wd*g*(1+.35*v)*a;ou=.05+.34*v**.6+.03*math.sin(a*5+j+t*17)*v;zz=p[2]+Q.PD+.12-(p[2]+Q.PD+.12-.80)*v**1.7;W.append((p[0]+tn[0]*q+dr[0]*(ou-.12*(1-v)),p[1]+tn[1]*q+dr[1]*(ou-.12*(1-v)),zz if g>.01 else -9))
        upd(WF,W)
        for o,(p,dr,wd,d) in zip(LU,FL): q=.75*ss(t,.62+d,1.7)*(wd/.2)**.5;o.scale=(max(.001,q),max(.001,q),1)
        b=Q.ball(t);q=.95+.45*m;LBO.location=(Q.BP[0],Q.BP[1]-.15,VZ+.085+h);LBO.scale=(max(.001,q*min(1,m*3)),max(.001,q*min(1,m*3)),1)
        z,ro,ry_=Q.ship(t);SH.location=(Q.LP[0],Q.LP[1],.93+z);SH.rotation_quaternion=Euler((ro,ry_,.42)).to_quaternion();SH.scale=(.82,)*3
        Z=PV.copy();bl=.12+.38*math.exp(-max(0,w)*3)*(.6+.4*math.sin(t*23))*(w<.9);Z[:,0]=-bl*np.sin(PV[:,2]*P_I)*(1-PV[:,1]**2*.6)+.05*np.sin(PV[:,1]*7+t*6+PV[:,2]*3)*(1-PV[:,2]);Z[:,2]=1.02+1.60*PV[:,2]+.12*np.abs(PV[:,1])**2*(1-PV[:,2]);upd(PAR,Z)
        if w>0: q=PSp+PSv*w;q[:,2]-=5.2*w*w;s_=PSr*(q[:,2]>.5)*np.clip((1.5-w)/.5,0,1)
        else: q=PSp*0-50;s_=PSr*0
        upd(PS,q[:,None]+oc[None]*s_[:,None,None])
_kA=1
if SCN=='A':
  def kadr(t):
      if SCN=='A':
          h,rx,ry,rz=Q.plita(t);KRN.location=(0,0,h);KRN.rotation_quaternion=Euler((rx,ry,rz)).to_quaternion();yf=Q.moroz(t);w=t-Q.UD;v=t-Q.CH;VE.kadr(t)
          VAL_=dict(YF=yf,YV=yf+.2 if v<0 else 60,YK=yf-1.1+.7 if v<0 else -90,EST=ss(w,0,.12),KOL=max(.01,5.2*(1-math.exp(-max(0,w)*2.6))),KOS=(w>0)*math.exp(-max(0,w)*2.2),VOL=t*.55)
          for n,x in VAL_.items():
              for q in VAL.get(n,()): q.outputs[0].default_value=float(x)
          fz=ss(t,1.15,1.35)
          for i,p in enumerate(PAL): k=dy(w,4,13) if w>0 else -.35*S0(t);b=dy(v,3.5,12) if v>0 else 0;p.gnut(.22*k+.38*b+.02*math.sin(t*5+i)*(1-fz),.06*k,(1. if w<0 else math.exp(-w*4))+.8*abs(b),t)
          g=np.clip((IGP[:,1]-yf)/.9,0,1);g=np.where(g>0,1+.35*np.exp(-g*5)*np.sin(g*16)-np.exp(-g*9),0);upd(IGO,IGV*(IGH*g)[:,None,None]*np.array([.62,.62,1.])+IGP[:,None])
          x=SP0.copy();a=ss(t,.42,1.0);x[:,2]=(x[:,2]-t*2.6)%9;x[:,0]+=.5*np.sin(t*2.2+SP0[:,1])-t*1.2;x[:,0]=(x[:,0]+9)%18-9
          if v>0: d=x-np.array([Q.VP[0]+2,Q.VP[1],2.5]);l=np.linalg.norm(d,axis=1)[:,None]+.3;x=x+d/l*3.6*(1-math.exp(-v*5))*np.exp(-l*.22)
          upd(SF,(x[:,None]+oc[None]*(SPr*(.25+.75*a))[:,None,None]))
          if w>0: q=KMp+KMv*w;q[:,2]-=5.2*w*w;s_=KMr*(q[:,2]>-.05)*np.clip((2.-w)/.7,0,1);upd(KM_,q[:,None]+oc[None]*s_[:,None,None])
          else: upd(KM_,np.zeros((900*6,3))-50)
          tt=np.maximum(0,t+.4-PSd);A_=np.array(Euler((rx,ry,rz)).to_matrix());q=PSp@A_.T+np.array([0,0,h]);zb=q[:,2]+(4.6*(1-np.clip((PSd-.05)/.77,0,1)**1.7)-h)*(w<0)*0;pr=(t*2.3+PSd*9)%1;q=q+PSv*pr[:,None]*.6;q[:,2]-=pr*pr*2.6;q[:,2]=np.where(w>0,q[:,2]-9*li(w,0,.4),q[:,2]);upd(PS,q[:,None]+oc[None]*(PSr*(1-pr*.6)*(w<.3))[:,None,None])
S0=lambda t:math.sin(t*9)
nastr(.62,.5);W_=s.world.node_tree;[W_.links.remove(l) for l in list(W_.links) if l.to_node.name=='Background' and l.to_socket.name=='Color'];W_.nodes['Background'].inputs[0].default_value=(.50,.68,1.,1);W_.nodes['Background'].inputs[1].default_value=.75
s.view_settings.look='AgX - Punchy';s.render.resolution_x,s.render.resolution_y=1080,1920;s.render.image_settings.quality=95;s.cycles.max_bounces=5;s.cycles.transparent_max_bounces=10;s.cycles.use_denoising=True
L_=bpy.data.lights.new('sun','SUN');L_.energy=4.2;L_.color=(1,.88,.70);L_.angle=.03;o=link('sun',L_);o.rotation_euler=(Vector((1.5,1.2,-1.9))).to_track_quat('-Z','Y').to_euler();area((5,-9,7),(0,0,1.5),420,6,(.6,.8,1))
n0=set(s.collection.objects)
for x,c in((-6,(.10,1,.62)),(6,(.25,.75,1))): area((x,9,6),(0,-1,1.5),1.,7,c)
ALR=[o for o in s.collection.objects if o not in n0]
KM=bpy.data.cameras.new('k');KM.sensor_width=36;KM.clip_end=900;CA=link('k',KM);s.camera=CA;CA.rotation_mode='QUATERNION'
def stav(t,fr):
    k=ss(t,1.0,1.7)
    if SCN=='B': k=0
    for i,o in enumerate(ALR): o.data.energy=(1500,1300)[i]*k*(.85+.15*math.sin(t*3+i*2));L_.energy=(4.2-1.5*k) if SCN=='A' else 5.2
    b=Q.ball(t);PRB.location=b['P'];PRB.scale=(b['r']*.96*b['sx'],b['r']*.96,b['r']*.96*b['sy']);C,TT,fl=Q.kam(t);a=Vector(C);CA.location=a;q=(Vector(TT)-a).to_track_quat('-Z','Y')
    if fr==0: stav.q=q
    elif stav.q.dot(q)<0: q=-q
    CA.rotation_quaternion=q;KM.lens=fl;return [PRB,CA]
if __name__=='__main__':
    os.makedirs(AK[2],exist_ok=True);A__,B__=int(AR_[5]),int(AR_[6]);STEP=int(AR_[7]) if len(AR_)>7 else 1
    for f in range(A__,B__,STEP):
        p='%s/%05d'%(AK[2],f+100)
        if os.path.exists(p+'.npz'): continue
        t=f/60;tt=time.time();kadr(t);snyat(p,stav,t-.0025,t+.0025,None);print(f,round(time.time()-tt,1),flush=True)
