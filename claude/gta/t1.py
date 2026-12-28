from gl import *
f=Ulica('pered')(0);t=.3
f=cop(f,t,560,640,.45);f=cop(f,t+.2,1400,650,.5)
T_=T(960,1050,.86,-.04);f=ov(f,on(T_,car_zad,t))
f=B(f,'au',SMI,t,*T_.p(-400,-430),120,rim=(120,200,255));f=B(f,'in',GRIN,t,*T_.p(400,-430),118,rim=(120,200,255));f=ov(f,on(T_,car_kresla))
f=B(f,'br',SCARE,t,*T_.p(200,-394),160,rot=.1);f=B(f,'us',GRIN,t,*T_.p(-206,-392),184,rot=-.1)
f=ov(f,on(T_,car_pered,t));f=gl(f,on(T_,fary),20,.8);f=gl(f,on(T_,fary),70,1.)
f=ov(f,lambda c:dengi(c,t,1300,500));f=tablo(bloom(f),t,1,-5,5e6,3,0)
g=Ulica('bok')(0) if os.path.exists(GD+'bg/bok/000.jpg') else f*0+60
T2=T(960,1200,2.6);g=ov(g,on(T2,cop_niz,t,1));g=B(g,'de',dict(CALM,U=.15,D=.14,mc=-.06,by=-.30),t,960,760,250);g=ov(g,on(T2,cop_verh,t,1));g=gl(g,on(T2,cop_svet,t),90,.7)
cv2.imwrite('/tmp/a.jpg',np.clip(np.vstack([f,g]),0,255).astype(np.uint8)[::2,::2,::-1])
