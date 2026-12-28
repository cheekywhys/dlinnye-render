# gl3.py — общий набор глав 1б–9: расписание от длины реплик, перекраска, пена, больница
from g1 import *
import g1,gl as GM
import re as _re
SCN=[(int(a),b,c) for a,b,c in _re.findall(r"^(\d+)\. ([^:]+): «(.+?)» —",open(GD+'SCENARIY.md',encoding='utf8').read(),_re.M)] if os.path.exists(GD+'SCENARIY.md') else []
for n,w,x in SCN:                                                   # пока голоса нет — длина по числу букв
    if n not in DL: DL[n]=.55+len(x)*.062;i=np.arange(int(DL[n]*30));V[n]=np.clip(.5+.5*np.sin(i*1.25+n)+.25*np.sin(i*.6),0,1)*np.minimum(1,np.minimum(i,len(i)-i)/2)
PLN=[]
def plan(P):                                                        # [(имя,[пауза, номер реплики, …])] → планы со временем
    t=0.;R=[];PLN[:]=[q for _,L in P for q in L if isinstance(q,int)]
    for nm,L in P:
        t0=t
        for q in L:
            if isinstance(q,int): AT[q]=t;t+=DL[q]
            else: t+=q
        t=round(t*30)/30;R.append((nm,t0,t))
    return R
end=lambda n:AT[n]+DL[n]
def M(n,sat=1.25,li=1.,con=1.05,_c={}):                                # готовое место
    k=(n,sat,li,con)
    if k not in _c:
        p=GD+'bg/m/%s.jpg'%n;p=p if os.path.exists(p) else GD+'t_%s.jpg'%n
        a=cv2.resize(cv2.imread(p)[...,::-1],(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32);g=a.mean(2,keepdims=True);a=g+(a-g)*sat;a=(a-128)*con+128;_c[k]=np.clip(a*li,0,255).astype(np.float32)
    return _c[k].copy()
# ---------- перекраска машин: 0 красная, 1 розовая
CV=dict(car=0.,cop=0.)
_ov=GM.ov
def ov2(f,fn,tint=None):
    q=cai8(fn);a=q[...,3];ys=np.where(a.any(1))[0]
    if len(ys)==0: return f
    xs=np.where(a.any(0))[0];y0,y1,x0,x1=ys[0],ys[-1]+1,xs[0],xs[-1]+1;q=q[y0:y1,x0:x1].astype(np.float32);c=q[...,2::-1]
    if tint and tint[1]>0:
        k=tint[1]
        if tint[0]=='car': m=np.clip((c[...,0]-np.maximum(c[...,1],c[...,2])-22)/40,0,1)[...,None]*k;p=np.stack([c[...,0]*1.02+12,c[...,1]*.8+c[...,0]*.42,c[...,2]*.8+c[...,0]*.62],2)
        else: l=c.mean(2,keepdims=True);m=np.clip((c[...,2:]-c[...,:1]-3)/16,0,1)*k;p=np.concatenate([l*1.5+95,l*.9+45,l*1.1+75],2)*(q[...,3:]/255)
        c=c*(1-m)+np.minimum(p,q[...,3:])*m
    r=f[y0:y1,x0:x1];r*=1-q[...,3:]/255;r+=c;return f
g1.ov=lambda f,fn:ov2(f,fn,('car',CV['car']))
GM.ov=lambda f,fn:ov2(f,fn,('cop',CV['cop']))
ov=_ov;krew=g1.krew;cop=GM.cop
def cvetok(c,x,y,r,a=0.,col='#ffffff'):
    c.save();c.translate(x,y);c.rotate(a)
    for i in range(6): c.save();c.rotate(i*1.047);c.scale(1,.62);c.new_path();c.arc(r*.62,0,r*.42,0,7);c.restore();fs(c,col,r*.09)
    c.new_path();c.arc(0,0,r*.30,0,7);fs(c,'#ffd23a',r*.09);c.restore()
def cvety(c,t=0):
    for x,y,r,a in((-400,-300,44,.2),(-140,-262,30,1.),(10,-330,34,.5),(150,-250,28,.1),(410,-296,46,.8),(-560,-130,34,.4),(560,-124,34,.9),(-250,-118,24,0),(262,-118,24,.3)): cvetok(c,x,y,r,a+.05*s_(t*3+x))
def shch(c,x,w,t,cl=('#ff5aa8','#ffb0dc'),h=1250,wob=0.):             # вращающаяся щётка: ворс волной
    c.save();c.translate(x,0);c.rectangle(-14,-40,28,h);fs(c,'#c8ccdc',5)
    for j in range(38):
        y=-30+j*h/38;ph=t*13+j*.7
        for sg in(-1,1):
            for i in range(3): l=w*(.80+.20*s_(ph+i*1.4+sg));d=26*s_(ph+i);c.move_to(sg*10,y+i*9);c.curve_to(sg*l*.4,y+d*.2+i*9,sg*l*.7,y+22+d*.6+i*9,sg*l,y+34+d+i*9);c.set_source_rgb(*hx(cl[(i+j)%2]));c.set_line_width(15);c.set_line_cap(1);c.stroke()
    c.restore()
def pena(c,P,t,al=1.):                                              # шапки пены: круги с тенью и бликом
    for x,y,r in P: c.new_path();c.arc(x,y+r*.10,r*1.06,0,7);c.set_source_rgba(.55,.62,.86,.55*al);c.fill()
    for i,(x,y,r) in enumerate(P):
        g=cairo.RadialGradient(x-r*.3,y-r*.35,r*.1,x,y,r);g.add_color_stop_rgba(0,1,1,1,al);g.add_color_stop_rgba(.75,.95,.97,1,al);g.add_color_stop_rgba(1,.80,.86,.99,al);c.arc(x,y,r*(1+.04*s_(t*4+i)),0,7);c.set_source(g);c.fill()
def puzyri(f,t,n=26,sd=3,v=1.):
    R_=np.random.default_rng(sd);P=R_.uniform(0,1,(n,5))
    def fn(c):
        for a,b,r,v_,w in P: x=a*W+40*s_(t*1.6+w*9);y=H+60-((t*v*(.10+.18*v_)+b)%1)*(H+140);R=12+46*r;c.new_path();c.arc(x,y,R,0,7);c.set_source_rgba(.8,.92,1,.13);c.fill_preserve();c.set_source_rgba(1,.8,.95,.75);c.set_line_width(3);c.stroke();c.arc(x-R*.35,y-R*.35,R*.18,0,7);c.set_source_rgba(1,1,1,.9);c.fill()
    return ov(f,fn)
def boroda(c,Lx,Ly,R,t,up=0.,top=1,sd=0):                              # пенная борода и шапка пены
    P=[(Lx+R*.80*s_(a)*.92,Ly-R+R*(.38+.44*math.cos(a)*.9)+up*R,R*(.20+.05*s_(i*2+sd))) for i,a in enumerate(np.linspace(-1.25,1.25,9))];pena(c,P,t+sd)
    if top: pena(c,[(Lx+R*q,Ly-R*(2.28-.5*q*q),R*(.24-.05*abs(q)*2)) for q in(-.45,-.15,.18,.46)]+[(Lx,Ly-R*2.52,R*.22)],t+sd)
def polot(c,t,k=1.):                                                # полотенце
    c.save();c.move_to(-95,-20)
    for i in range(9): c.line_to(-95+i*24,-20+6*s_(i*1.5+t*5))
    for i in range(9): c.line_to(97-i*24,190+12*s_(i*1.2+t*4))
    c.close_path();fs(c,lin(-95,0,95,190,[(0,'#ffffff'),(1,'#c4d2f0')]),9)
    for y in(130,152): c.move_to(-94,y+6*s_(t*4));c.line_to(96,y+6*s_(t*4+1));c.set_source_rgb(*hx('#3f6ae0'));c.set_line_width(9);c.stroke()
    c.restore()
def doktor(c,rot):                                                  # колпак врача и лобное зеркало
    c.rotate(rot);c.move_to(-.80,-.60);c.curve_to(-.95,-1.10,-.62,-1.42,0,-1.42);c.curve_to(.62,-1.42,.95,-1.10,.80,-.60);c.curve_to(.4,-.78,-.4,-.78,-.80,-.60);c.close_path();fs(c,lin(-.8,-1.4,.8,-.6,[(0,'#ffffff'),(1,'#b8d8e0')]),.034)
    c.move_to(-.86,-.60);c.curve_to(-.4,-.82,.4,-.82,.86,-.60);c.set_source_rgb(*hx('#23a0a8'));c.set_line_width(.13);c.stroke();c.arc(.24,-.92,.20,0,7);fs(c,lin(.04,-1.1,.44,-.7,[(0,'#ffffff'),(1,'#8fb4c8')]),.034);c.arc(.24,-.92,.06,0,7);fs(c,'#22303c',0)
GM.CAPS['ca']=doktor;OD['k_ca']=OD['k_ca2']=OD['pusto'];HAT['ca']=('pusto',320,340,.93,-.56)
_hero=P_.hero
def hero2(n,*a,**k): r=_hero(n,*a,**k);return r
def halat(c,Lx,Ly,R):                                               # больничный халат на нижней половине + пластырь
    c.save();c.translate(Lx,Ly-R);c.scale(R,R);c.new_path();c.arc(0,0,1.04,.56,math.pi-.56);c.curve_to(-.5,.66,.5,.66,.88,.55);c.close_path();fs(c,lin(-1,0,1,1,[(0,'#e8fbff'),(1,'#9fd0dc')]),.035)
    for x,y in((-.62,.70),(-.3,.78),(.12,.76),(.5,.72),(-.36,.93),(.02,.92),(.34,.90)): c.arc(x,y,.045,0,7);c.set_source_rgb(*hx('#2c9ab0'));c.fill()
    c.move_to(0,.64);c.line_to(-.12,.74);c.move_to(0,.64);c.line_to(.12,.74);c.set_source_rgb(*hx('#2c9ab0'));c.set_line_width(.05);c.stroke();c.restore()
def plastyr(c,Lx,Ly,R):
    c.save();c.translate(Lx+.52*R,Ly-1.28*R);c.rotate(-.5);c.scale(R,R)
    for a in(0,1.57): c.save();c.rotate(a);rr(c,-.26,-.08,.52,.16,.08);fs(c,'#ffcf9a',.028);c.restore()
    c.rectangle(-.07,-.07,.14,.14);fs(c,'#ffe8cc',.015);c.restore()
def schet(c,l,t):                                                   # длинный счёт, l — сколько размотано
    c.move_to(-105,0)
    for i in range(12): c.line_to(-105+8*s_(t*5+i*.5)*i/11,i/11*l)
    for i in range(11,-1,-1): c.line_to(105+8*s_(t*5+i*.5)*i/11,i/11*l)
    c.close_path();fs(c,lin(-105,0,105,0,[(0,'#ffffff'),(1,'#e4e6f2')]),8);c.save();c.clip_preserve() if 0 else None;c.select_font_face('Anton');c.set_font_size(50)
    if l>90: c.set_source_rgb(.10,.60,.66);c.move_to(-48,64);c.show_text('BILL')
    for i in range(int(max(0,(l-110)/42))):
        y=110+i*42;c.move_to(-82,y);c.line_to(-82+60+25*s_(i*2.3),y);c.move_to(30,y);c.line_to(82,y);c.set_source_rgb(.45,.48,.62);c.set_line_width(8);c.stroke()
    c.restore();c.new_path()
def nadpis(c,tx,x,y,s,col=(1,1,1),ob=(.05,.02,.08),w=.16,ce=1):
    c.select_font_face('Anton');c.set_font_size(s);e=c.text_extents(tx);c.move_to(x-(e.width/2+e.x_bearing if ce else 0),y);c.text_path(tx);c.set_source_rgb(*ob);c.set_line_width(s*w);c.set_line_join(1);c.stroke_preserve();c.set_source_rgb(*col);c.fill()
def tablo_n(c,x,y,n,s=46): rr(c,x-112,y-40,224,80,10);fs(c,'#0b0a14',6);nadpis(c,'NOW: %d'%n,x,y+18,s,(1,.55,.12),(.25,.06,.0),.10)
def zagl(f,t,t0,tx,y=905,s=74,T=2.6):                                 # вопрос зрителю
    q=ss(t,t0,t0+.25)*(1-ss(t,t0+T-.25,t0+T))
    return ov(f,lambda c:nadpis(c,tx,960,y+40*(1-q),s*(.8+.2*q),(1,.92,.25))) if q>.02 else f
FL=lambda f,k:f+(255-f)*k
def razmyt(f,s=4): return cv2.resize(cv2.GaussianBlur(cv2.resize(f,(W//2,H//2),interpolation=cv2.INTER_AREA),(0,0),s),(W,H))
def kadr(R,F,hudf):
    import __main__;nm_=os.path.basename(getattr(__main__,'__file__','x')).split('.')[0]
    if nm_ in('g2','g3','g4','g5','g6','g7','g8'): _ns={k:v for k,v in AT.items()};[None for _ in()];json.dump(dict(R=R,AT={str(k):v for q in R for k,v in _ns.items() if k in PLN and q[1]<=v<q[2]},DL={str(k):v for k,v in DL.items()}),open(GD+'vr_%s.json'%nm_,'w'))
    def _x(): pass                                                 # собрать главу: R планы, F функции, hudf(t)→(звёзды, новая, деньги, зрители)
    def frame(t):
        nm,a,b=next((q for q in R if t<q[2]),R[-1]);f=F[nm](t,a,b);f=bloom(f,.36)*(VG_*.45+.55);zv,new,m,live=hudf(t);return tablo(f,t,zv,new,m,live,0)
    return frame
