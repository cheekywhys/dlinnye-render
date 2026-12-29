exec(open(GDR+'dvig3.py').read())
for v in('limo','super','balkon','zamok3','vorotaz','police'): nado(v)
akt('lim','limo');akt('sup','super');akt('bal','balkon');akt('zam','zamok3');akt('vz0','vorotaz');[kop('pq%d'%i) for i in range(4)]
_g=mat('gold2',(.95,.58,.12),.22,1.);oblomki(T.TG,(0,T.Yw,1.6),46,(0,9,4,5.),[_g],(.10,.7),(2.6,.3,1.6),.2,.05,sd=4)
oblomki(T.TB,(0,10.2,4.6),70,(0,-6,5,6.),[mat('vwh2',(.90,.84,.76),.5)],(.12,.55),(3.,.6,.6),.6,.05,sd=5)
oblomki(T.TO,(0,1.5,2.2),90,(0,-1.,5,4.5),[bpy.data.materials['pes']],(.08,.40),(1.,1.,.8),.8,.05,sd=6)
for i in range(4): x,y,_,_v=T.CP[i];oblomki(T.TD+.12*i,(math.copysign(27,x),y,1.4),34,(math.copysign(9,-x),0,4,4.),[bpy.data.materials['vst']],(.2,.9),(.3,1.6,1.3),.6,.05,sd=7+i)
EKSP=(.64,.6)
