# gl5.py — пляж, мотоциклы, танки, самолёт, телефон
from gl4 import *
def ochki(c,x,y,R,gy=0.):                                            # тёмные очки
    c.save();c.translate(x+gy*.18*R,y-R*1.12);c.scale(R,R);c.move_to(-.86,-.10);c.line_to(.86,-.10);c.set_source_rgb(*hx('#17131f'));c.set_line_width(.08);c.stroke()
    for sg in(-1,1): c.new_path();c.move_to(sg*.08,-.14);c.curve_to(sg*.10,.30,sg*.62,.34,sg*.70,-.14);c.close_path();fs(c,lin(0,-.14,0,.3,[(0,'#3a2a6a'),(1,'#ff5f9c')]),.05);c.move_to(sg*.22,-.06);c.line_to(sg*.32,.12);c.set_source_rgba(1,1,1,.6);c.set_line_width(.05);c.stroke()
    c.restore()
def lezhak(c,cl='#ff5f9c'):                                          # шезлонг, низ 0
    for x in(-190,190): c.move_to(x,-70);c.line_to(x*1.1,0);c.set_source_rgb(*hx('#f0e6d8'));c.set_line_width(20);c.stroke()
    rr(c,-250,-110,500,54,24);fs(c,lin(0,-110,0,-56,[(0,'#ffffff'),(1,'#d8c8b8')]),9);[(c.rectangle(-230+i*66,-108,33,48),c.set_source_rgb(*hx(cl)),c.fill()) for i in range(7)]
def kokteil(c,t):
    poly(c,[(-46,-120),(46,-120),(30,0),(-30,0)]);fs(c,lin(0,-120,0,0,[(0,'#ffd23a'),(1,'#ff5a3a')]),7);c.move_to(10,-110);c.line_to(40,-190);c.set_source_rgb(1,1,1);c.set_line_width(9);c.stroke();c.move_to(-60,-150);c.curve_to(-40,-200,20,-200,34,-150);c.close_path();fs(c,'#ff5f9c',6);c.move_to(-14,-150);c.line_to(0,-100);c.set_line_width(5);c.stroke()
def zamok(c,t,dr=0.):                                                # песочный замок
    S_=lin(-200,-300,200,0,[(0,'#ffe0a0'),(.6,'#e0a860'),(1,'#a8703a')])
    for x,w,h in((-170,120,230),(170,120,230),(0,240,300)):
        x+=dr*4*s_(t*50+x);c.rectangle(x-w/2,-h,w,h);fs(c,S_,9);n=int(w/40)
        for i in range(n): c.rectangle(x-w/2+i*w/n+3,-h-28,w/n*.6,30);fs(c,S_,7)
    c.new_path();c.arc(0,-70,46,math.pi,0);c.line_to(46,0);c.line_to(-46,0);c.close_path();fs(c,'#7a4a24',8);[(c.new_path(),c.arc(sg*170,-150,16,0,7),fs(c,'#7a4a24',5)) for sg in(-1,1)]
def krug(c,x,y,R,cl='#ffd23a'):                                      # надувной круг-утка вокруг шара
    c.save();c.translate(x,y-R*.55);c.save();c.scale(1,.34);c.new_path();c.arc(0,0,R*1.28,.0,math.pi);c.arc_negative(0,0,R*.86,math.pi,0);c.close_path();c.restore();fs(c,cl,R*.045)
    c.translate(R*1.12,-R*.28);c.new_path();c.arc(0,0,R*.30,0,7);fs(c,cl,R*.045);c.move_to(R*.24,-R*.05);c.line_to(R*.56,R*.04);c.line_to(R*.24,R*.16);c.close_path();fs(c,'#ff7a1a',R*.035);c.arc(R*.10,-R*.09,R*.055,0,7);fs(c,'#17131f',0);c.restore()
for n_ in('it','jp','fr'): pass
SW=('it','jp','fr')
def spec(f,n,g,t,x,y,r,duck=1,**k): return B(f,n,g,t,x,y,r,S=ST(t,1.),post=(lambda c,x_,y_,R:krug(c,x_,y_,R,('#ffd23a','#ff8ac8','#7ae0ff')[SW.index(n)])) if duck else None,**k)
def motoZ(c,t,cl='#ff3f9e'):                                         # мотоцикл спереди: колесо, вилка, фара, руль. низ 0
    rr(c,-34,-210,68,210,34);fs(c,'#0f0d16',9)
    for i in range(6): y=-200+((i*36+t*900)%200);c.move_to(-28,y);c.line_to(28,y+10);c.set_source_rgba(.6,.5,.7,.5);c.set_line_width(6);c.stroke()
    for sg in(-1,1): c.move_to(sg*46,-90);c.line_to(sg*62,-330);c.set_source_rgb(*hx('#15131f'));c.set_line_width(28);c.stroke();c.move_to(sg*46,-90);c.line_to(sg*62,-330);c.set_source_rgb(*hx('#d9d6ee'));c.set_line_width(14);c.stroke()
    c.move_to(-120,-300);c.curve_to(-130,-420,130,-420,120,-300);c.curve_to(90,-220,-90,-220,-120,-300);c.close_path();fs(c,lin(0,-400,0,-230,[(0,'#ffffff'),(.25,cl),(1,'#3a0a28')]),10);c.save();c.translate(0,-318);c.scale(1.3,1);c.arc(0,0,42,0,7);c.restore();fs(c,'#fffbe0',9)
def motoR(c,t):                                                     # руль поверх героя
    c.move_to(-210,-430);c.curve_to(-120,-400,-90,-360,0,-372);c.curve_to(90,-360,120,-400,210,-430);c.set_source_rgb(*hx('#15131f'));c.set_line_width(26);c.stroke_preserve();c.set_source_rgb(*hx('#8a90b0'));c.set_line_width(11);c.stroke()
    for sg in(-1,1): c.move_to(sg*150,-420);c.line_to(sg*190,-520);c.set_source_rgb(*hx('#15131f'));c.set_line_width(10);c.stroke();c.save();c.translate(sg*196,-540);c.scale(1.4,1);c.arc(0,0,28,0,7);c.restore();fs(c,'#a8e4ff',8)
def motoB(f,n,g,t,x,y,k,an=0.,cl='#ff3f9e',hat=0,post=None):            # мотоцикл с героем, вид спереди
    T_=T(x,y+4*k*s_(t*27+x),k,an);f=shad(f,[(x,y,190*k,22*k,.6)]);f=ov(f,on(T_,motoZ,t,cl));X,Y=T_.p(0,-352);r=200*k;f=B(f,n,g,t,X,Y,r,rot=an,S=ST(t+x,1.6),post=post)
    if hat: q=T_.p(0,-352-2*r/k*.86);f=shlyapa(f,q[0],q[1],r/270,an+.05*s_(t*6))
    f=ov(f,on(T_,motoR,t));b=np.zeros((H,W,4),np.float32);[b:=put(b,KU,*T_.p(sg*196,-428),.62*k,an+sg*.3,None,-sg) for sg in(-1,1)];f=comp(f,b,.35,5);return gl(f,lambda c:(c.arc(*T_.p(0,-318),44*k,0,7),c.set_source_rgb(1,.95,.7),c.fill()),30*k+8,1.)
def motoS(c,t,cl='#ff3f9e'):                                         # мотоцикл сбоку, нос вправо
    for x in(-170,180): koleso(c,x,-80,80,t*30)
    c.move_to(180,-80);c.line_to(120,-270);c.set_source_rgb(*hx('#15131f'));c.set_line_width(24);c.stroke();c.move_to(-170,-80);c.line_to(-20,-130);c.stroke()
    c.move_to(-250,-210);c.curve_to(-160,-190,-60,-180,0,-210);c.curve_to(40,-270,130,-270,150,-220);c.curve_to(140,-140,60,-90,-60,-90);c.curve_to(-150,-100,-200,-150,-250,-210);c.close_path();fs(c,lin(0,-270,0,-90,[(0,'#ffffff'),(.25,cl),(1,'#4a0a34')]),10);c.move_to(120,-270);c.line_to(70,-320);c.set_source_rgb(*hx('#15131f'));c.set_line_width(18);c.set_line_cap(1);c.stroke();c.arc(158,-236,26,0,7);fs(c,'#fffbe0',8)
def tank(c,t,a=0.):                                                 # танк спереди, низ 0, ширина ±330
    G_=lin(0,-420,0,0,[(0,'#9ab86a'),(.5,'#4f7a3a'),(1,'#22401f')])
    for sg in(-1,1):
        rr(c,sg*265-70,-190,140,190,26);fs(c,'#17131f',11)
        for i in range(6): y=-180+((i*34+t*90)%180);rr(c,sg*265-62,y,124,20,6);fs(c,'#5a5a6a',5)
    poly(c,[(-250,-220),(250,-220),(230,-60),(-230,-60)]);fs(c,G_,11);poly(c,[(-215,-250),(215,-250),(250,-215),(-250,-215)]);fs(c,'#a8c878',8);[(c.new_path(),c.arc(sg*170,-150,26,0,7),fs(c,'#fffbe0',8)) for sg in(-1,1)]
    c.move_to(-160,-250);c.curve_to(-180,-390,-110,-410,0,-410);c.curve_to(110,-410,180,-390,160,-250);c.close_path();fs(c,G_,11);c.arc(0,-318,56,0,7);fs(c,'#3a5a2a',10);c.arc(0,-318,36,0,7);fs(c,'#0b0a12',6);nadpis(c,'POLICE',0,-92,56,(1,1,1),(.08,.16,.08),.10)
    rr(c,-60,-446,120,40,10);fs(c,'#15131f',7);b=s_(t*21)>0;c.rectangle(-54,-440,50,28);fs(c,'#ff1a2c' if b else '#6a1020',0);c.rectangle(4,-440,50,28);fs(c,'#142a6a' if b else '#1e62ff',0)
def samS(c,t,verh=0):                                                # самолёт сбоку, нос вправо, открытая кабина
    F_=lin(0,-150,0,140,[(0,'#fff2c0'),(.3,'#ffc83a'),(.7,'#e8881a'),(1,'#8a3a0a')])
    poly(c,[(-560,-120),(-470,-330),(-380,-330),(-350,-110)]);fs(c,'#e8323a',12);nadpis(c,'B4',-425,-200,66)
    c.move_to(-600,-60);c.curve_to(-500,-130,-200,-150,200,-150);c.curve_to(420,-150,520,-80,520,0);c.curve_to(520,90,400,140,150,130);c.curve_to(-200,110,-500,20,-600,-60);c.close_path();fs(c,F_,13);c.move_to(-560,-40);c.curve_to(-200,60,200,70,500,40);c.set_source_rgb(*hx('#e8323a'));c.set_line_width(26);c.stroke()
    poly(c,[(-160,20),(200,20),(120,86),(-250,86)]);fs(c,'#e8323a',12);c.arc(524,0,40,-1.57,1.57);fs(c,'#8a90b0',9);c.save();c.translate(560,0);c.scale(.12,1);c.arc(0,0,220,0,7);c.restore();c.set_source_rgba(.9,.95,1,.40);c.fill();c.move_to(560,-215*s_(t*50));c.line_to(560,215*s_(t*50));c.set_source_rgb(*hx('#2a2440'));c.set_line_width(16);c.stroke()
    for x in(60,250): c.move_to(x,120);c.line_to(x+20,190);c.set_source_rgb(*hx('#15131f'));c.set_line_width(18);c.stroke();koleso(c,x+24,206,40,t*3)
def samZ_z(c,t):                                                    # самолёт спереди: крылья за героями
    c.move_to(-1500,-330);c.curve_to(-600,-420,600,-420,1500,-330);c.line_to(1500,-270);c.curve_to(600,-330,-600,-330,-1500,-270);c.close_path();fs(c,lin(0,-420,0,-270,[(0,'#ff8a7a'),(1,'#a8141c')]),12);rr(c,-520,-470,1040,200,60);fs(c,lin(0,-470,0,-270,[(0,'#6a3a1c'),(1,'#2a1408')]),11)
def samZ_p(c,t):
    c.move_to(-560,-330);c.curve_to(-560,-60,-300,60,0,60);c.curve_to(300,60,560,-60,560,-330);c.curve_to(300,-290,-300,-290,-560,-330);c.close_path();fs(c,lin(0,-330,0,60,[(0,'#fff2c0'),(.2,'#ffc83a'),(.7,'#e8881a'),(1,'#7a300a')]),13);c.move_to(-540,-250);c.curve_to(-300,-205,300,-205,540,-250);c.set_source_rgb(*hx('#e8323a'));c.set_line_width(24);c.stroke();nadpis(c,'FLYING KOALA',0,-140,70,(.75,.12,.10),(1,.95,.7),.09)
    c.arc(0,-40,210,0,7);c.set_source_rgba(.9,.95,1,.20);c.fill();a=t*43;[(c.save(),c.translate(0,-40),c.rotate(a+i*math.pi),c.move_to(0,-18),c.curve_to(90,-40,190,-26,206,0),c.curve_to(180,22,90,16,0,18),c.close_path(),c.set_source_rgba(.22,.16,.3,.55),c.fill(),c.restore()) for i in(0,1)];c.arc(0,-40,44,0,7);fs(c,'#e8323a',10)
OBL=np.random.default_rng(21).uniform(0,1,(26,6))
def nebo3(t,v=1.,cols=((22,10,62),(110,30,130),(235,80,130),(255,170,110)),hz=.86):   # небо с летящими облаками
    y=np.linspace(0,1,H)[:,None];P=(0,.42,.72,1.);q=np.stack([np.interp(y[:,0]/hz,P,[c[i] for c in cols]) for i in range(3)],1).astype(np.float32);f=np.repeat(q[:,None],W,1)
    def fn(c):
        for a in OBL: x=(a[0]*2700+t*v*(60+260*a[1]))%2700-400;yy=mx(260,1060,a[2]);s=.5+a[1]*1.3;[(c.save(),c.translate(x+(i-2)*90*s,yy+18*s*s_(i*2.1+a[3]*9)),c.scale(1,.5),c.arc(0,0,(80+34*s_(i*1.7+a[4]*7))*s,0,7),c.restore(),c.set_source_rgba(1,.72+.2*a[5],.82,.20+.20*a[1]),c.fill()) for i in range(5)]
    return ov(f,fn)
def telefon(c,w=300,h=560):
    rr(c,-w/2,-h/2,w,h,40);fs(c,'#15131f',12);rr(c,-w/2+18,-h/2+18,w-36,h-36,26);c.set_source_rgb(.05,.04,.1);c.fill()
def kartinka(f,im,x,y,w,h,an=0.,ram=8):                               # кадр в рамке
    s=cv2.resize(im,(int(w),int(h)),interpolation=cv2.INTER_AREA).astype(np.float32);p=np.zeros((int(h)+2*ram+8,int(w)+2*ram+8,4),np.float32);p[4:-4,4:-4]=1.;p[4+ram:4+ram+int(h),4+ram:4+ram+int(w),:3]=s/255;M_=cv2.getRotationMatrix2D((p.shape[1]/2,p.shape[0]/2),-math.degrees(an),1);M_[:,2]+=np.array([x-p.shape[1]/2,y-p.shape[0]/2]);q=cv2.warpAffine(p,M_.astype(np.float32),(W,H),flags=cv2.INTER_LINEAR);return f*(1-q[...,3:])+q[...,:3]*255
def KAD(i,_c={}):                                                   # кадр пробы
    if i not in _c: _c[i]=cv2.imread(GD+'k_new/%04d.jpg'%i)[...,::-1]
    return _c[i]
