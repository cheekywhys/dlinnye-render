koll('bank',mesto_iz,'bank');koll('bankd',mesto_iz,'bank','bank_d');akt('b0','bank');akt('b1','bankd')
for x in(-34,-24,24,34,46): build(1,0,9.6,9,11+abs(x)%7,abs(x)%5) if 0 else None
def ryad():
    for y0,w,d,h,st in((-62,13,9,13.5,2),(-48,12,9,17,0),(-35.5,13,10,10.5,3),(22.5,13,9,16,1),(36,12,9,12,4),(49,14,10,20,5)): build(1,y0,w,d,h,st)
nw,_=novye(ryad);e=link('os',None)
for o in nw:
    if o.parent is None: o.parent=e
e.rotation_euler=(0,0,RX);e.location=(0,.8,0)
for x in(20,27,34,41): palm(x,7.4,7.6,int(x));lamp(x+3,6.6,1) if 0 else None
box(0,-6,-.12,160,26,.1,road,0);box(0,8.6,.02,160,5.6,.24,walk,.0);box(0,5.75,.05,160,.24,.28,kerb,.0)
HC=avto(0);koll('sejf',_NS['sejf']);akt('sejf','sejf')
kb=bpy.data.materials['kam2'];kk=bpy.data.materials['kam'];oblomki(T.BO,(0,11.4,3.),90,(0,-13,5.5,3.),(kb,kb,kk,dark),(.14,.55),(3.2,.3,2.4),.7,.05);oblomki(T.BO,(0,11.8,2.4),16,(0,-9,6.5,4.),(kk,kb),(.6,1.2),(2.8,.3,1.6),.8,.15,sd=9)

exec(open(GDR+'zad.py').read());[dom(-154+i*14,32+(i%2)*5,11.5,10,(23,30,19,34,26)[i%5],i*5+1) for i in range(23)];[dom(sg*(78+i*15),17,13,11,(16,24,13,20,28)[i],i*3+sg+2) for sg in(-1,1) for i in range(5)]
