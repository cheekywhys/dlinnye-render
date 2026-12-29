koll('w0',lambda:kirpstena(14,-19,19,5.2,noise(mat('bw0',r=.8),sc=6,c0=(.13,.05,.07),c1=(.38,.15,.15),bump=.4,bd=.02)));akt('w0','w0')
was=set(s.collection.objects);mesto_iz('dvor','dvor2');mir_=[o for o in s.collection.objects if o not in was]
# пробитая стена — отдельно, чтобы стояла целой до удара
W1=[o for o in mir_ if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('bwd') and abs(o.location.y-14)<.05]
c=bpy.data.collections.new('w1');KOL['w1']=c
for o in W1: s.collection.objects.unlink(o);c.objects.link(o)
akt('w1','w1')
VOD=[o for o in mir_ if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('dv') and not o.data.materials[0].name.startswith('dvb')]
DIV_=[o for o in mir_ if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('div')]
c=bpy.data.collections.new('div');KOL['div']=c
for o in DIV_: s.collection.objects.unlink(o);o.location.x+=7.6;o.location.y-=11.6;c.objects.link(o)
akt('div','div');bpy.context.view_layer.update()
koll('bochka',_NS['bochka']);[akt('b%d'%i,'bochka') for i in range(len(T.BO))];koll('jeep',_NS['jeep']);akt('j1','jeep');koll('jeepb',dzhip);akt('j2','jeepb')
HC=avto(1);dn_=mat('dno',(.05,.18,.22),.5);box(9.2,4.6,.085,7.4,6.4,.03,dn_,0) if 0 else None
sg_=mat('sazh',(.008,.006,.007),.95);SZ=[]                             # чёрные пятна гари
r=random.Random(3)
for i,(x,y,t0) in enumerate(T.BO):
    m=26;R=r.uniform(1.2,2.);v=[(0,0,0)]+[(R*(1+.28*r.uniform(-1,1))*math.cos(a*6.2832/m),R*(1+.28*r.uniform(-1,1))*math.sin(a*6.2832/m),0) for a in range(m)];me=bpy.data.meshes.new('sz');me.from_pydata(v,[],[(0,i_+1,(i_+1)%m+1) for i_ in range(m)]);me.materials.append(sg_);o=link('sz',me);o.location=(x,min(y,12.6),.012+.0015*i);SZ.append((t0,o))
bw1=[m for m in bpy.data.materials if m.name.startswith('bwd')][0];kd_=bpy.data.materials['div'];rd=bpy.data.materials['bk']
oblomki(.04,(0,14,1.5),110,(0,-9,4.2,3.6),(bw1,),(.18,.42),(2.4,.2,1.6),.6,.05)
for i,(x,y,t0) in enumerate(T.BO): oblomki(t0,(x,y,.7),12,(0,-1,8.,5.),(rd,rd,dark),(.10,.38),(.3,.3,.4),.3,.04,sd=i)
oblomki(22.1,(-6,13.8,2.),70,(0,-8,5.,5.),(bw1,),(.18,.4),(4,.2,1.6),.6,.05,sd=40);oblomki(T.DIV,(-7.6,11.6,.8),24,(0,-3,8.,5.),(kd_,kd_,dark),(.15,.6),(1.4,.4,.4),.5,.05,sd=41);oblomki(T.JB,(*T.JP[:2],1.),30,(0,-3,8.,6.),(dark,bpy.data.materials['jl'],steel),(.15,.6),(1,1,.5),.3,.05,sd=42)
# дырки в машине уже есть; дырки в стене сзади
dk_=mat('dyr2',(.004,.003,.004),.95);HO=[]
for i in range(60):
    t0=T.mx(8.8,20,(i+r.random())/60);x=r.choice((-1,1))*r.uniform(3.2,12);z=r.uniform(.5,4.6);R=r.uniform(.05,.10);m=10;v=[(0,0,0)]+[(R*(1+.3*r.uniform(-1,1))*math.cos(a*.6283),0,R*(1+.3*r.uniform(-1,1))*math.sin(a*.6283)) for a in range(m)];me=bpy.data.meshes.new('h');me.from_pydata(v,[],[(0,i_+1,(i_+1)%m+1) for i_ in range(m)]);me.materials.append(dk_);o=link('h',me);o.location=(x,13.89,z);HO.append((t0,o))
json_=__import__('json');json_.dump([(t0,tuple(o.location)) for t0,o in HO],open(GDR+'k_dyr.json','w'))
def SOST(t,f):
    for t0,o in SZ+HO: o.hide_render=t<t0
    for o in VOD: o.hide_render=t>=T.BAS+.1
EKSP=(.42,.6)
