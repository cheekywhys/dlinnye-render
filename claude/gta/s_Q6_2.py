from dvig2 import *
S=scena('Q6')
from dvig2 import T
def posle(k,f):
    f=dymm(k,f,(0,T.Yw-.6,1.4),.42,18,2.6,(.85,.70,.85),1.4);f=dymm(k,f,(1.4,T.Yw-1.2,.8),.46,14,2.,(.75,.65,.80),1.2);return f
frame=risuj(posle=posle)
main(frame)
