from dvig2 import *
S=scena('Q1')
def posle(k,f):
    f=isk(k,f,lok_((0,0,.1),T.hero(S.T0+.95)),S.T0+.95,60,1.3);f=dymm(k,f,lok_((0,0,.2),T.hero(S.T0+.95)),S.T0+.95,10,1.2,(.8,.76,.8),.8)
    return f
from dvig2 import T
frame=risuj(posle=posle)
main(frame)
