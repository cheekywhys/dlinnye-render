from gl2 import *
f=np.full((H,W,3),110,np.float32);T_=T(960,1000,.9)
f=ov(f,on(T_,bok_zad,0));f=B(f,'br',SCARE,.3,*T_.p(-20,-240),120);f=B(f,'in',WORRY,.3,*T_.p(-240,-250),118);f=B(f,'us',dict(GRIN,yaw=.3,px=.5),.3,*T_.p(150,-240),138);f=ov(f,on(T_,bok_pered,.3));f=ov(f,on(T(300,330,.6),cop_bok,.3))
f=ov(f,on(T(1650,250,.9),dver,.3))
g=np.full((H,W,3),110,np.float32)
for fn,x,y,k in((lar,400,1000,1.),(noutbuk,960,300,1.),(rupor,1500,300,1.6),(lambda c:shtraf(c,1),1000,800,1.4),(lambda c:meshok(c),1600,800,1.)): g=ov(g,on(T(x,y,k),(lambda c:fn(c,.3)) if fn is noutbuk else fn))
a=cv2.imread(GD+'bg/tupik/000.jpg')[...,::-1];b=cv2.imread(GD+'bg/tupik2/000.jpg')[...,::-1]
cv2.imwrite('/tmp/a.jpg',np.clip(np.vstack([np.hstack([f,g]),np.hstack([a,b])]),0,255).astype(np.uint8)[::3,::3,::-1])
