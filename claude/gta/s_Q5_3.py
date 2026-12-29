exec(open(GDR+'dvig3.py').read())
FM=[bpy.data.materials['fp%d'%i] for i in range(10)];LU=[prozh(1400,c,34,.5,.1) for c in((1,.1,.45),(.1,.6,1),(.6,.2,1),(.2,1,.5))]
oblomki(T.T1,(-8.2,5,1.6),60,(8,0,4,4.),[bpy.data.materials['kw'],dark],(.15,.5),(.3,1.2,1.5),.5,.08,sd=4)
oblomki(T.T3+.8,(0,7.6,.8),70,(0,0,5,7.),[bpy.data.materials['mb'],steel],(.06,.2),(.6,.6,.5),.4,.08,sd=9)
def SOST(t,f):
    b=t/T.BT;q=int(b);u=b-q
    for i,m in enumerate(FM): on_=((i//2+q)%5) in(0,2) ;m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=(2.2*math.exp(-u*1.5) if on_ else .28)*(1 if i%2==0 else .6)*(1 if t<T.T4 else .6)
def DOP(t,fr,out):
    for i,l in enumerate(LU): a=Vector(((-1)**i*(3+i%2*2.5),2+i*2.6,7.8));b=Vector((3.4*math.sin(t*1.3+i*1.7),5+2.6*math.cos(t*1.1+i*2.1),0));l.location=a;l.rotation_euler=(b-a).to_track_quat('-Z','Y').to_euler();out.append(l)
EKSP=(.45,.12)
