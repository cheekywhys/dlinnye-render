ulica('prom',-1,5);HC=avto(1);kop('k0');kop('k1');koll('bochka',_NS['bochka']);[akt('b%d'%i,'bochka') for i in range(len(T.BO))]
koll('t0',parked,0,0,(.9,.88,.85),1);koll('t1',parked,0,0,(.95,.35,.05),1);akt('v0','t0');akt('v1','t1');EKSP=(.75,.8)
def ver():                                                            # вертолёт с крутящимися лопастями: винты — на осях
    was=set(s.collection.objects);_NS['heli']();bpy.context.view_layer.update();nw=[o for o in s.collection.objects if o not in was]
    for nm,c,test in(('vint',(0,-.05,3.24),lambda o:abs(o.location.z-3.24)<.03 and max(o.dimensions)>5),('hv',(.16,5.62,2.42),lambda o:abs(o.location.y-5.62)<.03 and o.location.x>.1)):
        e=link(nm,None);e.location=c
        for o in nw:
            if test(o): o.parent=e;o.matrix_parent_inverse=Matrix.Translation(-Vector(c))
        VI.append(e)
VI=[];koll('heli',ver);akt('h','heli')
LU=prozh(9000,(.95,.97,1.),13,.35,.15);lk=mat('luch',(1,1,1),.5)       # прожектор вертолёта
def DOP(t,fr,out):
    for e,ax,w in zip(VI,(2,0),(26,34)): v=[0,0,0];v[ax]=(t*w)%6.2832 if 0 else t*w;e.rotation_euler=v;out.append(e)
    P=MM(T.heli(t));a=P@Vector((0,-1.9,.3));h=T.hero(t);b=Vector((h[0]+.8*math.sin(t*2.1),h[1]+.5*math.sin(t*1.7),.4)) if t<T.POP else P@Vector((0,-8,-3));LU.location=a;LU.rotation_euler=(b-a).to_track_quat('-Z','Y').to_euler();out.append(LU)
SOST=lambda t,f:setattr(LU.data,'energy',9000*ss_(t,.6,1.) if t<T.POP else 0)
ss_=T.ss
