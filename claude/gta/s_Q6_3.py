kp_=noise(mat('kpo',r=.8),sc=6,c0=(.16,.05,.12),c1=(.42,.14,.30),bump=.4,bd=.02)
def _nad():
    box(0,-.25,6.6,8,.3,1.6,dark,.05);txt('FLAMINGO CLUB',(0,-.45,6.6),(math.pi/2,0,0),1.15,NEON['pink'],.05);[box(0,-.45,6.6+q,8.1,.1,.1,NEON['cy'],0) for q in(-.85,.85)]
def stenaK(): kirpstena(0,-11,11,8.2,kp_);box(0,.0,4.1,22,.08,8.1,dark,0);_nad()
VIDY_=dict(stenaK=stenaK)
exec(open(GDR+'dvig3.py').read())
koll('sdyr',lambda:(kirpstena(0,-11,11,8.2,kp_,lambda x,z:(x/3.1)**2+((z-1.)/2.7)**2<1+.15*math.sin(x*4+z*3)),box(-7.4,0,4.1,7.2,.08,8.1,dark,0),box(7.4,0,4.1,7.2,.08,8.1,dark,0),box(0,0,6.2,7.8,.08,4.,dark,0),_nad()));akt('sdyr','sdyr')
oblomki(.42,(0,T.Yw,1.8),110,(0,-13,5,4.),[kp_],(.18,.45),(2.4,.3,1.8),.5,.05,sd=6)
