ulica('centr',-1,5);HC=avto(1);kop('kd');koll('ponch',_NS['ponch']);akt('ponch','ponch')
for i,c in enumerate(((.05,.35,.75),(.85,.65,.10),(.62,.12,.55),(.10,.55,.40),(.9,.88,.85),(.95,.35,.05))): koll('t%d'%i,parked,0,0,c,1)
akt('p0','t5');[akt('v%d'%i,'t%d'%i) for i in range(3)];[akt('q%d'%i,'t%d'%(i+2)) for i in range(3)]
gl_=bpy.data.materials['gl'];te_=bpy.data.materials['te'];cc=[mat('dq%d'%i,c,.25,coat=.8) for i,c in enumerate(((1,.20,.48),(.40,.16,.06),(1,.75,.20),(.35,.75,1)))]
r=random.Random(6);L=[]
for i in range(70):
    M=cc[i%4];o=lathe(0,0,0,[(.10,-.07),(.22,-.07),(.27,0),(.22,.07),(.10,.07),(.08,0),(.10,-.07)],M,24,cap=False);o.rotation_mode='QUATERNION';o.scale=(1.35,)*3;L.append((o,[r.uniform(-1,1) for _ in range(8)]))
x,y,z=T.ponP(T.BAM);OBL.append((T.BAM,(x,y,2.0),(0,-11,6.5,4.5),(.8,1.6,1.6),.12,L));oblomki(T.BAM,(x,y,2.),30,(0,-11,6.5,4.),(gl_,te_,te_),(.3,.9),(.8,1.5,1.5),.6,.1)
