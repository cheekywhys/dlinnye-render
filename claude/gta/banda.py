# banda.py — банда: шапки, цепи. Подключать после boj
from boj import *
import film as FM_,core as CO_
for _n,_b in dict(mx=(['#1d1418','#4a3436','#0c080a'],('#7a4a1c','#d89a4a','#3a200c'),('#1f1614','#6a4a34')),pl=(['#d8b46a','#f4dc9c','#a8823c'],('#3a86c8','#a6dcff','#163f68'),('#2a1a12','#7a5434')),tr=(['#1d1418','#4a3436','#0c080a'],('#4f7a2c','#b4d86a','#22380e'),('#1a1214','#5a4438')),za=(['#1a1214','#4a3a36','#0a0708'],('#6a3e18','#c8843c','#30190a'),('#1a1214','#5a4438'))).items():
    CO_.SHEET[_n]=CO_.rd('/home/claude/z/anim2/%s.png'%_n)[...,:3];FM_.BR[_n]=_b;HAT[_n]=('pusto',320,340,.93,-.56)
def bandana(cols,uzel=1):
    c0,c1=cols
    def fn(c,rot):
        c.rotate(rot);c.move_to(-.90,-.46);c.curve_to(-.92,-1.06,-.45,-1.14,0,-1.14);c.curve_to(.45,-1.14,.92,-1.06,.90,-.46);c.curve_to(.5,-.70,-.5,-.70,-.90,-.46);c.close_path();fs(c,lin(-.8,-1.1,.8,-.5,[(0,c0),(1,c1)]),.034)
        for x,y in((-.55,-.80),(-.2,-.92),(.2,-.92),(.55,-.80),(0,-1.04),(-.36,-1.02),(.36,-1.02)): c.new_path();c.arc(x,y,.045,0,7);c.set_source_rgba(1,1,1,.85);c.fill()
        for a in(.35,.75): c.move_to(.86,-.52);c.curve_to(1.05,-.60+a*.1,1.22,-.55+a*.2,1.30,-.50+a*.5);c.line_to(1.16,-.36+a*.45);c.curve_to(1.08,-.42,.98,-.42,.86,-.42);c.close_path();fs(c,c1,.03)
    return fn
def kepka(c,rot):
    c.rotate(rot);c.move_to(-.92,-.50);c.curve_to(-1.10,-1.02,-.50,-1.24,.05,-1.20);c.curve_to(.62,-1.18,1.02,-.92,.92,-.50);c.curve_to(.4,-.74,-.4,-.74,-.92,-.50);c.close_path();fs(c,lin(-.8,-1.2,.8,-.5,[(0,'#8d8f9c'),(.5,'#595b6b'),(1,'#30313e')]),.034)
    for i in range(-4,5): c.move_to(i*.20,-.62);c.curve_to(i*.22,-.9,i*.12,-1.08,i*.05,-1.18);c.set_source_rgba(1,1,1,.16);c.set_line_width(.018);c.stroke()
    c.move_to(-.86,-.52);c.curve_to(-.5,-.76,.5,-.76,.86,-.52);c.curve_to(.62,-.34,-.62,-.34,-.86,-.52);c.close_path();fs(c,lin(0,-.7,0,-.36,[(0,'#6d6f80'),(1,'#262733')]),.034)
def shlyapa_g(c,rot):                                                # гангстерская шляпа
    c.rotate(rot);c.move_to(-.66,-.66);c.curve_to(-.74,-1.30,-.36,-1.44,-.06,-1.30);c.curve_to(.0,-1.26,.0,-1.26,.06,-1.30);c.curve_to(.36,-1.44,.74,-1.30,.66,-.66);c.close_path();fs(c,lin(-.7,-1.3,.7,-.7,[(0,'#4a4458'),(.6,'#211d2c'),(1,'#0e0c16')]),.034)
    c.move_to(-.69,-.84);c.curve_to(-.3,-.98,.3,-.98,.69,-.84);c.line_to(.68,-.64);c.curve_to(.3,-.78,-.3,-.78,-.68,-.64);c.close_path();fs(c,'#e8b028',.024)
    c.move_to(-1.16,-.62);c.curve_to(-.6,-.92,.6,-.92,1.16,-.62);c.curve_to(.7,-.44,-.7,-.44,-1.16,-.62);c.close_path();fs(c,lin(0,-.8,0,-.46,[(0,'#4a4458'),(1,'#14111e')]),.034)
def panama(c,rot):
    c.rotate(rot);c.move_to(-.70,-.66);c.curve_to(-.70,-1.16,-.5,-1.24,0,-1.24);c.curve_to(.5,-1.24,.70,-1.16,.70,-.66);c.close_path();fs(c,lin(-.7,-1.2,.7,-.6,[(0,'#5fd08a'),(1,'#156b45')]),.034)
    c.move_to(-.72,-.78);c.curve_to(-.3,-.90,.3,-.90,.72,-.78);c.line_to(1.06,-.44);c.curve_to(.5,-.66,-.5,-.66,-1.06,-.44);c.close_path();fs(c,lin(0,-.9,0,-.45,[(0,'#3fae70'),(1,'#0f5638')]),.034)
CAPS.update(mx=bandana(('#ff4a4a','#a00c1c')),pl=kepka,tr=shlyapa_g,za=panama)
def tsep(c,X,Y,R,k=1):                                                # золотая цепь снизу шара
    for i in range(-7,8):
        a=math.pi/2+i*.115;c.new_path();c.save();c.translate(X+math.cos(a)*R*.90,Y-R+math.sin(a)*R*.80);c.rotate(a);c.scale(1,.7);c.arc(0,0,R*.075,0,7);c.restore();c.set_source_rgb(*hx('#1a0a12'));c.set_line_width(R*.06);c.stroke_preserve();c.set_source_rgb(*hx('#ffcf3a' if i%2 else '#e89a18'));c.set_line_width(R*.035);c.stroke()
    c.new_path();c.arc(X,Y-R*.20+R*.06,R*.13,0,7);fs(c,'#ffcf3a',R*.035)
SHRAM=lambda c,X,Y,R:(tsep(c,X,Y,R),c.move_to(X+R*.52,Y-R*1.42),c.line_to(X+R*.66,Y-R*1.02),c.set_source_rgb(*hx('#7a1020')),c.set_line_width(R*.035),c.stroke())
