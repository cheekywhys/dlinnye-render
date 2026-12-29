_g0=open(GDR+'gorod.py').read();a=_g0.index("if VID in('tupik','tupik2'):");b=_g0.index("OUTD,a,b=");src=_g0[a:b];VID='tupik2'
src=src.replace("kirp(-7,7,15,15,6.4,bw[0],'x');box(0,15.2,3.4,15,.3,7,dark,0)","pass");src=re_.sub(r"o=cam\([^\n]*?;area\(\(0,13,4","area((0,13,4",src);src=re_.sub(r"area\(\(0,13,4\.0\)[^\n]*\n","pass\n",src);src=re_.sub(r"\n    if VID=='tupik2': area[^\n]*","",src)
exec(src)
bw0=bw[0]
def avs(x,z):                                                         # силуэт Австралии в шляпе
    X,Z=x-T.AX,z-T.AZ;return (X/.52)**2+(Z/.52)**2<1.05 or abs(X)<.88 and abs(Z-.42)<.13 or abs(X)<.42 and .40<Z<.92
big=lambda x,z:(x/2.0)**2+((z-1.1)/2.0)**2<1+.16*math.sin(x*5+z*4) or avs(x,z)
for n,d in(('w0',None),('w1',avs),('w2',big)): koll(n,kirpstena,T.STY,-7,7,6.4,bw0,d);akt(n,n)
box(0,14.93,4.35,4.6,.12,1.35,dark,.04)
box(0,24,3,40,.3,14,mat('zad',(.10,.03,.16),.8,em=(.40,.08,.42),es=.32),0);box(0,20,-.05,30,12,.1,plitka('zp',(.42,.32,.38),(.30,.22,.30),.55,'xy',.22),0);palm(-4,21,7,3);palm(5,22,8,4);area((0,18,4),(0,10,1),900,4,(1,.45,.75))
box(0,-20.95,-.1,14,30,.2,road,0);[box(sg*6.6,-14,4.5,.5,26,9,bw[1 if sg<0 else 2],0) for sg in(-1,1)]
HC=avto(1);kop('k0');kop('k1');EKSP=(.95,.45)
area((0,11,5.5),(0,8,1),520,4,(1,.30,.55));area((-3,2,6),(0,9,0),420,3,(.25,.45,1));area((3.4,5,5.6),(1,11,0),420,1.6,(1,.62,.30))
MGK=[tochka(1,(1,.03,.05),.4),tochka(1,(.05,.15,1),.4)];[setattr(q,'location',(x,-10,2.2)) for q,x in zip(MGK,(-2,2))]
def SOST(t,f):
    m=0 if math.sin(t*21)>0 else 1;g=T.ss(t,1.5,4.5);[setattr(q.data,'energy',5200*g*(m==i)) for i,q in enumerate(MGK)]
oblomki(T.PR1,(T.AX,15,T.AZ+.2),34,(0,3.5,2.6,2.2),(bw0,),(.18,.34),(.5,.2,.6),.6,.05);oblomki(T.PR2,(0,15,1.4),90,(0,6,3.4,3.4),(bw0,),(.18,.42),(1.8,.2,1.4),.6,.05,sd=5)
area((0,-4,5.5),(0,-1,0),350,6,(.75,.45,1))
