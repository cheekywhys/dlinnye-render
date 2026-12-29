R_=random.Random(12);ph=mat('ph',(.62,.12,.16),.4,.3);asf=noise(mat('as',r=.30),sc=1.5,c0=(.03,.028,.045),c1=(.08,.07,.10),bump=.08);bet=noise(mat('bet',r=.8),sc=1.4,c0=(.16,.12,.16),c1=(.30,.22,.28),bump=.2)
vod=voda('mv',(.03,.02,.08),(.16,.06,.18),.05,.5);box(0,-T.YG/2,-6.95,4000,T.YG+10,.3,vod,0)
def krylo():                                                          # крыло моста: петля в 0, тянется в −Y, лежит по z=0
    L=T.LP;box(0,-L/2,-.18,14.6,L,.36,asf,.0)
    for sg in(-1,1):
        box(sg*7.3,-L/2,.30,.30,L,1.0,ph,.04);box(sg*7.3,-L/2,1.35,.16,L,.12,ph,.02);[box(sg*7.3,-j*2.2-.4,.95,.14,.14,.9,ph,.02) for j in range(int(L/2.2)+1)];box(sg*5.6,-L/2,-.75,.5,L,.9,ph,.05);box(sg*6.9,-L/2,.012,.14,L,.012,wl,0)
    for j in range(5): box(-2.3,-2-j*4.4,.012,.16,2.4,.012,line,0);box(2.3,-2-j*4.4,.012,.16,2.4,.012,line,0)
    for j in range(5): box(0,-2-j*4.6,-.6,11,.3,.6,ph,.03)
    for i in range(9): box(-6.4+i*1.6,-L+.02,-.18,.8,.10,.38,mat('zh',(.95,.75,.05),.5) if i%2 else dark,0)
    [box(sg*7.3,-L+.3,1.7,.3,.3,.4,E('krog',(1,.05,.05),9),.05) for sg in(-1,1)]
koll('kr',krylo);a=ekz('kr');a.rotation_euler=(-T.A_,0,0);b=ekz('kr');b.rotation_euler=(-T.A_,0,math.pi);b.location=(0,-T.YG,0)
def bereg():                                                          # берег: дорога от петли в +Y, набережная стеной, дома
    box(0,35,-.1,14.7,70,.2,road,0);box(0,35,-3.6,320,70,6.8,bet,0)
    for sg in(-1,1):
        box(sg*26,35,.05,37,70,.2,walk,0);box(sg*7.35,35,.08,.22,70,.18,kerb,0);box(sg*26,.2,.7,37,.4,1.1,bet,.05);[box(sg*(9+i*3.5),.2,1.4,.3,.3,.3,E('fnb',(1,.75,.42),6),.06) for i in range(9)]
        X=sg*9.0
        box(X,0,5.,1.8,2.2,13,ph,.1);box(X,0,12,2.6,3.0,1.0,ph,.1);box(X,0,13.2,1.6,1.8,1.6,ph,.1);[box(X,-1.12,3+j*2.6,.9,.06,.35,E('okb',(1,.7,.35),3),0) for j in range(4)];ball(X,0,14.6,.35,E('kl',(1,.05,.05),12))
        for i in range(3): palm(sg*12.5,6+i*11,7.6,i*2+(sg>0));lamp(sg*8.2,12+i*18,sg) if i<2 else None
    box(0,0,11.6,18,1.0,1.0,ph,.08);box(0,0,9.9,18,.7,.6,ph,.06)
    for p in Q1+[(1,49,14,9,14,2),(-1,49,14,9,18,0)]: build(p[0],p[1]+13,*p[2:],15.)
    for i in range(6): box(-2.3,6+i*8,.012,.16,3.6,.012,line,0);box(2.3,6+i*8,.012,.16,3.6,.012,line,0)
    for sg in(-1,1): tube([(sg*7.7,2.6,0),(sg*7.7,2.6,1.3)],.12,ph)
    for yy,sg,c in((8,1,(1,.2,.55)),(20,-1,(.15,.7,1)),(32,1,(.6,.25,1))): area((sg*8.8,yy,3.0),(0,yy,0),300,4,c)
    area((0,-4,10),(0,-14,3),900,7,(1,.55,.5))
    for k in range(-14,15):
        if abs(k)<4: continue
        h=R_.uniform(7,30);x=k*9+R_.uniform(-2,2);w=R_.uniform(5,7.5);yy=20+R_.uniform(0,30);box(x,yy,h/2,w,8,h,WALLS[k%6],0);quads([[(x-w/2+.5+j*1.3,yy-4.05,2+i*2.1),(x-w/2+1.4+j*1.3,yy-4.05,2+i*2.1),(x-w/2+1.4+j*1.3,yy-4.05,3.4+i*2.1),(x-w/2+.5+j*1.3,yy-4.05,3.4+i*2.1)] for i in range(int((h-3)/2.1)) for j in range(int((w-1)/1.3))],WM[k%2])
koll('ber',bereg);c=ekz('ber');d=ekz('ber');d.location=(0,-T.YG,0);d.rotation_euler=(0,0,math.pi)
HC=avto(1);[kop('k%d'%i) for i in range(3)];EKSP=(.65,.75)

exec(open(GDR+'zad.py').read());[koll('ce%d'%i,kv_centr,P,pk) for i,(P,pk) in enumerate(((Q1,0),(Q2,1),(Q3,2)))]
def za_mostom():                                                      # улица позади берега: погоня приехала из города
    box(0,190,-.1,14.7,240,.2,road,0);[box(sg*2.3,76+i*8,.012,.16,3.6,.012,line,0) for sg in(-1,1) for i in range(28)]
    for i in range(6):
        for sg in(-1,1): dom(sg*(31+(i%2)*3),84+i*28,11,20,(24,31,20,28,22,30)[(i+(sg>0)*2)%6],i*5+sg+3)
koll('zm',za_mostom);ekz('zm')
for i in range(4): c=ekz('ce%d'%(i%3));c.location=(0,72+i*55,0)
