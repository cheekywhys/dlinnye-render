from dvig2 import *
S=scena('R1')
from dvig2 import T
def posle(k,f):
    t=k.t;h=T.hero(t)
    # искры тормоза по направляющим
    if T.TB1<t<T.TB2+.2:
        for sg in(-1,1):
            for j in range(3): a=T.TB1+int((t-T.TB1)*12-j)/12.;f=isk(k,f,(sg*.8,1.9,T.VY0(max(T.TB1,a))+.2),a,26,1.3) if a>=T.TB1 else f
    # руки «за»
    if 31.9<t<34.1:
        for i,n in enumerate(('us','in','br')):
            e=ss(t,31.9+.35*i,32.15+.35*i);P,r=T.mesto(n,t);f=ruk(k,f,[((P[0]+(.30 if n!='br' else -.30)*r/.4,P[1]-.2,P[2]+r*(1.2+.45*e)),.1,1,.0017)],.45)
    # шляпа: снял, отдал, у Бразилии
    if 37.4<t<41.9:
        A_=T.mesto('au',min(t,40.4))[0];b=T.mesto('br',t);u=ss(t,38.6,39.6);C=(mx(A_[0],b[0][0]+.05,u),mx(A_[1]-.5,b[0][1]-.45,u),mx(A_[2]+.15,b[0][2]-.40,u)+.25*math.sin(math.pi*u));f=shl3(k,f,C,.40,.1*s_(t*2));f=ruk(k,f,[((C[0]+sg*.30,C[1]-.05,C[2]-.05),sg*.3,-sg,.0012) for sg in(-1,1)],.35)
    if t>=41.9 and t<49.4: b=T.mesto('br',t)[0];C=(b[0]+.05,b[1]-.45,b[2]-.40);f=shl3(k,f,C,.40,.06*s_(t*3));f=ruk(k,f,[((C[0]+sg*.30,C[1]-.05,C[2]-.05),sg*.3,-sg,.0012) for sg in(-1,1)],.35)
    if t>49.4: q=ss(t,49.42,49.9);f=dymm(k,f,(0,-3.,h[2]+.5),49.4,24,3.5,(.75,.68,.72),1.6);f=f*(1-q)+np.array([188,168,180],np.float32)*q
    return f
T.BEZSH={'au':lambda t:t>37.4}
frame=risuj(posle=posle)
if __name__=='__main__': main(frame)
