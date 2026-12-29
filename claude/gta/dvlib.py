# dvlib.py — город, машина героев и всё подвижное для 3D-сцен. Подключать после kino3d.py
rn=random.Random(5);RX=math.pi/2
_m=open(GDR+'mesta.py').read();exec(_m[_m.index('def plit('):_m.index("if Q=='moyka':")]);exec(_m[_m.index('def voda('):_m.index('def nebo2(')])
_m2=open(GDR+'mesta2.py').read();exec(_m2[_m2.index('def kirpstena('):_m2.index("if Q in('bank','bank_d'):")].replace('rn=random.Random(3)',''))
def mesto_iz(q,Qn=None):                                              # готовое место из mesta2 без камеры и съёмки
    a=_m2.index("if Q in('%s'"%q);b=_m2.find("\nif Q in(",a+5);b=len(_m2) if b<0 else b;src=_m2[a:b];src=re_.sub(r"cam\(\(.*?\),\(.*?\),\d+\);shot\([^\n]*\)","pass",src);g=globals();g['Q']=Qn or q;exec(src,g)
import re as re_
Q1=[p for p in PLAN if p[1]<47];Q2=[(sg,y0-48,w,d,h,st) for sg,y0,w,d,h,st in PLAN if y0>=48];Q3=[(1,0,20,10,8,1),(1,20.8,13,9,24,3),(1,34.6,13,9,11,2),(-1,0,15,10,20,3),(-1,15.8,12,9,8,5),(-1,28.6,19,10,14,1)]
def ogni(pk,ST=(-1,1)):
    for yy,sg,c in((8,1,(1,.2,.55)),(20,-1,(.15,.7,1)),(32,1,(.6,.25,1)),(42,-1,(1,.45,.15))): area((sg*8.8,yy,3.0),(0,yy,0),300,4,c)
def kv_centr(P,pk):
    random.seed(len(P)+int(pk*10))
    for p in P: build(*p)
    for sg in(-1,1):
        box(sg*14.7,24,.05,14.6,55,.2,walk,0);box(sg*7.35,24,.08,.22,55,.18,kerb,0)
        for i in range(5): palm(sg*8.6,4+i*10+(4 if sg<0 else 0),7.2+1.3*((i*7+sg+int(pk))%3),i*2+(sg>0)+int(pk)*3)
        for i in range(2): lamp(sg*7.9,10+i*24+(6 if sg<0 else 0),sg)
        for i in range(3): box(sg*9.2,7+i*15+pk*3,.55,.5,.5,.9,mat('urna',(.05,.16,.14),.5,.3),.05)
    for y,c in((9,(.05,.35,.75)),(22+pk*4,(.85,.65,.10)),(38,(.10,.55,.40))): parked(6.15,y,c,1)
    ogni(pk)
def zont(x,y,c):                                                      # пляжный зонт с лежаком
    tube([(x,y,0),(x,y,2.1)],.03,white)
    for a in range(10): A=a*.6283;quads([[(x,y,2.45),(x+1.2*math.cos(A),y+1.2*math.sin(A),2.0),(x+1.2*math.cos(A+.6283),y+1.2*math.sin(A+.6283),2.0),(x,y,2.45)]],mat('zn%d%s'%(a%2,c),(NEcol[c] if a%2 else (.95,.93,.9)),.6,em=(NEcol[c] if a%2 else (.95,.93,.9)),es=.10))
    box(x+.9,y+.2,.38,.62,1.9,.08,mat('lej'+c,NEcol[c],.6),.02,(.12,0,0));[box(x+.9+q,y+w,.18,.05,.05,.36,white,0) for q in(-.25,.25) for w in(-.7,.8)]
NEcol=dict(pink=(1,.15,.45),cy=(.05,.65,.95),ye=(1,.70,.08),gr=(.12,.75,.35))
def kv_nab(P,pk):                                                     # набережная: дома слева (x<0), справа променад, перила, пляж
    random.seed(7+int(pk))
    for p in P:
        if p[0]<0: build(*p)
    box(-14.7,24,.05,14.6,55,.2,walk,0);pr=plitka('prm',(.62,.40,.44),(.44,.28,.40),.8,'xy',.25);box(12.3,24,.06,9.8,70,.22,pr,0)
    for sg in(-1,1): box(sg*7.35,24,.08,.22,70 if sg>0 else 55,.18,kerb,0)
    for i in range(6): palm(8.7,-6+i*11.7,7.4+1.2*((i*5+int(pk))%3),i*3+int(pk))
    for i in range(4): palm(-8.6,6+i*12,7+1.3*(i%3),i*2+1)
    for i in range(3): lamp(8.0,-2+i*23.3,1);lamp(-7.9,6+i*22,-1) if i<2 else None
    for i in range(24): box(17.05,-10+i*2.95,.65,.09,.09,1.0,white,.01)
    for z in(.62,1.12): box(17.05,24,z,.07,70,.07,white,.01)
    [box(17.05,24+q*11.7,1.24,.22,.22,.22,E('fnr',(1,.75,.42),6),.06) for q in(-2,-1,0,1,2)]
    for i in range(3): box(15.8,2+i*16,.55,.7,2.2,.09,mat('lav',(.10,.42,.45),.5),.02);[box(15.8,2+i*16+q,.33,.6,.1,.42,dark,.01) for q in(-.9,.9)]
    sand=noise(mat('pes',r=.9),sc=2,c0=(.55,.36,.26),c1=(.80,.56,.40),bump=.3);box(27,24,-.75,20,70,1.2,sand,0)
    for i,c in enumerate(('pink','cy','ye','gr','pink','cy')): zz=[o for o in ()];nw,_=novye(zont,20.5+(i%2)*4,-6+i*10,c);[setattr(o,'location',(o.location.x,o.location.y,o.location.z-.15)) for o in nw]
    for y,c in((9,(.05,.35,.75)),(30+pk*4,(.85,.65,.10))): parked(-6.15,y,c,-1)
    for yy,sg,c in((8,-1,(.15,.7,1)),(30,-1,(1,.45,.15)),(20,1,(1,.55,.45))): area((sg*8.8,yy,3.0),(0,yy,0),300,4,c)
def kont(x,y,z,c,rz=0,l=6.):                                          # грузовой контейнер
    M=mat('kon%s'%c,NEcol2[c],.45,.2);o=[box(x,y,z+1.25,2.4,l,2.5,M,.03)]
    for i in range(int(l/.4)): 
        for sg in(-1,1): o.append(box(x+sg*1.21,y-l/2+.2+i*.4,z+1.25,.05,.16,2.2,M,0))
    for sg in(-1,1): o.append(box(x,y+sg*l/2,z+1.25,.06,.05,2.3,dark,0));[o.append(box(x+q,y+sg*(l/2+.03),z+1.25,.05,.05,2.2,steel,0)) for q in(-.7,-.35,.35,.7)]
    return o
NEcol2=dict(k=(.55,.06,.05),s=(.03,.16,.42),z=(.05,.32,.20),o=(.75,.28,.04),b=(.55,.55,.58))
def kv_prom(P,pk):                                                    # промзона: склады, контейнеры, краны, трубы, сетка
    r=random.Random(31+int(pk*7));gof=mat('gof',(.20,.22,.27),.5,.5)
    for sg in(-1,1):
        box(sg*20,24,.03,26,70,.15,noise(mat('grunt',r=.7),sc=1.2,c0=(.05,.045,.06),c1=(.14,.12,.14),bump=.3),0);box(sg*7.35,24,.08,.22,55,.18,kerb,0)
        for i in range(19): tube([(sg*8.3,-3+i*3,0),(sg*8.3,-3+i*3,2.3)],.03,steel)
        for z in(.25,1.2,2.25): box(sg*8.3,24,z,.03,54,.03,steel,0)
        for i in range(2): lamp(sg*7.7,9+i*26+(8 if sg<0 else 0),sg,(1,.55,.20))
        y=-2+r.uniform(0,2)
        while y<48:
            if r.random()<.55:                                         # ряды контейнеров этажами
                for lv in range(r.choice((1,2,3))): kont(sg*(11.5+r.uniform(0,.6)),y+3,.1+lv*2.55,r.choice('kszob'))
                for lv in range(r.choice((0,2,3))): kont(sg*(14.6),y+3,.1+lv*2.55,r.choice('kszob'))
                y+=6.7
            else:                                                     # склад: гофра, ворота, фонарь над ними
                w=r.uniform(11,15);h=r.uniform(6,9);X=sg*(13.5+3.5);box(X,y+w/2,h/2,9,w,h,gof,.05);[box(sg*12.45,y+.3+k*.5,h/2,.10,.18,h,gof,0) for k in range(int(w/.5))]
                box(sg*12.4,y+w/2,2.1,.12,4.6,4.1,mat('vrt',(.65,.42,.05),.5,.2),.02);[box(sg*12.32,y+w/2,.5+k*.55,.05,4.5,.06,dark,0) for k in range(7)];box(sg*12.1,y+w/2,4.7,.5,1.6,.14,E('sk_l',(1,.70,.35),6),.03);area((sg*11.5,y+w/2,4.4),(sg*8,y+w/2,0),160,1.6,(1,.62,.30))
                quads([[(sg*12.40,y+1+k*1.7,h-1.9),(sg*12.40,y+2.3+k*1.7,h-1.9),(sg*12.40,y+2.3+k*1.7,h-.9),(sg*12.40,y+1+k*1.7,h-.9)] for k in range(int((w-1)/1.7))],WM[int(w)%2]);txt(r.choice(('DOCK 7','CARGO','FISH','NO ENTRY','PORT')),(sg*12.28,y+w/2,h-2.7+.1),(RX,0,-sg*RX),.95,NEON[r.choice(('pink','cy','or','gr'))]);y+=w+1.2
    for sg,yy in((1 if pk%2 else -1,30),): # портовый кран
        cr=mat('kran',(.80,.22,.04),.4,.3);X=sg*24
        for a in(-3,3):
            for b in(-4,4): tube([(X+a,yy+b,0),(X+a*.7,yy+b*.6,19)],.35,cr)
        box(X,yy,19.3,6,8,1.0,cr,.1);box(X-sg*7,yy,21.0,30,1.0,1.2,cr,.05);tube([(X,yy,27),(X-sg*20,yy,21.6)],.10,cr);tube([(X,yy,20),(X,yy,27)],.35,cr);box(X-sg*20,yy,21.9,.5,.5,.5,E('kk',(1,.05,.05),14),.05);box(X-sg*9,yy,20,2,1.6,1.6,mat('kkab',(.85,.8,.7),.4),.1)
    for sg,yy,c in((1,8,(1,.45,.15)),(-1,20,(.2,.6,1)),(1,32,(1,.55,.25)),(-1,42,(.3,.8,.7))): area((sg*8.8,yy,4.0),(0,yy,0),300,4,c)
    for i in range(6): sg=r.choice((-1,1));yy=r.uniform(2,46);nw,_=novye(_NS['bochka']);[setattr(o,'location',(o.location.x+sg*9.4,o.location.y+yy,o.location.z)) for o in nw if o.parent is None]
GR=E('sv_z',(.05,1,.35),2.2);RD_=E('sv_k',(1,.02,.02),2.6);OFF_=mat('sv_n',(.03,.03,.03),.3)
def svetofor(x,y,sg,krasn=True):
    tube([(x,y,0),(x,y,5.9),(x-sg*.4,y,6.2),(x-sg*6.4,y,6.35)],.10,dark)
    for q in(2.6,6.0):
        X=x-sg*q;box(X,y,5.55,.46,.30,1.35,dark,.05)
        for k in range(3):
            for f_ in(-1,1): ball(X,y+f_*.16,5.98-k*.42,.15,RD_ if (k==0)==krasn and k!=1 else GR if k==2 and not krasn else OFF_,(1,.4,1))
exec(open(GDR+'zad.py').read())
def ulica(r,k0=-1,k1=6,kr=()):                                         # улица района r; перекрёстки y=−70k; kr — где поперечки нет
    KV={'centr':((Q1,0),(Q2,1),(Q3,2)),'nab':((Q1,0),(Q2,1),(Q3,2)),'prom':((0,0),(0,1),(0,2))}[r];fn=dict(centr=kv_centr,nab=kv_nab,prom=kv_prom)[r]
    for i,(P,pk) in enumerate(KV): koll('%s%d'%(r,i+1),fn,P,pk)
    le=(k1-k0+4)*70;ym=-(k0+k1)*35;box(0,ym,-.1,14.7,le,.2,road,0)
    if r=='nab':
        more_(ym,le);[koll('centr%d'%(i+1),kv_centr,P,pk) for i,(P,pk) in enumerate(((Q1,0),(Q2,1),(Q3,2)))]
    rb='centr' if r=='nab' else r;gorod_vglub(range(k0-1,k1+2),(-1,) if r=='nab' else (-1,1),lambda k,sg:('%s%d'%(rb,1+(k+(sg>0))%3),r!='nab' and k0<=k<k1))
    for k in(k0-1,k1):
        y=-70*k;box(0 if r!='nab' else -71,y,-.095,300 if r!='nab' else 156,14.7,.2,road,0);c=ekz('%s%d'%(r,(k*2)%3+1));c.location=(0,y-59,0)
    for k in range(k0,k1):
        y=-70*k;pp=r!='nab';box(0 if pp else -71,y,-.095,300 if pp else 156,14.7,.2,road,0)
        for sg in(-1,1):
            for i in range(8): box(-6.1+i*1.74,y+sg*9.0,.012,.9,2.6,.012,wl,0);(sg<0 or pp) and box(sg*9.0,y-6.1+i*1.74,.013,2.6,.9,.012,wl,0)
            box(0,y+sg*10.9,.012,13.6,.35,.012,wl,0)
            if sg<0 or pp:
                for i in range(21): box(sg*(14+i*6),y,.012,3.2,.16,.012,line,0)
                c=ekz('%s%d'%(r if pp else 'centr0' if 0 else r,1+(k+(sg>0))%3)) if pp else None
                if c: c.location=(sg*22,y,0);c.rotation_euler=(0,0,-RX if sg>0 else RX)
        svetofor(8.0,y-9.9,1);svetofor(-8.0,y+9.9,-1);area((0,y,7.5),(0,y,0),700,7,(1,.72,.5))
        c=ekz('%s%d'%(r,(k*2)%3+1));c.location=(0,y-59,0)
        if k%2 and pp: c.rotation_euler=(0,0,math.pi);c.location=(0,y-11,0)
        for i in range(6): box(-2.3,y-15-i*8,.012,.16,3.6,.012,line,0);box(2.3,y-15-i*8,.012,.16,3.6,.012,line,0)
# ---------- техника
def police_k():
    koll('police',_NS['police'])
class Hero: pass
K_fara=lambda:mat('fh',(1,.92,.72),.4,em=(1,.90,.66),es=1.6)
def avto(uron=0,fara_l=1):                                            # красная машина; uron: 0 целая, 1 решето без стекла, зеркал и бампера
    h=Hero();Hn,_=novye(_NS['super_']);HE=link('hero',None);HE.rotation_mode='QUATERNION';bpy.context.view_layer.update()
    ny=lambda c,r=.12:[o for o in Hn if o.parent is None and (Vector(o.location)-Vector(c)).length<r]
    snyat_=[]
    if uron: 
        for sg in(-1,1): snyat_+=ny((sg*1.10,-.62,.92))+ny((sg*.98,-.62,.86),.03)
        snyat_+=ny((0,-2.40,.26),.03)+ny((0,-2.36,.155),.03)+ny((0,-2.455,.35),.03)+ny((0,-2.47,.35),.02)
    LS=[o for o in Hn if o.type=='MESH' and o.data.materials and o.data.materials[0].name.startswith('ls')];fh=K_fara()
    for o in Hn:
        if o.type=='MESH' and o.data.materials and o.data.materials[0].name.startswith('fara'): o.data.materials[0]=fh
        if o.parent is None: o.parent=HE
    KO_=[o for o in Hn if o.type=='EMPTY' and 'r' in o];h.e=HE;h.kol=KO_
    if uron:
        bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();dk_=mat('dyr',(.004,.003,.004),.9);kr_=mat('kraj',(.75,.72,.74),.28,1.);r_=random.Random(5)
        def dyrka(P,D):
            D=Vector(D).normalized();P=Vector(P)
            for _ in range(8):
                ok,loc,n,_i,ob,_m_=s.ray_cast(dg,P,D)
                if not ok or not(ob.hide_render or ob in LS or ob in snyat_): break
                P=loc+D*.004
            if not ok or ob not in Hn or ob.hide_render or ob.parent in KO_ or min(abs(loc.y-q) for q in(-1.45,1.45))<.50 and loc.z<.84 and abs(loc.x)>.7 or (loc.z>.84 and -.95<loc.y<-.35): return
            q=n.to_track_quat('Z','Y');r=r_.uniform(.026,.040)
            for rr_,M,hh in((r*1.75,kr_,.004),(r,dk_,.007)):
                m=12;v=[(0,0,hh)]+[(rr_*(1+.22*r_.uniform(-1,1))*math.cos(a*6.2832/m),rr_*(1+.22*r_.uniform(-1,1))*math.sin(a*6.2832/m),hh) for a in range(m)];me=bpy.data.meshes.new('h');me.from_pydata(v,[],[(0,i+1,(i+1)%m+1) for i in range(m)]);me.materials.append(M);o=link('h',me);o.matrix_world=Matrix.Translation(loc)@q.to_matrix().to_4x4();o.parent=HE
        def och(n,P0,lo,hi):
            for i in range(n): P=[p+r_.uniform(-.4,.4) for p in P0];X=[r_.uniform(a,b) for a,b in zip(lo,hi)];dyrka(P,[a-b for a,b in zip(X,P)])
        for sg in(-1,1): och(26,(sg*7,3.5,1.6),(sg,-2.0,.35),(sg,2.2,.85));och(16,(sg*2.6,6,3.2),(-.95,-2.2,.7),(.95,-.9,.8))
        och(16,(1,9,2),(-.9,1.4,.8),(.9,2.2,1.2));och(12,(-1,-8,1.2),(-.9,-2.4,.3),(.9,-2.0,.62));[bpy.data.objects.remove(o) for o in set(snyat_+LS)]
    h.f=[prozh(1500,(1,.93,.80),58) for _ in range(fara_l+1 if not uron else fara_l)];return h
def dzhip():                                                          # джип без лобового и зеркал: видно, кто внутри
    was=set(s.collection.objects);_NS['jeep']();nw=[o for o in s.collection.objects if o not in was]
    for o in nw:
        q=o.type=='MESH' and o.data.materials and o.data.materials[0]
        if q and q.name.startswith('st2') or o.parent is None and abs(abs(o.location.x)-1.02)<.02 and abs(o.location.z-1.5)<.05 and -.65<o.location.y<-.5: bpy.data.objects.remove(o)
def jip():
    h=Hero();Hn,_=novye(dzhip);h.e=link('hero',None);h.e.rotation_mode='QUATERNION'
    for o in Hn:
        if o.parent is None: o.parent=h.e
    h.kol=[o for o in Hn if o.type=='EMPTY' and 'r' in o];h.f=[prozh(1500,(1,.93,.80),58) for _ in(0,1)];return h
KEYL=[area((0,0,0),(0,0,1),e,sz,c) for e,sz,c in((85,3.2,(1,.90,.82)),(230,2.4,(1,.22,.55)),(230,2.4,(.25,.65,1)),(190,2.8,(1,.65,.4)))]
CV=dict(us=(.55,.25,.35),br=(.05,.50,.15),au=(.05,.10,.45),gb=(.4,.25,.4),de=(.4,.08,.03),mx=(.05,.35,.12),pl=(.7,.3,.35),tr=(.6,.05,.06),za=(.1,.35,.2),**{'in':(.85,.50,.25)});PRX={}
def tenshar(n,r):                                                     # тень под нарисованным шаром n
    if n not in PRX: PRX[n]=prok(1.,CV.get(n.split('_')[0],(.5,.3,.3)))
    PRX[n].scale=(r,r,r);return PRX[n]
AKT_={}                                                               # имя → пустышка (или список: целое/битое)
def akt(n,vid,**k): e=ekz(vid);e.rotation_mode='QUATERNION';AKT_[n]=e;return e
KOPL={}
def kop(n):                                                           # полицейская машина со светом
    if 'police' not in KOL: koll('police',_NS['police'])
    e=akt(n,'police');KOPL[n]=dict(f=[prozh(900,(1,.92,.78),62) for _ in(0,1)],m=[tochka(1,(1,.03,.05)),tochka(1,(.05,.15,1))],z=area((0,0,0),(0,0,1),240,3.,(.62,.72,1)));return e
def vspomog(M,n,out):
    q=KOPL[n];q['z'].location=M@Vector((0,-4.2,4.6));q['z'].rotation_euler=((M@Vector((0,0,.8)))-q['z'].location).to_track_quat('-Z','Y').to_euler();out.append(q['z'])
    for k,sg in enumerate((-1,1)): q['f'][k].matrix_world=M@Matrix.Translation((sg*.70,-2.62,.62))@Matrix.Rotation(math.radians(-86),4,'X');out.append(q['f'][k]);q['m'][k].matrix_world=M@Matrix.Translation((sg*.35,.2,1.95));out.append(q['m'][k])
OGN=[]                                                                # вспышки взрывов: (миг, место, сила)
FIR_=[tochka(0,(1,.45,.12),1.2) for _ in range(3)]
KM=bpy.data.cameras.new('k');KM.sensor_width=36;KM.clip_end=900;CA=link('k',KM);s.camera=CA;CA.rotation_mode='QUATERNION'
def MM(P): return P if isinstance(P,Matrix) else Matrix([list(map(float,r)) for r in P]) if hasattr(P,'shape') else Matrix.Translation(P[:3])@Matrix.Rotation(P[3] if len(P)>3 else 0,4,'Z')@Matrix.Rotation(P[4] if len(P)>4 else 0,4,'X')@Matrix.Rotation(P[5] if len(P)>5 else 0,4,'Y')

OBL=[]                                                                # обломки: разлёт, подскок, лежат
def oblomki(t0,P,n,V,mats,w=(.1,.5),raz=(1.,.3,.8),pl=.35,z0=.05,otn=None,sd=3):
    r=random.Random(sd+int(t0*10));L=[]
    for i in range(n):
        a=r.uniform(*w);o=box(0,0,0,a,a*r.uniform(.3,1),max(.03,a*pl*r.uniform(.3,1.4)),r.choice(mats),.008);o.rotation_mode='QUATERNION';L.append((o,[r.uniform(-1,1) for _ in range(8)]))
    OBL.append((t0,P,V,raz,z0,L))
def obl_stav(t,out):
    for t0,P,V,raz,z0,L in OBL:
        d=t-t0
        for o,q in L:
            if d<0: o.hide_render=True;o.location=(0,0,-60);out.append(o);continue
            o.hide_render=False;e=(1-math.exp(-1.3*d))/1.3;vz=V[2]*(.5+.6*abs(q[4]));zz=P[2]+q[2]*raz[2];T1=(vz+math.sqrt(max(0,vz*vz+19.6*max(0,zz-z0))))/9.8;z=zz+vz*d-4.9*d*d if d<T1 else z0+max(0,(.3*vz)*(d-T1)-4.9*(d-T1)**2);kk=min(d,T1+.25)
            o.location=(P[0]+q[0]*raz[0]+(V[0]*(.5+.5*abs(q[3]))+q[0]*V[3])*e,P[1]+q[1]*raz[1]+(V[1]*(.4+.6*abs(q[5]))+q[1]*V[3]*.5)*e,max(z0,z));o.rotation_quaternion=Euler((q[3]*7*kk,q[6]*7*kk,q[7]*6*kk)).to_quaternion();out.append(o)
