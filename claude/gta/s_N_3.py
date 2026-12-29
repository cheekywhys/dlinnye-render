Q9=[(sg,y0,w,d,h,st) for sg,y0,w,d,h,st in Q1];
def kv(P,pk):
    random.seed(int(pk*10)+4)
    for sg,y0,w,d,h,st in P: build(sg,y0,w,d,h,st,12.5 if sg>0 else 11.)
    for sg in(-1,1): box(sg*14.7,24,.05,14.6,55,.2,walk,0);box(sg*7.35,24,.08,.22,55,.18,kerb,0)
    for i in range(5): palm(-8.6,4+i*10,7.2+1.3*(i%3),i*2+int(pk)*3)
    for i in range(2): lamp(-7.9,16+i*24,-1)
    ogni(pk)
koll('n1',kv,Q1,0);koll('n2',kv,Q2,1)
for k in range(-2,4): c=ekz('n%d'%(k%2+1));c.location=(0,-48*k-48,0)
box(0,-50,-.1,14.7,420,.2,road,0)
for i in range(40): box(-2.3,60-i*6,.012,.16,3.6,.012,line,0);box(2.3,60-i*6,.012,.16,3.6,.012,line,0)
def sil(x,z): X,Z=x,z-1.75;return (X/.50)**2+(Z/.50)**2<1. or abs(X)<.40 and 0<Z<.72 or abs(abs(X)-.62)<.16 and abs(Z-.18)<.16
CK=((.42,.13,.08),(.16,.20,.38),(.50,.36,.20))
mor=mat('mort',(.10,.08,.09),.9)
def stena2(y,x0,x1,zt,M,dy=None):
    kirpstena(y,x0,x1,zt,M,dy);z=0;j=0
    while z<zt:
        u=x0-(j%2)*.22
        while u<x1:
            if not(dy and dy(u+.21,z+.09)): box(u+.21,y,z+.09,.48,.10,.21,mor,0)
            u+=.46
        z+=.2;j+=1
for i in range(3):
    M=noise(mat('kw%d'%i,r=.8),sc=6,c0=tuple(v*.35 for v in CK[i]),c1=CK[i],bump=.4,bd=.02)
    koll('w%d'%i,stena2,0,-2.1,2.3,3.4,M);akt('w%d'%i,'w%d'%i);koll('d%d'%i,stena2,0,-2.1,2.3,3.4,M,sil);akt('d%d'%i,'d%d'%i)
    oblomki(T.UD[i],(T.XB,T.W_[i]-.1,1.75),40,(0,-9,3.,2.6),(M,),(.18,.38),(.5,.1,.6),.6,.18,sd=i)
lamp(T.XB+.0,T.LY,1);tube([(T.XB,T.LY,0),(T.XB,T.LY,5.6)],.13,dark)
for i,c in enumerate(((.05,.35,.75),(.85,.65,.10),(.62,.12,.55))): koll('t%d'%i,parked,0,0,c,1);akt('v%d'%i,'t%d'%i)
EKSP=(.62,.7)

exec(open(GDR+'zad.py').read());gorod_vglub(range(-3,6),(-1,1),None,48)
