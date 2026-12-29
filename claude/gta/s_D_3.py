koll('pon',mesto_iz,'pon');koll('pond',mesto_iz,'pon','pon_d');akt('s0','pon');akt('s1','pond')
koll('ponch',_NS['ponch']);akt('ponch','ponch')
c=KOL['pon']                                                          # пончик на крыше теперь отдельный: в готовом доме его прячем
for o in list(c.objects):
    if o.type=='MESH' and len(o.data.vertices): 
        z=[(o.matrix_basis@v.co).z for v in o.data.vertices]
        if min(z)>5.56: c.objects.unlink(o)
def ryad():
    for y0,w,d,h,st in((-46,13,9,13.5,2),(-32,12,9,17,0),(-19.6,11,10,10.5,3),(8.8,13,9,16,1),(22.6,12,9,12,4),(35.5,14,10,20,5),(50,12,10,14,2)): build(1,y0,w,d,h,st)
nw,_=novye(ryad);e=link('os',None)
for o in nw:
    if o.parent is None: o.parent=e
e.rotation_euler=(0,0,RX);e.location=(0,.2,0)
for x in(-12,-20,12,20,28,37): palm(x,7.6,7.4,int(x)+50)
box(0,-6,-.12,160,26,.1,road,0);box(0,8.6,.02,160,5.6,.24,walk,.0);box(0,5.75,.05,160,.24,.28,kerb,.0)
HC=avto(1);gl_=mat('osk',(.75,.90,.97),.04,.1,coat=1.,em=(.7,.85,1),es=.15);wt_=bpy.data.materials['pw'];dn=[bpy.data.materials['dn%d'%i] for i in range(4)]
oblomki(T.BO+.18,(0,10.9,2.2),120,(0,-11,3.6,3.5),(gl_,gl_,gl_,wt_),(.10,.45),(4.6,.1,1.8),.08,.02)
OB2=[]
def bub(i):
    cl=i%4;return lathe(0,0,0,[(.10,-.07),(.22,-.07),(.27,0),(.22,.07),(.10,.07),(.08,0),(.10,-.07)],dn[cl],24,cap=False)
r=random.Random(4);L=[]
for i in range(46): o=bub(i);o.rotation_mode='QUATERNION';o.scale=(1.25,)*3;L.append((o,[r.uniform(-1,1) for _ in range(8)]))
OBL.append((T.BO+.2,(0,11.5,2.4),(0,-10,5.2,3.2),(4.,.3,1.2),.10,L))

exec(open(GDR+'zad.py').read());[dom(-154+i*14,32+(i%2)*5,11.5,10,(23,30,19,34,26)[i%5],i*5+1) for i in range(23)];[dom(sg*(78+i*15),17,13,11,(16,24,13,20,28)[i],i*3+sg+2) for sg in(-1,1) for i in range(5)]
