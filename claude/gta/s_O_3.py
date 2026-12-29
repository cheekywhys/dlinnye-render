der=noise(mat('dr',r=.4,coat=.4),scale=(1,1,6),sc=2.5,c0=(.14,.05,.02),c1=(.36,.16,.07),bump=.1);zl=noise(mat('zl',r=.6),sc=1,c0=(.05,.16,.15),c1=(.09,.25,.22));kp=noise(mat('kpo',r=.8),sc=6,c0=(.13,.05,.05),c1=(.40,.15,.12),bump=.4,bd=.02)
def ulitsa():
    box(0,-6,-.05,160,26,.1,road,0);box(0,8.6,.06,160,5.6,.24,walk,.03);box(0,5.75,.08,160,.24,.28,kerb,.03);[box(-36+k*6,-2.2,.012,3,.18,.02,line,0) for k in range(13)]
ulitsa()
def ryad():
    for y0,w,d,h,st in((-48,13,9,13.5,2),(-34,12,9,17,0),(-21,11.5,10,10.5,3),(9.5,13,9,16,1),(23.3,12,9,12,4),(36,14,10,20,5)): build(1,y0,w,d,h,st)
nw,_=novye(ryad);e=link('os',None)
for o in nw:
    if o.parent is None: o.parent=e
e.rotation_euler=(0,0,RX);e.location=(0,.2,0)
for x in(-11,-19,11,20,29): palm(x,7.6,7.4,int(x)+50)
def celyj():                                                          # фасад оружейного с выбитыми витринами
    box(0,11.3,5.0,18,.5,2.6,kp,.03);[box(x,11.3,1.9,w,.5,3.9,kp,.03) for x,w in((-8.4,1.2),(-1.25,.6),(1.25,.6),(8.4,1.2))];[box(sg*4.6,11.3,.45,6.4,.5,.9,kp,.03) for sg in(-1,1)]
    box(0,14.6,-.02,18,6.6,.3,mat('pol2',(.35,.18,.14),.5),0);box(0,18,3,18,.3,6.4,zl,0);[box(sg*9,14.6,3,.3,6.6,6.4,zl,0) for sg in(-1,1)]
    box(0,10.95,5.15,9.6,.2,1.25,dark,.05);txt('GUNS & BISCUITS',(0,10.8,5.15),(RX,0,0),1.0,NEON['pink'],.05);[box(0,10.86,5.15+q,9.8,.08,.08,NEON['cy'],0) for q in(-.66,.66)]
    area((0,14.5,5.5),(0,14,0),700,5,(1,.75,.5))
def ruina():
    r=random.Random(4);kirpstena(11.3,-9,9,4.2,kp,lambda x,z:z>1.0+2.6*(abs(x)/9)**1.6+.45*math.sin(x*3.1)+.3*math.sin(x*7.7));box(0,14.6,-.02,18,6.6,.3,sz,0);kirpstena(18,-9,9,5.2,kp,lambda x,z:z>2.6+1.0*math.sin(x*1.3)+.6*math.sin(x*4.1))
    for i in range(110): a=r.uniform(-8.6,8.6);b=r.uniform(10.2,17.4);w=r.uniform(.2,1.);box(a,b,.15+w*.2+r.uniform(0,.5)*max(0,1-abs(a)/8),w,w*r.uniform(.3,1),w*.4,r.choice((kp,kp,sz,der,zl)),.02,(r.uniform(-.6,.6),r.uniform(-.6,.6),r.uniform(0,3)))
    q=novye(lambda:(box(0,0,0,9.6,.2,1.25,dark,.05),txt('GUNS & BISCUITS',(0,-.15,0),(RX,0,0),1.0,mat('pog',(.35,.08,.20),.5),.05)))[0];e=link('v',None)
    for o in q: o.parent=e
    e.location=(2.6,9.9,1.0);e.rotation_euler=(-.25,.32,.10)
sz=mat('sazh',(.012,.009,.010),.95);koll('s0',celyj);koll('s1',ruina);akt('s0','s0');akt('s1','s1');HC=jip()
gl_=mat('osk',(.75,.90,.97),.04,.1,coat=1.,em=(.7,.85,1),es=.15)
oblomki(T.BO,(0,11.,2.6),120,(0,-11,6.5,5.),(kp,kp,der,zl,sz),(.15,.6),(6.5,.4,2.4),.6,.05);oblomki(T.BO,(0,11.,2.4),70,(0,-13,5.,4.),(gl_,),(.10,.35),(6.,.2,1.6),.08,.03,sd=8)
# оружие и печенье разлетаются по улице
r=random.Random(9);L=[];pe=noise(mat('pech',(.72,.42,.16),.7),sc=20,c0=(.45,.22,.07),c1=(.85,.55,.24))
for i in range(60): o=lathe(0,0,0,[(.17,0),(.18,.03),(.15,.07)],pe,20);o.rotation_mode='QUATERNION';L.append((o,[r.uniform(-1,1) for _ in range(8)]))
OBL.append((T.BO+.03,(0,11,2.2),(0,-11,6.5,5.),(5.,.4,1.4),.04,L));L=[]
for i,k in enumerate(('avtomat','bazuka','pistol','raketa','avtomat','bazuka','pistol','raketa','avtomat','pistol','bazuka','minigan')*2):
    q=novye(_NS['oruzh'],k)[0];bpy.context.view_layer.update();e=link('or',None);e.rotation_mode='QUATERNION';e.location=(0,0,1)
    for o in q:
        if o.parent is None: o.parent=e;o.matrix_parent_inverse=Matrix.Translation((0,0,-1))
    L.append((e,[r.uniform(-1,1) for _ in range(8)]))
OBL.append((T.BO+.05,(0,11,2.8),(0,-10,7.5,4.5),(5.5,.4,1.6),.14,L))
ZG=[tochka(0,(1,.42,.10),.5) for _ in range(3)];[setattr(q,'location',(x,12.5,1.8)) for q,x in zip(ZG,(-5,.5,5.5))]
SOST=lambda t,f:[setattr(q.data,'energy',(900+300*math.sin(t*19+i*2))*T.ss(t,T.BO+.3,T.BO+.9)) for i,q in enumerate(ZG)]
EKSP=(.60,.65)

exec(open(GDR+'zad.py').read());[dom(-154+i*14,32+(i%2)*5,11.5,10,(23,30,19,34,26)[i%5],i*5+1) for i in range(23)];[dom(sg*(78+i*15),17,13,11,(16,24,13,20,28)[i],i*3+sg+2) for sg in(-1,1) for i in range(5)]
