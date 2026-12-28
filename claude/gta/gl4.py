# gl4.py — катер, крокодил Кевин, вертолёт, мотоциклы, танки, самолёт
from gl3 import *
import gl3
def lodka_zad(c,t,sp=1.):                                           # клетка винта за героями
    c.arc(0,-640,330,0,7);c.set_source_rgba(.75,.85,.95,.14);c.fill()
    for i in range(3): a=t*37*sp+i*2.094;c.save();c.translate(0,-640);c.rotate(a);c.move_to(0,-24);c.curve_to(140,-54,270,-30,306,-6);c.curve_to(270,26,140,24,0,24);c.close_path();c.set_source_rgba(.93,.75,.25,.55 if sp>.5 else .95);c.fill();c.restore()
    for r in(330,240,150,60): c.new_path();c.arc(0,-640,r,0,7);c.set_source_rgb(*hx('#2a2f4a'));c.set_line_width(18 if r==330 else 7);c.stroke()
    for i in range(12): a=i*.5236;c.move_to(60*math.cos(a),-640+60*math.sin(a));c.line_to(330*math.cos(a),-640+330*math.sin(a));c.set_line_width(7);c.stroke()
    rr(c,-500,-420,1000,120,30);fs(c,lin(0,-420,0,-300,[(0,'#5a2f4e'),(1,'#1d0d1c')]),10)
def lodka_pered(c,t):
    c.move_to(-640,-330);c.line_to(640,-330);c.curve_to(650,-200,600,-70,520,-20);c.line_to(-520,-20);c.curve_to(-600,-70,-650,-200,-640,-330);c.close_path();fs(c,lin(0,-330,0,-20,[(0,'#ffd866'),(.16,'#f0a81c'),(.6,'#c4700c'),(1,'#6a3204')]),12)
    rr(c,-660,-352,1320,44,20);fs(c,lin(0,-352,0,-308,[(0,'#fff0b8'),(1,'#d08a1c')]),9);c.move_to(-600,-190);c.line_to(600,-190);c.set_source_rgba(1,1,1,.35);c.set_line_width(12);c.stroke()
    nadpis(c,'SWAMP TOURS',0,-108,86,(.42,.14,.05),(1,.9,.6),.10);[(c.new_path(),c.arc(sg*510,-250,34,0,7),fs(c,'#fffbe0',9)) for sg in(-1,1)]
def volna(c,t,w=760,h=1.):                                          # пена у носа
    for sg in(-1,1):
        for i in range(9): q=(t*1.7+i/9)%1;x=sg*(420+w*.62*q);y=-20-70*h*math.sin(math.pi*q)*(1-q*.3)+60*q;c.new_path();c.arc(x,y,(46-24*q)*h,0,7);c.set_source_rgba(.85,1,.97,.75*(1-q));c.fill()
def ekL(f,t,T_,us,br,au,inn,sp=1.,bag=1,hop=0.,low=0.):                # экипаж катера
    k=T_.k;f=ov(f,on(T_,lodka_zad,t,sp));j=lambda s:3*k*s_(t*(19 if sp>.5 else 3)+s)
    for n,g,u,v,r,ri in(('au',au,-430,-352,158,RIC),('in',inn,440,-352,152,RIC),('us',us,-165,-318,176,RIM),('br',br,170,-318,166,RIM)):
        x,y=T_.p(u,v+low*120+j(u));f=B(f,n,g,t,x,y,r*k,rot=T_.an+.03*s_(t*3+u),h=hop*50*k,S=ST(t+u,1.+sp),**ri)
    f=ov(f,on(T_,lodka_pered,t))
    if bag: X,Y=T_.p(300,-370);f=ov(f,on(T(X,Y,.56*k,.12),meshok,t));b=put(np.zeros((H,W,4),np.float32),KU,X-34*k,Y+44*k,.46*k,.35);f=comp(f,b,.4,6)
    return ov(f,on(T_,volna,t,760,.5+.6*sp))
def kevin(c,op=0.,t=0.,ey=0.,den=0):                                  # голова крокодила, нос влево. op — пасть
    G_=lambda y0,y1:lin(0,y0,0,y1,[(0,'#a4dc5a'),(.5,'#4f9a34'),(1,'#1f5a26')])
    c.save();c.rotate(-.12*op)                                       # нижняя челюсть
    c.save();c.translate(120,30);c.rotate(-.50*op);c.move_to(60,-30);c.curve_to(-160,-26,-380,-10,-452,8);c.curve_to(-470,50,-400,70,-300,70);c.curve_to(-120,86,40,96,90,40);c.close_path();fs(c,lin(0,-30,0,90,[(0,'#e8e08a'),(1,'#7a8a34')]),11)
    if op>.1: c.move_to(40,-26);c.curve_to(-140,-20,-340,-6,-430,8);c.curve_to(-340,22,-140,20,40,8);c.close_path();fs(c,'#c43a5a',5)
    for i in range(8): x=-430+i*56;c.move_to(x,2);c.line_to(x+16,-34);c.line_to(x+36,-2);c.close_path();fs(c,'#fffdf0',5)
    c.restore()
    if den and op<.6: [bill(c,-190+i*52,24+10*s_(t*20+i),.34,.4*(-1)**i,.9) for i in range(5)]
    c.save();c.translate(120,0);c.rotate(.42*op)                       # верхняя
    for i in range(9): x=-440+i*54;c.move_to(x,-4);c.line_to(x+18,36);c.line_to(x+38,-4);c.close_path();fs(c,'#fffdf0',5)
    c.move_to(150,30);c.curve_to(60,0,-300,14,-456,0);c.curve_to(-500,-20,-480,-84,-420,-88);c.curve_to(-300,-70,-200,-92,-120,-110);c.curve_to(-60,-190,60,-190,110,-120);c.curve_to(190,-100,230,-40,230,30);c.close_path();fs(c,G_(-190,30),12)
    for x,y,r in((-300,-58,12),(-220,-70,14),(-150,-60,11),(60,-60,17),(120,-50,14),(-360,-46,10)): c.arc(x,y,r,0,7);c.set_source_rgba(.10,.32,.12,.55);c.fill()
    c.arc(-440,-74,11,0,7);fs(c,'#17351a',0)
    c.arc(-6,-132,50,0,7);fs(c,'#fff6c0',9);c.arc(-6+20*ey-8,-128,20,0,7);fs(c,'#17131f',0);c.arc(-14+20*ey,-138,8,0,7);fs(c,'#ffffff',0);c.move_to(-60,-160);c.curve_to(-30,-196,30,-190,50,-150);c.set_source_rgb(*hx('#1f5a26'));c.set_line_width(20);c.set_line_cap(1);c.stroke()
    for i in range(4): c.move_to(110+i*44,-118+i*28);c.line_to(146+i*40,-158+i*30);c.line_to(156+i*44,-92+i*28);c.close_path();fs(c,'#3a7a2c',7)
    c.restore();c.restore()
def brevno(c,t,gl_=1.):                                             # «бревно» с глазами
    c.move_to(-330,20);c.curve_to(-340,-40,-250,-52,-150,-46);c.curve_to(0,-60,200,-50,320,-30);c.curve_to(350,-10,340,20,320,26);c.close_path();fs(c,lin(0,-60,0,26,[(0,'#7a8a3a'),(1,'#2a3a18')]),10)
    for i in range(9): x=-270+i*66;c.move_to(x,-42);c.line_to(x+18,-66);c.line_to(x+38,-44);c.close_path();fs(c,'#5a6a2a',6)
    for x in(-190,-110): c.arc(x,-62,32,0,7);fs(c,'#fff6c0',8);e=gl_*(0 if (t*.6)%1<.08 else 1);c.save();c.translate(x+8*s_(t*1.7),-60);c.scale(1,max(.08,e));c.arc(0,0,14,0,7);c.restore();fs(c,'#17131f',0)
def vert(c,t,lyzhi=1):                                               # полицейский вертолёт сбоку, нос влево, окно открыто
    poly(c,[(60,-60),(420,-112),(440,-70),(110,40)]);fs(c,'#2b3060',10);poly(c,[(400,-200),(450,-214),(452,-60),(412,-70)]);fs(c,'#3f4688',10);a=t*50;[(c.move_to(430,-140),c.line_to(430+70*math.cos(a+i*1.57),-140+70*math.sin(a+i*1.57)),c.set_source_rgba(.85,.88,1,.6),c.set_line_width(10),c.stroke()) for i in range(4)]
    c.move_to(-260,20);c.curve_to(-262,-120,-130,-170,10,-164);c.curve_to(150,-160,190,-60,160,40);c.curve_to(120,110,-150,116,-214,86);c.curve_to(-250,66,-260,44,-260,20);c.close_path();fs(c,lin(0,-170,0,110,[(0,'#6a74c4'),(.5,'#2c3272'),(1,'#12153a')]),12)
    c.move_to(-244,10);c.curve_to(-236,-96,-150,-142,-86,-146);c.line_to(-80,20);c.close_path();fs(c,lin(-244,-140,-80,20,[(0,'#c8f0ff'),(.5,'#5a86c0'),(1,'#23305e')]),9);rr(c,-56,-138,190,160,26);fs(c,'#141230',10);nadpis(c,'POLICE',30,84,54,(1,1,1),(.07,.08,.22),.10)
    if lyzhi: c.move_to(-190,170);c.curve_to(-230,170,-240,150,-244,140);c.move_to(-190,170);c.line_to(170,170);c.move_to(-110,100);c.line_to(-124,170);c.move_to(90,96);c.line_to(104,170);c.set_source_rgb(*hx('#15131f'));c.set_line_width(15);c.set_line_cap(1);c.stroke()
    rr(c,-20,-226,40,66,8);fs(c,'#23264a',8)
    for i in range(6): a=t*41+i*.14;w=460*math.cos(a);c.move_to(-w,-232);c.line_to(w,-232);c.set_source_rgba(.92,.94,1,.26-.03*i);c.set_line_width(14);c.stroke()
    c.arc(-150,108,30,0,7);fs(c,'#fffbe0',9)
def vertF(f,t,x,y,k,g=None,an=0.,lyzhi=1,luch=None,fl=1):              # вертолёт с Германией в окне; luch — точка, куда светит
    T_=T(x,y,k,an)
    if luch:
        X,Y=T_.p(-150,108);tx,ty=luch;n=np.array([-(ty-Y),tx-X]);n=n/np.hypot(*n)
        def lu(c): poly(c,[(X-n[0]*16*k,Y-n[1]*16*k),(X+n[0]*16*k,Y+n[1]*16*k),(tx+n[0]*330,ty+n[1]*330),(tx-n[0]*330,ty-n[1]*330)]);c.set_source(lin2(X,Y,tx,ty));c.fill()
        f=gl(f,lu,14,1.)
    f=ov(f,on(T_,vert,t,lyzhi))
    if g is not None: X,Y=T_.p(38,16);f=B(f,'de',g,t,X,Y,82*k,rot=an,S=ST(t,.6),rim=(180,210,255),rk=.7)
    return gl(f,lambda c:(c.arc(*T_.p(-150,108),34*k,0,7),c.set_source_rgb(1,.95,.75),c.fill()),40*k+8,1.2)
def lin2(x0,y0,x1,y1): g=cairo.LinearGradient(x0,y0,x1,y1);g.add_color_stop_rgba(0,1,.98,.82,.75);g.add_color_stop_rgba(1,1,.98,.82,.16);return g
def shlyapa(f,x,y,k,an=0.):                                          # шляпа Австралии отдельно
    b=put(np.zeros((H,W,4),np.float32),OD['avstral'],x,y,k,an,(330,290));return comp(f,b,.35,8)
class bez:                                                          # временно снять шапку: with bez('au')
    def __init__(s,n): s.n=n
    def __enter__(s): s.o=HAT[s.n];HAT[s.n]=('pusto',)+tuple(s.o[1:]);s.p=OD['probka'].copy();OD['probka'][...]=0
    def __exit__(s,*a): HAT[s.n]=s.o;OD['probka'][...]=s.p
def bezB(*nn):                                                      # экипаж без кого-то: функция B, которая их пропускает
    s0=g1.B;return lambda f_,n,*a,**k:f_ if n in nn else s0(f_,n,*a,**k)
