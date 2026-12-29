# gl.py — герои, машины и предметы «GTA 6: COUNTRYBALLS»
import sys;sys.path.insert(0,'/home/claude/z')
from rez import *
import rez,core
from belee import white
W,H=1920,1080;GD='/home/claude/gta/'
Z0=np.zeros((400,640,4),np.float32);OD['pusto']=Z0
def ldo(n): a=np.array(Image.open('/home/claude/z/anim2/od_%s.png'%n)).astype(np.float32)/255;a[...,:3]*=a[...,3:];return a
for n in('star','perko0','perko1','uho','babochka','pero0','pero1','pero2'): OD[n]=np.zeros((400,200,4),np.float32)
for n in('us','br','de'): HAT[n]=('pusto',320,340,.93,-.56)
HAT['au']=('avstral',330,290,.92,-.70);HAT['in']=('tyurban',310,330,.92,-.60);OD['avstral']=ldo('avstral');OD['tyurban']=ldo('tyurban');OD['pavlin']=ldo('pavlin')
nb_=np.array(Image.open('/home/claude/z/anim2/nude_br.png').convert('RGB')).astype(np.float32)/255;core.SHEET['br']=(np.clip(juicy(np.clip(white(nb_),0,1)),0,1)*255+.5).astype(np.uint8)
hx=lambda h:tuple(int(h[i:i+2],16)/255 for i in(1,3,5))
def lin(x0,y0,x1,y1,st):
    g=cairo.LinearGradient(x0,y0,x1,y1)
    for p,c,*a in st: g.add_color_stop_rgba(p,*hx(c),a[0] if a else 1)
    return g
def poly(c,P):
    c.new_path();[c.line_to(*p) for p in P];c.close_path()
def fs(c,fill,ink=6,col='#150814'):
    (c.set_source(fill) if isinstance(fill,cairo.Pattern) else c.set_source_rgb(*hx(fill)));c.fill_preserve()
    if ink: c.set_source_rgb(*hx(col));c.set_line_width(ink);c.set_line_join(1);c.stroke()
    else: c.new_path()
def rr(c,x,y,w,h,r):
    c.new_path();c.arc(x+w-r,y+r,r,-1.571,0);c.arc(x+w-r,y+h-r,r,0,1.571);c.arc(x+r,y+h-r,r,1.571,3.142);c.arc(x+r,y+r,r,3.142,4.712);c.close_path()
def cai8(fn,w=W,h=H):                                               # рисунок → uint8 RGBA премультипл.
    sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h);c=cairo.Context(sf);fn(c);return np.frombuffer(sf.get_data(),np.uint8).reshape(h,w,4)
def ov(f,fn):                                                       # положить рисунок на кадр (float RGB)
    q=cai8(fn);a=q[...,3];ys=np.where(a.any(1))[0]
    if len(ys)==0: return f
    xs=np.where(a.any(0))[0];y0,y1,x0,x1=ys[0],ys[-1]+1,xs[0],xs[-1]+1;q=q[y0:y1,x0:x1].astype(np.float32);r=f[y0:y1,x0:x1];r*=1-q[...,3:]/255;r+=q[...,2::-1];return f
def gl(f,fn,s=18,k=1.):                                             # свечение: складывается со светом
    sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W//4,H//4);c=cairo.Context(sf);c.scale(.25,.25);fn(c);q=np.frombuffer(sf.get_data(),np.uint8).reshape(H//4,W//4,4)[...,2::-1].astype(np.float32);q=cv2.GaussianBlur(q,(0,0),s/4);f+=cv2.resize(q,(W,H),interpolation=cv2.INTER_LINEAR)*k;return f
def bloom(f,k=.55,thr=165):                                         # мягкое сияние ярких мест всего кадра
    q=cv2.resize(f,(W//4,H//4),interpolation=cv2.INTER_AREA);q=np.clip(q-thr,0,120);return f+cv2.resize(cv2.GaussianBlur(q,(0,0),5)*.8+cv2.GaussianBlur(q,(0,0),18)*.9,(W,H))*k
ss=lambda t,a,b:(lambda u:u*u*(3-2*u))(min(1,max(0,(t-a)/(b-a))));mx=lambda a,b,u:a+(b-a)*u
# ---------- места
class Ulica:                                                        # бесконечная улица из 64 кадров
    def __init__(s,v): s.d=GD+'bg/%s/'%v;s.c={}
    def __call__(s,t,v=30.,ph=0):
        i=int(t*v+ph)%64;p=s.d+'%03d.jpg'%i
        n_=0
        while not os.path.exists(p) and n_<64: i=(i-1)%64;n_+=1;p=s.d+'%03d.jpg'%i
        if n_>=64: p=GD+'zapas.jpg'
        if i not in s.c:
            if len(s.c)>70: s.c.clear()
            s.c[i]=cv2.imread(p)[...,::-1].copy()
        return cv2.resize(s.c[i],(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
def zf(f,z,cx,cy,an=0.):                                            # наезд на готовый фон
    M=cv2.getRotationMatrix2D((cx,cy),an,z);M[:,2]+=np.array([960-cx,540-cy]);return cv2.warpAffine(f,M.astype(np.float32),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def puddle(f,fn_f,gy,k=.33,wob=0.):                                 # отражение нижней части кадра в мокрой дороге
    g=int(gy)
    if g>=H-4 or g<20: return f
    return f
# ---------- шапки
def shapka(cols):
    c0,c1,c2=cols
    def fn(c,rot):
        c.rotate(rot);c.scale(1,1)
        c.move_to(-.86,-.56);c.curve_to(-.86,-1.16,-.42,-1.30,0,-1.30);c.curve_to(.42,-1.30,.86,-1.16,.86,-.56);c.close_path();fs(c,lin(-.8,-1.2,.8,-.5,[(0,c0),(.5,c1),(1,c2)]),.034)
        for i in range(-6,7): c.move_to(i*.125,-.58);c.curve_to(i*.135,-.9,i*.09,-1.15,i*.03,-1.27);c.set_source_rgba(0,0,0,.30);c.set_line_width(.022);c.stroke()
        c.move_to(-.92,-.50);c.curve_to(-.96,-.66,-.90,-.74,-.82,-.76);c.curve_to(-.4,-.92,.4,-.92,.82,-.76);c.curve_to(.90,-.74,.96,-.66,.92,-.50);c.curve_to(.4,-.68,-.4,-.68,-.92,-.50);c.close_path();fs(c,lin(0,-.9,0,-.5,[(0,c0),(1,c1)]),.034)
        for i in range(-10,11): X=i*.085;c.move_to(X,-.80+.10*X*X*1.2-.03);c.line_to(X*1.03,-.655+.16*X*X);c.set_source_rgba(0,0,0,.28);c.set_line_width(.02);c.stroke()
    return fn
def furazhka(c,rot):                                                # фуражка шефа полиции
    c.rotate(rot)
    c.move_to(-.80,-.72);c.curve_to(-1.22,-.98,-1.18,-1.30,-.66,-1.36);c.curve_to(-.2,-1.46,.2,-1.46,.66,-1.36);c.curve_to(1.18,-1.30,1.22,-.98,.80,-.72);c.close_path();fs(c,lin(-1,-1.4,1,-.7,[(0,'#4b63c8'),(.45,'#26348a'),(1,'#121a4c')]),.036)
    c.move_to(-.9,-1.14);c.curve_to(-.4,-1.30,.3,-1.32,.7,-1.24);c.set_source_rgba(.75,.82,1,.35);c.set_line_width(.06);c.set_line_cap(1);c.stroke()
    c.move_to(-.80,-.74);c.curve_to(-.4,-.92,.4,-.92,.80,-.74);c.line_to(.82,-.54);c.curve_to(.4,-.72,-.4,-.72,-.82,-.54);c.close_path();fs(c,'#0c1030',.03)
    for j in range(2):
        for i in range(-7,8):
            X=i*.107;y=-.83+.135*X*X/.65*1.35+j*.085
            if (i+j)%2: c.rectangle(X-.05,y,.10,.08);c.set_source_rgb(.96,.96,1);c.fill()
    c.move_to(-.80,-.55);c.curve_to(-.5,-.74,.5,-.74,.80,-.55);c.curve_to(.62,-.36,-.62,-.36,-.80,-.55);c.close_path();fs(c,lin(0,-.72,0,-.38,[(0,'#2a2d48'),(.5,'#090a16'),(1,'#3a4066')]),.034)
    c.new_path()
    for i in range(16): a=-1.571+i*math.pi/8;q=.175 if i%2==0 else .115;c.line_to(q*math.cos(a),-1.10+q*math.sin(a))
    c.close_path();fs(c,lin(-.15,-1.25,.15,-.95,[(0,'#fff3a8'),(.5,'#ffc93a'),(1,'#b87412')]),.026);c.arc(0,-1.10,.055,0,7);fs(c,'#26348a',.018)
def shapka_us(c,rot,_f=shapka(('#6a6484','#322d42','#14111d'))):      # шапка США: на ней с первого кадра маленькая камера с красным огоньком (разгадка ролика)
    c.save();_f(c,rot);c.restore();c.save();c.rotate(rot);c.translate(.36,-.84);rr(c,-.16,-.105,.32,.215,.05);fs(c,'#23263c',.026);c.arc(-.04,0,.07,0,7);fs(c,'#8fd0ff',.02);c.arc(.10,-.04,.036,0,7);fs(c,'#ff1a2c',.010);c.restore()
CAPS=dict(us=shapka_us,br=shapka(('#ffa646','#e8691e','#93350f')),de=furazhka)
def B(f,n,g,t,x,y,r,rot=0.,h=0.,sq=0.,rim=(255,120,150),rk=.75,tn=(1.04,.97,1.0),dk=1.,hands=(),S=None,post=None,capj=0.):
    """шар героя: наряд ролика, тёплый неон по краю. capj — подлёт шапки"""
    def po(c,Lx,Ly,R):
        fn=CAPS.get(n)
        if fn:
            c.save();wx=1/max(.45,1-sq)**.6;c.translate(Lx,Ly-R*(1-sq));c.rotate(rot);c.scale(R*wx,R*(1-sq));c.translate(g.get('yaw',0)*.10,-capj);fn(c,.12*g.get('yaw',0)+(S or {}).get('hat',0)*.12);c.restore()
        if post: post(c,Lx,Ly,R)
    return PUT(f,LY(n,g,t,x,y,r,h=h,sq=sq,rot=rot,hands=hands,S=S,post=po),rim=rim,rk=rk,tn=tn,dk=dk,r=r)
# ---------- красный суперкар, вид спереди (координаты обложки: низ 0, ширина ±640)
RED=lambda y0,y1:lin(0,y0,0,y1,[(0,'#ff6a5e'),(.35,'#f0162a'),(1,'#8a0420')])
def car_zad(c,t,sp=1.):                                             # всё, что за героями
    for sg in(-1,1):
        c.save();c.scale(sg,1);c.rectangle(392,-206,190,200);fs(c,lin(392,0,582,0,[(0,'#050409'),(.6,'#1a1622'),(1,'#050409')]),10)
        for q in range(6): y=-206+((q*36+t*900*sp)%212);c.move_to(400,y);c.line_to(576,y+8);c.set_source_rgba(.6,.5,.7,.35);c.set_line_width(5);c.stroke()
        poly(c,[(300,-440),(500,-420),(610,-330),(620,-210),(300,-210)]);fs(c,RED(-440,-210),10);c.restore()
    poly(c,[(-640,-560),(-610,-592),(610,-592),(640,-560),(640,-528),(-640,-528)]);fs(c,RED(-592,-528),9)
    for sg in(-1,1): poly(c,[(sg*500,-530),(sg*540,-530),(sg*520,-420),(sg*470,-420)]);fs(c,'#17101c',7)
    poly(c,[(-440,-500),(440,-500),(470,-360),(-470,-360)]);fs(c,lin(0,-500,0,-360,[(0,'#3a1830'),(1,'#120812')]),9)
def car_kresla(c):
    for sg in(-1,1): c.move_to(sg*200-120,-360);c.curve_to(sg*200-130,-560,sg*200-70,-630,sg*200,-630);c.curve_to(sg*200+70,-630,sg*200+130,-560,sg*200+120,-360);c.close_path();fs(c,lin(0,-630,0,-370,[(0,'#6e2c4e'),(1,'#1b0a1c')]),9)
def car_pered(c,t,st=0.,fon=1.):                                    # стекло, руль, капот, морда. st — поворот руля
    poly(c,[(-470,-372),(-392,-450),(392,-450),(470,-372)]);c.set_source_rgba(.75,.88,1,.14);c.fill_preserve();c.set_source_rgb(*hx('#17101c'));c.set_line_width(13);c.set_line_join(1);c.stroke()
    for x0 in(-300,-250,120): x0+=30*s_(t*2.1);poly(c,[(x0,-376),(x0+50,-444),(x0+84,-444),(x0+34,-376)]);c.set_source_rgba(1,1,1,.20);c.fill()
    for w,cl in((24,'#120c16'),(8,'#6a5a78')):
        c.save();c.translate(-206,-392);c.scale(1,.55);c.rotate(st);c.arc(0,0,104,math.pi,2*math.pi);c.restore();c.set_source_rgb(*hx(cl));c.set_line_width(w);c.stroke()
    poly(c,[(-480,-384),(480,-384),(606,-258),(470,-206),(-470,-206),(-606,-258)]);fs(c,lin(0,-384,0,-200,[(0,'#ffb08a'),(.16,'#ff4a48'),(.6,'#e4122a'),(1,'#a00624')]),10)
    for i in range(3):                                              # неон улицы бежит по капоту
        u=(t*1.5+i/3)%1;y=-384+178*u;w=mx(480,470,u)+100*math.sin(math.pi*u);c.move_to(-w*.9,y);c.line_to(w*.9,y);c.set_source_rgba(*((1,.75,.85),(.6,.95,1),(1,.85,.5))[i],.30*math.sin(math.pi*u)*fon);c.set_line_width(5+13*u);c.stroke()
    for sg in(-1,1):
        c.save();c.scale(sg,1);poly(c,[(60,-378),(128,-378),(214,-222),(96,-222)]);c.set_source(lin(0,-378,0,-222,[(0,'#6a0418'),(1,'#d01028')]));c.fill()
        poly(c,[(180,-352),(300,-352),(372,-276),(262,-276)]);fs(c,'#170a14',7)
        for q in range(3): c.move_to(204+q*22,-338+q*22);c.line_to(306+q*20,-338+q*22);c.set_source_rgb(*hx('#5a2036'));c.set_line_width(6);c.stroke()
        c.move_to(486,-380);c.line_to(600,-262);c.set_source_rgba(1,.9,.8,.85);c.set_line_width(7);c.stroke();c.restore()
    poly(c,[(-606,-258),(-470,-212),(470,-212),(606,-258),(640,-150),(600,-52),(-600,-52),(-640,-150)]);fs(c,lin(0,-258,0,-52,[(0,'#ff3a40'),(.45,'#cf0f28'),(1,'#6d0218')]),10)
    poly(c,[(-210,-168),(210,-168),(262,-70),(-262,-70)]);fs(c,'#0f0812',8)
    for q in range(4): w=212+q*13;c.move_to(-w,-146+q*22);c.line_to(w,-146+q*22);c.set_source_rgb(*hx('#4a2a44'));c.set_line_width(5);c.stroke()
    for sg in(-1,1):
        c.save();c.scale(sg,1);poly(c,[(306,-150),(560,-176),(588,-120),(540,-72),(330,-72)]);fs(c,'#0f0812',8);poly(c,[(322,-234),(470,-206),(596,-238),(584,-196),(462,-176),(350,-196)]);fs(c,'#17101c',8)
        k='#ffffff' if fon else '#8a8fa8';poly(c,[(348,-222),(470,-198),(582,-224),(576,-208),(468,-184),(362,-204)]);fs(c,k,0);poly(c,[(440,-196),(476,-194),(500,-150),(478,-150)]);fs(c,'#dff6ff' if fon else '#7d86a0',0);c.restore()
    poly(c,[(-620,-60),(620,-60),(650,-26),(560,-10),(-560,-10),(-650,-26)]);fs(c,lin(0,-60,0,-10,[(0,'#3a2c40'),(1,'#0b0810')]),9)
    rr(c,-92,-206,184,46,6);fs(c,lin(0,-206,0,-160,[(0,'#ffffff'),(1,'#ffd9ec')]),7);c.select_font_face('Anton');c.set_font_size(38);e=c.text_extents('B4LLS');c.move_to(-e.width/2-e.x_bearing,-170);c.set_source_rgb(*hx('#2a1050'));c.show_text('B4LLS');c.new_path()
def fary(c):
    for sg in(-1,1): c.save();c.scale(sg,1);poly(c,[(348,-222),(470,-198),(582,-224),(576,-208),(468,-184),(362,-204)]);c.set_source_rgb(.75,.93,1);c.fill();c.restore()
class T:                                                            # система координат машины на экране
    def __init__(s,x,y,k,an=0.): s.x,s.y,s.k,s.an=x,y,k,an
    def __call__(s,c): c.translate(s.x,s.y);c.rotate(s.an);c.scale(s.k,s.k)
    def p(s,u,v): u*=s.k;v*=s.k;return s.x+u*math.cos(s.an)-v*math.sin(s.an),s.y+u*math.sin(s.an)+v*math.cos(s.an)
def on(T_,fn,*a,**k):
    def q(c): c.save();T_(c);fn(c,*a,**k);c.restore()
    return q
def meshok(c,fl=0.):                                                # мешок с деньгами
    for q,(X,Y,A_) in enumerate(((-64,-120,-.5),(-18,-150,-.12),(34,-146,.2),(74,-112,.6))): c.save();c.translate(X,Y);c.rotate(A_+.12*s_(fl*9+q));c.rectangle(-40,-46,80,100);fs(c,lin(0,-46,0,54,[(0,'#c8ffb0'),(1,'#3fae5a')]),7);c.arc(0,-8,18,0,7);c.set_source_rgb(*hx('#1f7a3c'));c.set_line_width(6);c.stroke();c.restore()
    c.move_to(-96,-92);c.curve_to(-180,-20,-172,120,-60,132);c.curve_to(0,140,60,140,96,126);c.curve_to(190,96,170,-30,96,-92);c.curve_to(40,-66,-40,-66,-96,-92);c.close_path();fs(c,lin(-150,-90,150,130,[(0,'#f3d9a0'),(.5,'#c99652'),(1,'#7a4a24')]),10)
    c.set_font_size(170);c.select_font_face('Anton');e=c.text_extents('$');c.move_to(-e.width/2-e.x_bearing,88);c.set_source_rgb(*hx('#1f8a40'));c.show_text('$');c.new_path()
def bill(c,x,y,k,an,sq):
    c.save();c.translate(x,y);c.rotate(an);c.scale(k,k*sq);c.move_to(-100,-44);c.curve_to(-40,-70,30,-22,100,-48);c.line_to(100,42);c.curve_to(30,68,-40,20,-100,46);c.close_path();fs(c,lin(-100,0,100,0,[(0,'#7fe08a'),(.5,'#d4ffc0'),(1,'#5cc276')]),7,'#0f3a20');c.arc(0,-2,24,0,7);c.set_source_rgb(*hx('#1f8a46'));c.set_line_width(7);c.stroke();c.rectangle(-80,-28,30,12);c.rectangle(50,14,30,12);c.fill();c.restore()
_br=np.random.default_rng(5);BL=_br.uniform(0,1,(60,8))
def dengi(c,t,x0,y0,n=16,sx=1.,mode='pered',k0=1.,v=1.):            # деньги летят из мешка: 'pered' — назад к полиции, 'k' — в камеру
    for i in range(n):
        q=BL[i%60];u=(t*(.42+.25*q[0])*v+q[1])%1
        if mode=='pered': X=x0+(q[2]-.35)*900*u*sx;Y=y0-(260+240*q[3])*math.sin(math.pi*min(1,u*1.1))*.8-120*u;K=mx(.42,.10,u)*k0
        else: X=x0+(q[2]-.5)*2100*u**1.6;Y=y0+(q[3]-.55)*1500*u**1.6;K=mx(.2,1.25,u**1.7)*k0
        bill(c,X,Y,K,q[4]*6+t*(2+4*q[5])*(1 if q[6]>.5 else -1),.35+.6*abs(s_(t*(3+3*q[7])+i)))
# ---------- полицейская машина спереди. otkr — видно водителя за стеклом
def cop_niz(c,t,otkr=0):
    Bc=lin(0,-190,0,0,[(0,'#3a3f66'),(1,'#0a0b18')])
    for sg in(-1,1): rr(c,sg*175-34,-70,68,74,8);fs(c,'#0b0a12',8)
    poly(c,[(-130,-292),(130,-292),(178,-180),(-178,-180)]);fs(c,lin(0,-292,0,-180,[(0,'#5c3a62'),(.6,'#2a2044'),(1,'#141230')]) if otkr else lin(0,-292,0,-180,[(0,'#ff9ab0'),(.5,'#5a3a78'),(1,'#1a1838')]),0 if otkr else 10)
def cop_verh(c,t,otkr=0,mig=1):
    Bc=lin(0,-190,0,0,[(0,'#4a5080'),(1,'#0a0b18')])
    if otkr:
        for x0 in(-60,40): poly(c,[(x0,-190),(x0+44,-286),(x0+66,-286),(x0+22,-190)]);c.set_source_rgba(1,1,1,.13);c.fill()
        poly(c,[(-130,-292),(130,-292),(178,-180),(-178,-180)]);c.set_source_rgb(*hx('#0d0c1a'));c.set_line_width(13);c.set_line_join(1);c.stroke()
    c.move_to(-214,-60);c.curve_to(-222,-150,-200,-184,-150,-190);c.line_to(150,-190);c.curve_to(200,-184,222,-150,214,-60);c.close_path();fs(c,Bc,10)
    poly(c,[(-120,-188),(120,-188),(150,-120),(-150,-120)]);fs(c,lin(0,-188,0,-120,[(0,'#ffffff'),(1,'#c9c6de')]),6)
    c.select_font_face('Anton');c.set_font_size(44);e=c.text_extents('POLICE');c.move_to(-e.width/2-e.x_bearing,-137);c.set_source_rgb(*hx('#26348a'));c.show_text('POLICE');c.new_path()
    rr(c,-222,-66,444,48,14);fs(c,'#1b1c34',9);rr(c,-96,-104,192,44,6);fs(c,'#0b0a14',7);rr(c,-60,-54,120,26,4);fs(c,'#f3f0ff',5)
    for sg in(-1,1): c.save();c.translate(sg*160,-108);c.scale(1.5,1);c.arc(0,0,24,0,7);c.restore();fs(c,'#fffbe0',7)
    a=mig and s_(t*21)>0;rr(c,-104,-326,208,36,8);fs(c,'#15131f',8)
    for X,on_,cl,hi,of in((-98,a,'#ff1a2c','#ffd8d0','#6a1020'),(6,mig and not a,'#1e62ff','#d6e8ff','#142a6a')): c.rectangle(X,-322,92,28);fs(c,cl if on_ else of,0);c.rectangle(X+16,-314,60,11);fs(c,hi if on_ else cl,0)
def cop_svet(c,t):
    a=s_(t*21)>0
    for X,cl,r in((-54 if a else 54,(1,.05,.12) if a else (.12,.3,1),60),(-160,(1,.93,.75),30),(160,(1,.93,.75),30)): c.new_path();c.arc(X,-308 if abs(X)<100 else -108,r,0,7);c.set_source_rgb(*cl);c.fill()
def cop(f,t,x,y,k,an=0.,ph=0.,wob=1.):
    if k<=.02 or x<-400*k or x>W+400*k: return f
    y+=wob*4*k*s_(t*31+ph);T_=T(x,y,k,an+.012*s_(t*9+ph));f=shad(f,[(x,y,250*k,30*k,.7)]);f=ov(f,on(T_,lambda c:(cop_niz(c,t),cop_verh(c,t+ph))));f=gl(f,on(T_,cop_svet,t+ph),40*k+10,.75);return gl(f,on(T_,cop_svet,t+ph),130*k+24,.8)
# ---------- огни на лице от мигалок
def migalka(f,t,k=.10):
    a=s_(t*21);g=np.array([255,40,60],np.float32)*max(0,a)+np.array([40,90,255],np.float32)*max(0,-a);return f+g*k*(.5+.5*f.mean(2,keepdims=True)/255)
# ---------- табло игры
def zvezda(c,x,y,r,rot=0.):
    c.new_path()
    for i in range(10): a=-math.pi/2+i*math.pi/5+rot;q=r if i%2==0 else r*.46;c.line_to(x+q*math.cos(a),y+q*math.sin(a))
    c.close_path()
def tablo(f,t,zv,new,money,live,tn,vis=1.):                         # zv звёзд горит, new — секунда появления новой, live — зрителей
    def fn(c):
        c.select_font_face('Anton')
        for i in range(5):
            x=1806-i*66;y=92;lit=i<zv;d=t-new;last=i==zv-1;pu=1+1.1*math.exp(-max(0,d)*7)*(d>=0) if last else 1
            zvezda(c,x+3,y+4,30*pu);c.set_source_rgba(0,0,0,.45);c.fill();zvezda(c,x,y,29*pu)
            if lit and not(last and 0<=d<1.6 and int(d*9)%2): c.set_source_rgb(1,1,1) if int(t*2.4)%4 else c.set_source_rgb(1,.92,.55)
            else: c.set_source_rgba(.75,.72,.90,.30)
            c.fill_preserve();c.set_source_rgba(.06,.03,.10,.9);c.set_line_width(4.5);c.set_line_join(1);c.stroke()
        s='${:,}'.format(int(money));c.set_font_size(58);e=c.text_extents(s);X=1836-e.width-e.x_bearing;Y=194;c.move_to(X,Y);c.text_path(s);c.set_source_rgba(.03,.10,.05,.95);c.set_line_width(11);c.set_line_join(1);c.stroke_preserve();c.set_source(lin(0,Y-50,0,Y,[(0,'#d4ffb8'),(1,'#4fd36a')]));c.fill()
        # значок эфира: все думают, что это украшение
        rr(c,100,62,132,56,12);c.set_source_rgba(.92,.06,.16,.95);c.fill();c.arc(126,90,9*(1+.18*s_(t*5)),0,7);c.set_source_rgb(1,1,1);c.fill();c.set_font_size(38);c.move_to(146,104);c.show_text('LIVE');c.new_path()
        c.set_font_size(34);rr(c,240,62,max(118,c.text_extents('{:,}'.format(int(live))).width+74),56,12);c.set_source_rgba(.04,.03,.09,.62);c.fill();c.save();c.translate(270,90);c.scale(1,.62);c.arc(0,0,17,0,7);c.restore();c.set_source_rgb(1,1,1);c.set_line_width(4);c.stroke();c.arc(270,90,6,0,7);c.fill();c.set_font_size(34);c.move_to(296,103);c.show_text('{:,}'.format(int(live)));c.new_path()
    return ov(f,fn)
# ---------- голоса: свои, а пока их нет — подставные огибающие нужной длины
DL={1:1.4,2:1.9,3:1.6,4:3.1,5:.8,6:1.2,7:1.8,8:1.6,9:1.0,10:2.0,11:2.7,12:1.4,13:3.0};V.clear()
def golosa():
    p=GD+'v/lines.json'
    if os.path.exists(p):
        for l in json.load(open(p,encoding='utf8'))['lines']:
            w_=wave.open(GD+'v/'+l['file']);a_=np.frombuffer(w_.readframes(w_.getnframes()),np.int16).astype(np.float32)/32768;k_=w_.getframerate()//30;m_=len(a_)//k_;e_=np.sqrt((a_[:m_*k_].reshape(m_,k_)**2).mean(1));V[l['n']]=np.clip(np.convolve(e_,[.25,.5,.25],'same')/(np.percentile(e_,92)+1e-6),0,1);DL[l['n']]=m_/30
    else:
        for n,d in DL.items(): i=np.arange(int(d*30));V[n]=np.clip(.5+.5*np.sin(i*1.25+n)+.25*np.sin(i*.6),0,1)*np.minimum(1,np.minimum(i,len(i)-i)/2)
golosa()
if os.path.exists(GD+'v/net.json'):                                     # ещё не записанные реплики: рот шевелится примерно
    for n_,d_ in json.load(open(GD+'v/net.json')).items():
        i_=np.arange(int(d_*30));V[int(n_)]=np.clip(.5+.5*np.sin(i_*1.25)+.25*np.sin(i_*.6),0,1)*np.minimum(1,np.minimum(i_,len(i_)-i_)/2);DL[int(n_)]=d_
