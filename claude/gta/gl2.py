# gl2.py — машины сбоку, дверь банка, ларёк, пончики, рупор, ноутбук
from gl import *
def koleso(c,x,y,r,a):
    c.new_path();c.arc(x,y,r,0,7);fs(c,'#0b0a12',8);c.arc(x,y,r*.66,0,7);fs(c,lin(x-r,y-r,x+r,y+r,[(0,'#f2ecff'),(1,'#6a6286')]),5)
    for i in range(5): q=a+i*1.2566;c.move_to(x,y);c.line_to(x+r*.62*math.cos(q),y+r*.62*math.sin(q));c.set_source_rgb(*hx('#2a2440'));c.set_line_width(r*.15);c.stroke()
    c.arc(x,y,r*.16,0,7);fs(c,'#d9d2f0',4)
def bok_zad(c,t):                                                   # суперкар сбоку, нос вправо: салон и спинки за героями
    c.move_to(-600,-214);c.line_to(-540,-340);c.line_to(-250,-330);c.line_to(330,-300);c.line_to(420,-214);c.close_path();fs(c,lin(0,-340,0,-200,[(0,'#4a1c38'),(1,'#120812')]),9)
    for x in(-330,-120,90): c.move_to(x-70,-220);c.curve_to(x-110,-420,x-60,-450,x-20,-440);c.curve_to(x+10,-430,x+10,-300,x+20,-220);c.close_path();fs(c,lin(0,-440,0,-220,[(0,'#7a3258'),(1,'#1b0a1c')]),8)
def bok_pered(c,t):
    c.move_to(330,-250);c.line_to(196,-420);c.line_to(214,-428);c.line_to(384,-246);c.close_path();fs(c,'#17101c',7);poly(c,[(214,-420),(236,-424),(400,-250),(350,-250)]);c.set_source_rgba(.75,.9,1,.28);c.fill()
    c.move_to(-690,-190);c.curve_to(-690,-262,-640,-276,-560,-284);c.line_to(-420,-262);c.line_to(300,-250);c.curve_to(470,-240,640,-190,706,-104);c.curve_to(716,-70,704,-52,680,-46);c.line_to(-660,-46);c.curve_to(-694,-60,-694,-120,-690,-190);c.close_path();fs(c,lin(0,-284,0,-46,[(0,'#ff8a72'),(.2,'#ff3a40'),(.6,'#cf0f28'),(1,'#6d0218')]),11)
    c.move_to(-430,-236);c.line_to(300,-226);c.curve_to(420,-216,520,-190,600,-150);c.set_source_rgba(1,.88,.8,.75);c.set_line_width(8);c.set_line_cap(1);c.stroke()
    poly(c,[(-420,-170),(-250,-196),(-250,-110),(-390,-96)]);fs(c,'#170a14',7);c.move_to(-210,-232);c.line_to(-180,-70);c.line_to(180,-70);c.line_to(236,-222);c.set_source_rgba(.25,0,.05,.8);c.set_line_width(5);c.stroke();rr(c,-150,-190,70,16,8);fs(c,'#2a0710',4)
    poly(c,[(560,-170),(650,-134),(690,-104),(600,-124)]);fs(c,'#ffffff',7);rr(c,-694,-214,26,70,6);fs(c,'#ff2438',6)
    poly(c,[(-640,-284),(-600,-292),(-560,-372),(-600,-372)]);fs(c,'#17101c',6);poly(c,[(-730,-396),(-470,-388),(-466,-364),(-726,-368)]);fs(c,RED(-396,-364),8)
    rr(c,-640,-60,1290,26,10);fs(c,'#17101c',7)
    for x in(-440,440): c.arc(x,-84,124,math.pi,2*math.pi);c.line_to(x+124,-44);c.line_to(x-124,-44);c.close_path();fs(c,'#0b0610',0);koleso(c,x,-92,92,t*26)
def cop_bok(c,t,lit=1):                                             # полиция сбоку, нос вправо
    poly(c,[(-190,-214),(-130,-330),(120,-330),(230,-206)]);fs(c,lin(0,-330,0,-206,[(0,'#ff9ab0'),(.5,'#5a3a78'),(1,'#1a1838')]),10);c.rectangle(-14,-330,16,124);fs(c,'#0d0c1a',0)
    c.move_to(-400,-190);c.curve_to(-396,-214,-300,-218,-190,-218);c.line_to(230,-212);c.curve_to(330,-200,410,-180,420,-120);c.line_to(416,-52);c.line_to(-404,-52);c.close_path();fs(c,lin(0,-218,0,-52,[(0,'#4a5080'),(1,'#0a0b18')]),10)
    poly(c,[(-180,-206),(180,-202),(160,-66),(-170,-66)]);fs(c,lin(0,-206,0,-66,[(0,'#ffffff'),(1,'#c4c0dc')]),6);c.select_font_face('Anton');c.set_font_size(70);e=c.text_extents('POLICE');c.move_to(-e.width/2-e.x_bearing-4,-108);c.set_source_rgb(*hx('#26348a'));c.show_text('POLICE');c.new_path()
    poly(c,[(372,-166),(412,-146),(416,-112),(380,-120)]);fs(c,'#fffbe0',6);rr(c,-404,-180,20,50,5);fs(c,'#ff2438',5)
    for x in(-262,262): koleso(c,x,-62,64,t*30)
    a=s_(t*21)>0;rr(c,-74,-366,148,38,8);fs(c,'#15131f',8);c.rectangle(-68,-360,64,28);fs(c,'#ff1a2c' if a else '#6a1020',0);c.rectangle(4,-360,64,28);fs(c,'#142a6a' if a else '#1e62ff',0)
def cop_bok_sv(c,t):
    a=s_(t*21)>0;c.arc(-36 if a else 36,-346,60,0,7);c.set_source_rgb(*((1,.05,.12) if a else (.12,.3,1)));c.fill()
def dver(c,a,r=230):                                                # круглая дверь хранилища
    c.save();c.rotate(a);c.arc(0,0,r,0,7);fs(c,lin(-r,-r,r,r,[(0,'#f4f2ff'),(.35,'#a7a4c4'),(.7,'#6a6790'),(1,'#c9c6e0')]),.05*r);c.arc(0,0,r*.80,0,7);fs(c,lin(-r,-r,r,r,[(0,'#7f7ca6'),(.5,'#c9c6e4'),(1,'#5a5780')]),.03*r)
    for i in range(12): q=i*math.pi/6;c.arc(r*.90*math.cos(q),r*.90*math.sin(q),r*.055,0,7);fs(c,'#ffd36a',.02*r)
    for i in range(6): q=i*math.pi/3;c.save();c.rotate(q);rr(c,r*.98,-r*.07,r*.14,r*.14,r*.03);fs(c,'#d9d6ee',.03*r);c.restore()
    for i in range(3): c.save();c.rotate(i*math.pi/3);rr(c,-r*.56,-r*.05,r*1.12,r*.10,r*.05);fs(c,lin(0,-r*.05,0,r*.05,[(0,'#ffe9a0'),(1,'#c98a1c')]),.025*r);c.restore()
    for i in range(6): q=i*math.pi/3;c.arc(r*.56*math.cos(q),r*.56*math.sin(q),r*.07,0,7);fs(c,'#ff4a52',.02*r)
    c.arc(0,0,r*.18,0,7);fs(c,lin(-40,-40,40,40,[(0,'#fff0b8'),(1,'#b87412')]),.03*r);c.select_font_face('Anton');c.set_font_size(r*.24);e=c.text_extents('$');c.move_to(-e.width/2-e.x_bearing,r*.09);c.set_source_rgb(*hx('#5a2f08'));c.show_text('$');c.restore();c.new_path()
GLZ=(('#ff7ac0','#ffd0ea'),('#8a4a24','#c98a5a'),('#7ae0ff','#d8f8ff'),('#ffd24a','#fff2b8'))
def ponchik(c,x,y,r,a=0.,sq=1.,gk=0):
    c.save();c.translate(x,y);c.rotate(a);c.scale(r,r*sq);c.set_fill_rule(1);c.new_path();c.arc(0,0,1,0,7);c.new_sub_path();c.arc(0,0,.30,0,7);fs(c,lin(-1,-1,1,1,[(0,'#ffd79a'),(.5,'#e0953e'),(1,'#8a4a14')]),.07)
    c.new_path()
    for i in range(49): q=i*2*math.pi/48;R=.86+.05*math.sin(q*7)+.03*math.sin(q*11);c.line_to(R*math.cos(q),R*math.sin(q))
    c.close_path();c.new_sub_path();c.arc(0,0,.37,0,7);fs(c,lin(-1,-1,.6,1,[(0,GLZ[gk][1]),(.4,GLZ[gk][0]),(1,GLZ[gk][0])]),.035)
    R_=np.random.default_rng(gk*7+3)
    for i in range(22): q=R_.uniform(0,6.28);w=R_.uniform(.46,.76);c.save();c.translate(w*math.cos(q),w*math.sin(q));c.rotate(R_.uniform(0,3));c.move_to(-.06,0);c.line_to(.06,0);c.set_source_rgb(*hx(('#ffffff','#ffe14a','#4ad0ff','#ff4a5a','#7aff8a')[i%5]));c.set_line_width(.05);c.set_line_cap(1);c.stroke();c.restore()
    c.arc(-.1,-.1,.66,3.5,4.5);c.set_source_rgba(1,1,1,.55);c.set_line_width(.08);c.stroke();c.restore();c.set_fill_rule(0)
def lar(c):                                                         # ларёк с пончиками, низ 0, ширина ±330
    for sg in(-1,1): c.rectangle(sg*270-14,-520,28,520);fs(c,'#f4e8ff',9)
    c.rectangle(-300,-240,600,240);fs(c,lin(0,-240,0,0,[(0,'#ff8ac8'),(1,'#b02a78')]),10)
    for i in range(6): c.rectangle(-290+i*100,-232,50,224);c.set_source_rgba(1,1,1,.28);c.fill()
    rr(c,-330,-270,660,44,10);fs(c,'#fff4d8',9)
    for i in range(5): ponchik(c,-220+i*110,-310,46,.2*i,.8,i%4)
    for i in range(3): ponchik(c,-110+i*110,-372,42,.3*i,.8,(i+2)%4)
    for i in range(8): X=-340+i*85;c.new_path();c.move_to(X+20,-620);c.line_to(X+72,-620) if i<8 else None;c.line_to(X+85,-500);c.arc(X+42.5,-500,42.5,0,math.pi);c.close_path();fs(c,'#ffffff' if i%2 else '#ff4a8a',7)
    ponchik(c,0,-770,165,0,1.,0);rr(c,-210,-690,420,84,16);fs(c,'#3a1050',9);c.select_font_face('Anton');c.set_font_size(66);e=c.text_extents('DONUTS');c.move_to(-e.width/2-e.x_bearing,-624);c.set_source_rgb(*hx('#ffe14a'));c.show_text('DONUTS');c.new_path()
def noutbuk(c,t,mode=0):                                            # ноутбук Индии: карта со стрелкой видна зрителю
    c.save();rr(c,-210,-150,420,270,18);fs(c,lin(-210,-150,210,120,[(0,'#5a5f8a'),(1,'#1c1e36')]),10);rr(c,-188,-130,376,228,8);fs(c,'#0a1430',5)
    c.save();c.rectangle(-186,-128,372,224);c.clip()
    for i in range(-3,6): c.move_to(-190+i*70+(t*40)%70,-130);c.line_to(-260+i*70+(t*40)%70,100);c.move_to(-190,-120+i*46+(t*60)%46);c.line_to(190,-140+i*46+(t*60)%46)
    c.set_source_rgba(.2,.85,.75,.45);c.set_line_width(5);c.stroke();c.restore()
    cl=(1,.88,.2) if mode==0 else ((1,.15,.2) if int(t*8)%2 else (1,.7,.7));pu=1+.08*s_(t*12);c.save();c.scale(pu,pu);c.move_to(-130,-18);c.line_to(-30,-96);c.line_to(-30,-46);c.line_to(120,-46);c.line_to(120,10);c.line_to(-30,10);c.line_to(-30,60);c.close_path();c.set_source_rgb(*cl);c.fill_preserve();c.set_source_rgb(.05,.04,.12);c.set_line_width(9);c.set_line_join(1);c.stroke();c.restore()
    rr(c,-240,116,480,30,12);fs(c,'#8a90bc',8);c.restore()
def rupor(c):                                                       # рупор, раструб вправо
    poly(c,[(-90,-34),(70,-96),(70,96),(-90,34)]);fs(c,lin(0,-96,0,96,[(0,'#ffffff'),(.5,'#d8dcf0'),(1,'#7a80a8')]),9);rr(c,-132,-38,48,76,12);fs(c,'#ff3a48',8);c.save();c.translate(70,0);c.scale(.26,1);c.arc(0,0,98,0,7);c.restore();fs(c,'#ff3a48',9);c.save();c.translate(72,0);c.scale(.20,.78);c.arc(0,0,98,0,7);c.restore();fs(c,'#3a0a18',0);rr(c,-58,30,30,76,10);fs(c,'#2a2d48',7)
def shtraf(c,u):                                                    # квитанция, строчки появляются по мере письма
    c.rectangle(-120,-150,240,300);fs(c,lin(0,-150,0,150,[(0,'#fffdf0'),(1,'#e8dfc8')]),7);c.rectangle(-120,-150,240,64);fs(c,'#ff3a48',6);c.select_font_face('Anton');c.set_font_size(50);e=c.text_extents('TICKET');c.move_to(-e.width/2-e.x_bearing,-99);c.set_source_rgb(1,1,1);c.show_text('TICKET');c.new_path()
    for i in range(3):
        q=min(1,max(0,u*4-i))
        if q>0:
            c.move_to(-92,-50+i*40)
            for k in range(int(26*q)): c.line_to(-92+k*7,-50+i*40+8*s_(k*1.9+i*2))
            c.set_source_rgb(.15,.2,.55);c.set_line_width(6);c.set_line_cap(1);c.stroke()
    if u>.76: c.set_font_size(64);e=c.text_extents('€50');c.move_to(-e.width/2-e.x_bearing,120);c.set_source_rgb(.85,.1,.15);c.show_text('€50');c.new_path()
def linii(f,t,cx,cy,n=46,a=.32,col=(1,1,1)):                        # штрихи скорости от точки схода
    R_=np.random.default_rng(int(t*30))
    def fn(c):
        for _ in range(n): q=R_.uniform(0,6.28);r0=R_.uniform(560,900);l=R_.uniform(80,420);x,y=math.cos(q),math.sin(q)*.75;c.move_to(cx+x*r0,cy+y*r0);c.line_to(cx+x*(r0+l),cy+y*(r0+l));c.set_source_rgba(*col,a*R_.uniform(.3,1));c.set_line_width(R_.uniform(1.5,6));c.stroke()
    return ov(f,fn)
def iskry(f,x,y,t,t0,n=60,k=1.,cols=((1,.9,.5),(1,.6,.2),(1,1,1)),g=900):
    d=t-t0
    if not 0<=d<1.1: return f
    R_=np.random.default_rng(int(t0*97));P=[(R_.uniform(0,6.28),R_.uniform(300,1500)*k,cols[int(R_.integers(len(cols)))],R_.uniform(.4,1.)) for _ in range(n)]
    def fn(c):
        for q,v,cl,l in P:
            if d>l: continue
            X=x+math.cos(q)*v*d;Y=y+math.sin(q)*v*d*.8+g*d*d;e=max(0,d-.045);c.move_to(x+math.cos(q)*v*e,y+math.sin(q)*v*e*.8+g*e*e);c.line_to(X,Y);c.set_source_rgba(*cl,1-d/l);c.set_line_width(9*k*(1-d/l)+2);c.set_line_cap(1);c.stroke()
    return gl(ov(f,fn),fn,24,.9)
def dym(f,x,y,t,t0,n=9,k=1.,col=(.9,.8,.95),D=.9):                    # клубы пыли
    d=t-t0
    if not 0<=d<D: return f
    R_=np.random.default_rng(int(t0*53));u=d/D
    def fn(c):
        for _ in range(n): q=R_.uniform(0,6.28);v=R_.uniform(60,260)*k;r=R_.uniform(40,110)*k*(.5+u);X=x+math.cos(q)*v*u**.6;Y=y+math.sin(q)*v*.5*u**.6-60*k*u;g=cairo.RadialGradient(X,Y,0,X,Y,r);g.add_color_stop_rgba(0,*col,.55*(1-u));g.add_color_stop_rgba(.7,*col,.35*(1-u));g.add_color_stop_rgba(1,*col,0);c.arc(X,Y,r,0,7);c.set_source(g);c.fill()
    return ov(f,fn)
