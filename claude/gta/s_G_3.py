ulica('nab',-1,4);HC=avto(1)
def lezh(c): 
    M=mat('lz'+c,NEcol[c],.6);box(0,.1,.38,.70,1.9,.08,M,.02,(.10,0,0));[box(q,w,.18,.05,.05,.36,white,0) for q in(-.3,.3) for w in(-.7,.8)];tube([(0,-.6,0),(0,-.6,2.0)],.03,white)
    for a in range(10): A=a*.6283;quads([[(0,-.6,2.4),(1.2*math.cos(A),-.6+1.2*math.sin(A),1.95),(1.2*math.cos(A+.6283),-.6+1.2*math.sin(A+.6283),1.95),(0,-.6,2.4)]],mat('zq%d%s'%(a%2,c),(NEcol[c] if a%2 else (.95,.93,.9)),.6,em=(NEcol[c] if a%2 else (.95,.93,.9)),es=.12))
for i,c in enumerate(('pink','cy','ye','gr')): koll('lz%d'%i,lezh,c);akt('l%d'%i,'lz%d'%i)
for i,c in enumerate(((.05,.35,.75),(.85,.65,.10),(.62,.12,.55))): koll('t%d'%i,parked,0,0,c,1);akt('v%d'%i,'t%d'%i)
