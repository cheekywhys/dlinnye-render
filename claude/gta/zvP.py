# zvP.py — звук пробы: погоня 0–22.6 + оружейный 22.6–39.6
import sys,json,wave,glob
import pog_t as PT,shop_t as ST_
O2=PT.KON;TT=O2+ST_.KON
AT_={127:2.55,26:4.35,7:6.75,129:9.95,212:11.98,213:14.27,205:20.0};AT_.update({k:v+O2 for k,v in {227:.85,228:4.75,229:7.62,230:9.75,231:13.85}.items()})
DL_={k:(lambda w:w.getnframes()/w.getframerate())(wave.open(glob.glob('/home/claude/gta/v/%03d_*.wav'%k)[0])) for k in AT_}
S_=sorted((a,k,a+DL_[k]) for k,a in AT_.items());[print('НАХЛЁСТ',k,q) for (a,k,e),(b,q,_) in zip(S_,S_[1:]) if b<e+.02]
json.dump(dict(AT=AT_,DL=DL_,R=[['x',0,TT]]),open('/home/claude/gta/vr_pr2.json','w'))
_z=open('/home/claude/gta/zvG.py').read();_h=_z[:_z.index("if GL=='b1':")];_b=_z[_z.index("if GL=='b1':"):];_b=_b[_b.index('\n')+1:_b.index("    mu('G',24.")]
import re;_b=re.sub(r'^    ','',_b,flags=re.M);sys.argv=['zvG.py','pr2'];exec(_h);exec(_b[:_b.index("s1,s2,s3,s4,s5,s6=")])
def steklo(a,g=.4): fx(rev(gls,.6,.25),a,g)
F=lambda w:w if w<14.8 else 14.8+(w-14.82)/.42 if w<15.83 else 17.2+(w-15.83)
HL=json.load(open('/home/claude/gta/pog_dyr.json'));u2,u3,ud,b1=F(PT.UD2),F(PT.UD3),F(PT.UDAR),PT.BUM1
motor(0,14.8,.13,88);fx(eng,.1,.45);sirena(1.0,14.7,.04);[fx(skid,a,.42) for a in(1.2,1.6)];wh(1.1,.6,.3);sirena(1.4,3.2,.03)
OCH(2.7,8.6,.13,.12,2);OCH(3.4,14.3,.10,.14,3);RIC(3.3,14.,.13,16,4)
for i,(t,_) in enumerate(sorted(HL)):
    if t<14.4 and i%2==0: fx(rev(met[:int(.12*SR)],.15,.1),F(t),.16)
steklo(3.5,.3);steklo(4.25,.3);steklo(5.35,.75);fx(rev(met,.4,.2),3.62,.35);fx(rev(met,.4,.2),6.05,.3)
fx(rl[:int(.6*SR)],7.6,.4);wh(8.72,.35,.6,200,2600);BUM(b1,1.6);BUM(b1+.12,.8);[(fx(rev(crash,.5,.2),b1+a,g),bum(b1+a,.6*g,46,5,.8)) for a,g in((1.55,.5),(2.2,.3))];fx(gp,10.55,.5);svist(10.55,.7,.07,1500,700)
for a in(11.2,12.4): wh(a,.4,.3,200,1500)
hn=rev(fil(L('vehicles/ship_horn.wav'),200,None),.3,.2)[:int(.9*SR)];fx(hn,12.35,.30);fx(hn,13.2,.36);fx(skid,13.1,.5);fx(skid,13.7,.35)
bum(ud,1.6,34,3.2,1.5);BUM(ud,1.1);fx(rev(crash,.9,.35),ud,.95);steklo(ud+.05,.8);steklo(ud+.3,.5);[fx(rev(met,.5,.3),ud+.25+i*.17,.30-.02*i) for i in range(8)];wh(ud,1.4,.4,90,500)
motor(17.2,22.6,.10,60);BUM(u2,1.5);BUM(u3,1.3);fx(rev(crash,.6,.3),u2,.6);svist(u3,1.8,.06,500,1100);svist(u3+1.,.9,.05,1100,400);fx(rev(crash,.7,.3),u3+1.93,.85);bum(u3+1.93,.9,42,4,1.);skrip(u3+2.0,1.0,.12,300);fx(rev(met,.6,.3),F(17.95),.45);bip(u3+3.,700,.05,.3)
o=O2;PA=json.load(open('/home/claude/gta/shop_dyr.json'))
steklo(o+.08,.8);steklo(o+.16,.6);[fx(bnc,o+.5+i*.08,.25) for i in range(4)];bum(o+1.4,.7,60,5,.8);fx(rev(wood,.5,.3),o+1.4,.7)
OCH(o+.6,o+5.55,.15,.105,41);OCH(o+5.75,o+11.9,.15,.11,42);OCH(o+.8,o+11.8,.09,.16,43,.7,gp);RIC(o+.8,o+11.8,.12,20,8)
for i,(t,p) in enumerate(PA): fx(rev(wood[:int(.12*SR)],.15,.1),o+t,.12) if i%2 else fx(tick,o+t,.10)
for i,t in ST_.PAD.items(): fx(rev(met,.35,.2),o+t,.28);fx(rev(met,.4,.25),o+t+.75,.34)
for a in(1.75,2.9): steklo(o+a,.45)
for a in(3.15,8.55,10.45): fx(rev(wood,.5,.3),o+a+.2,.5);skrip(o+a,.4,.07,260)
fx(rev(wood,.6,.3),o+3.85,.5);fx(pop,o+2.75,.4);fx(pop,o+8.25,.4);fx(ding,o+8.62,.4);fx(rev(met,.3,.2),o+8.6,.4);fx(gp,o+1.92,.6);fx(gp,o+8.95,.6);svist(o+8.95,.6,.07,1500,700);fx(gp,o+10.42,.6);svist(o+10.42,.7,.07,1500,600)
[fx(rev(met[:int(.1*SR)],.2,.1),o+10.95+i*.14,.3) for i in range(8)];skrip(o+11.05,1.0,.12,150);bum(o+12.35,1.6,34,3.,1.5);BUM(o+12.5,.9)
[(fx(rev(wood,.6,.35),o+12.1+i*.09,.6),bum(o+12.3+i*.12,.4,50,5,.8)) for i in range(9)];fx(rev(sto,1.2,.4),o+12.5,.7);fon_(wind,o+13,o+17,.05);fx(rev(met,.8,.4),o+16.05,.5)
mu('G',24.,.1,17.2,1.6,2800,.3,.05,.15);mu('T',20.,17.2,o,.85,2400,.3,.1,.1);mu('H',30.,o,o+12.0,1.2,2400,.35,.1,.05);mu('O',24.,o+13.3,o+17.,.9,1800,.4,.2,.4)
fin('zv_pr2',duckfx=.66,fo=.2,dr_=.2,lufs=-16.5,mute=mute)
