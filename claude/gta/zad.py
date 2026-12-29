# zad.py — город вглубь: задние дома, концы поперечных улиц, море с яхтами. Нужны box, quads, WALLS, WM, NEON, koll, ekz, E
def dom(x,y,w,d,h,st,ry=random.Random(3)):                            # дальний дом: окна со всех сторон, карниз, надстройка
    W_=WALLS[st%6];box(x,y,h/2,w,d,h,W_,0);Q=[];nz_=int((h-2.5)/2.7)
    for ax,L in((0,w),(1,d)):
        n=max(1,int((L-.8)/2.1));o=(d if ax==0 else w)/2+.03
        for i in range(nz_):
            for j in range(n):
                q=(j-(n-1)/2)*2.1;z=2.+i*2.7
                for s in(-1,1): Q.append([(x+q+a,y+s*o,zz) if ax==0 else (x+s*o,y+q+a,zz) for a,zz in((-.6,z),(.6,z),(.6,z+1.6),(-.6,z+1.6))])
    quads(Q,WM[st%2]);box(x,y,h+.15,w+.5,d+.5,.35,kerb,0);box(x+w*.15,y-d*.1,h+1.2,w*.4,d*.4,2.2,dark,0)
    if st%3==0: tube([(x,y,h+2),(x,y,h+6.5)],.09,dark);box(x,y,h+6.6,.3,.3,.3,E('kk_z',(1,.05,.05),10),0)
    if st%3==1: [box(x,y+s*(d/2+.28),h-.25,w+.5,.10,.16,list(NEON.values())[st%6],0) for s in(-1,1)]
def zadnie(v):                                                        # глубина квартала: x 27…76, y 23…47 от перекрёстка
    r=random.Random(40+v)
    for i in range(4):
        for j in range(2): dom(32+i*13+r.uniform(-.6,.6),29.5+j*12.5,r.uniform(9.5,11.5),r.uniform(9,10.5),r.uniform(17,27)+(7 if i in(1,3) else 0)-(4 if j else 0),r.randrange(12))
def konec(v):                                                         # дом поперёк в конце поперечной улицы
    dom(0,0,13,30,26+v*4,v*3+1);dom(3,-24,14,15,18,v+2);dom(3,24,14,15,21,v+5)
def gorod_vglub(ks,sides,bok,shag=70):                                # ks — номера кварталов; bok(k,sg) — имя боковой улицы
    for v in range(3): koll('zd%d'%v,zadnie,v);koll('kn%d'%v,konec,v)
    for k in ks:
        for sg in sides:
            e=ekz('zd%d'%((k+(sg>0))%3));e.location=(0,-shag*k,0) if sg>0 else (0,-shag*k+70,0);e.rotation_euler=(0,0,0 if sg>0 else math.pi)
            if bok is None: continue
            n=bok(k,sg);y=-shag*k
            for X in(22,77):
                if X==22 and n[1]: continue
                c=ekz(n[0]);c.location=(sg*X,y,0);c.rotation_euler=(0,0,-RX if sg>0 else RX)
            c=ekz('kn%d'%(k%3));c.location=(sg*139,y,0)
RX=math.pi/2
def yahta(x,y,s,a):
    e=link('ya',None);bel=mat('yb',(.92,.90,.90),.3)
    n0=set(bpy.data.objects);O=[(-.75,4),(-1.15,2),(-1.2,-1),(-.7,-3.4),(0,-5.2),(.7,-3.4),(1.2,-1),(1.15,2),(.75,4)];m=len(O);me=bpy.data.meshes.new('kr');me.from_pydata([(x_,y_,.95+.35*max(0,-y_)/5) for x_,y_ in O]+[(x_*.6,y_*.86,-.6) for x_,y_ in O],[],[tuple(range(m))]+[(i,(i+1)%m,m+(i+1)%m,m+i) for i in range(m)]);me.materials.append(bel);link('kr',me);box(0,1.2,1.35,1.3,2.6,.7,bel,.15);box(0,1.2,1.42,1.34,2.0,.28,dark,.02);tube([(0,-1,.6),(0,-1,10.5)],.07,bel)
    pr=mat('par',(1,.80,.70),.8,em=(1,.72,.62),es=.6);quads([[(0,-1.2,1.6),(0,-1.2,10.2),(0,-1.25,10.2),(0,-4.6,1.8)],[(0,-.8,9.6),(0,-.8,1.6),(0,3.4,1.5),(0,-.75,9.6)]],pr)
    for q in set(bpy.data.objects)-n0: q.parent=e
    e.location=(x,y,-.8);e.rotation_euler=(0,0,a);e.scale=(s,)*3
def more_(ym,le):                                                     # открытое море до горизонта, солнце садится, яхты
    sea=voda('more',(.02,.03,.12),(.18,.07,.22),.05,.6);box(937,ym,-.95,1800,5000,.3,sea,0)
    me=bpy.data.meshes.new('so');R=62;V=[(0,R*math.cos(a*math.pi/32),R*math.sin(a*math.pi/32)) for a in range(64)];me.from_pydata(V,[],[tuple(range(64))]);me.materials.append(E('soln',(1,.40,.09),1.5));o=link('so',me);o.location=(880,ym-120,3)
    r=random.Random(8);[yahta(r.uniform(70,230),ym-le/2+i*le/11,r.uniform(1.,1.7),r.uniform(-.7,.7)) for i in range(12)]
