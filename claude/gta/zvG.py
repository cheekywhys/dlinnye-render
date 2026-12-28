# zvG.py <глава> — звук главы по её расписанию vr_<глава>.json
import sys;sys.path.insert(0,'/home/claude/zv');GL=sys.argv[1];sys.argv=['x']
import lib,os,json,shutil
import scipy.signal as ssg
GV='/home/claude/gta/v/';VZ='/home/claude/gta/vz/';os.makedirs(VZ,exist_ok=True);J=json.load(open('/home/claude/gta/vr_%s.json'%GL));RUP={46,78}
L_=json.load(open(GV+'lines.json',encoding='utf8'))['lines'];AT={int(k):v for k,v in J['AT'].items()};mine=[dict(l,ch=9) for l in L_ if l['n'] in AT]
for l in mine:
    if l['n'] in RUP:
        import wave,numpy as np
        w=wave.open(GV+l['file']);r_=w.getframerate();x=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768;w.close();x=ssg.sosfilt(ssg.butter(4,[480,3200],'band',fs=r_,output='sos'),x);x=np.tanh(x/np.abs(x).max()*3.2)*.6;x=ssg.sosfilt(ssg.butter(2,4200,fs=r_,output='sos'),x);w=wave.open(VZ+l['file'],'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(r_);w.writeframes((x*32767).astype(np.int16).tobytes());w.close()
    else: shutil.copy(GV+l['file'],VZ+l['file'])
json.dump({'lines':mine},open(VZ+'lines.json','w'));lib.VO=VZ
from lib import *
lib.OUT='/home/claude/gta/';S={n:(a,b) for n,a,b in J['R']};T=J['R'][-1][2];DLV={int(k):v for k,v in J['DL'].items()};e=lambda n:AT[n]+DLV[n]
TIH={39,45,36,34,38,40,57}
init(T,9,AT,{0:.05,**{n:.14 for n in(30,31,32,33,34,35,36,37,46,78,50,51)}},{**{n:1.0 for n in AT},**{28:1.4,109:1.6,110:1.5,96:1.5,88:1.2,87:1.2,47:1.3,67:1.35,73:1.3,113:1.25,132:1.3,95:1.2,36:1.1},**{n:.82 for n in TIH if n in AT}})
F=lambda f:L(f)
eng,skid,crash,wood,pop,score,ko,bnc,coin,stamp,cric,splash,snap,plane,moto,tankr,ocean,wind,cheer,gasp,ding,whis,spark,fanf,cough=[F(f) for f in('vehicles/car_engine_rev.wav','vehicles/car_skid.wav','vehicles/car_crash_cartoon.wav','impacts/wood_break.wav','ui/notification_pop.wav','ui/score_up.wav','impacts/ko_stars_ring.wav','impacts/bounce_rubber.wav','heroes/coins_throw.wav','ui/elimination_stamp.wav','nature/night_crickets_loop.wav','impacts/body_fall_water_splash.wav','jungle/croc_snap.wav','jungle/plane_drone.wav','vehicles/motorbike_rev.wav','vehicles/tank_rumble.wav','nature/ocean_waves_loop.wav','nature/wind_loop.wav','crowd/crowd_cheer_big.wav','crowd/crowd_gasp.wav','crowd/bell_ding_boxing.wav','crowd/stadium_whistle.wav','ui/rare_item_sparkle.wav','crowd/victory_fanfare_short.wav','ui/notification_pop.wav')]
def motor(a,b,g,f0=74,sw=.10):
    n=int((b-a)*SR);q=np.arange(n)/SR;f=f0*(1+sw*np.sin(q*2.3)+.05*np.sin(q*5.1));ph=2*np.pi*np.cumsum(f)/SR;x=sum(np.sin(ph*k+k)/k**.8 for k in(1,2,3,4,6,8))*(1+.25*np.sin(ph*.5));x=fil(x+.5*nois(b-a,90,700,7),50,1300);fx(x/np.abs(x).max()*np.minimum(1,q/.10)*np.minimum(1,(b-a-q)/.12),a,g)
def sirena(a,b,g,ph=0.,sp=.33):
    n=int((b-a)*SR);q=np.arange(n)/SR;f=780+330*np.sin(2*np.pi*sp*q+ph);x=np.sin(2*np.pi*np.cumsum(f)/SR);x=fil(np.tanh(2.2*x),350,2300);fx(rev(x*np.minimum(1,q/.25)*np.minimum(1,(b-a-q)/.25),.8,.35)[:n],a,g)
def svist(a,d,g,f0,f1): n=int(d*SR);q=np.arange(n)/SR;fx(np.sin(2*np.pi*np.cumsum(np.linspace(f0,f1,n))/SR)*np.sin(np.pi*q/d)**.7,a,g)
def fon_(x,a,b,g,fi=.3): n=int((b-a)*SR);y=loop(x,n)*np.minimum(1,np.arange(n)/SR/fi)*np.minimum(1,(n-np.arange(n))/SR/fi);fx(y,a,g)
MF={'G':'Racecar - The Grey Room _ Density & Time','T':'Rotator - The Grey Room _ Density & Time','R':'Radar - The Grey Room _ Density & Time','D':'Death Duel - Alex Jones _ Xander Jones','Y':'You Know Me - Jeremy Black','O':'Toys Are Us - Blue Deer Studio','M':'Matterhorn - Jeremy Black','H':'Helios - Jeremy Black','C':'Carousel Canoodle - Joel Cummins','L':'Rancho Chilla - Jeremy Black'}
def mu(tr,ss_,a,b,g=1.2,lo=1800,mixl=.4,fi=.3,fo=.4):
    b=min(b,T);n=int((b-a)*SR);x=rd(B+'music_lib/'+MF[tr]+'.mp3',ss_,b-a+.2)[:n];x=np.r_[x,np.zeros(n-len(x))];x=fil(x,None,lo)*mixl+x*(1-mixl);x/=np.sqrt((x**2).mean())+1e-9;q=np.arange(n)/SR;add(G.M,x*g*np.minimum(1,q/fi)*np.minimum(1,(b-a-q)/fo),a,1.)
lap=lambda a,b,dt,f:[f(x) for x in np.arange(a,b,dt)]
mute=[]
if GL=='g2':
    ud=AT[15]-1.25;wh(ud-.34,.34,.3);bum(ud,1.,42,4.5,1.2);fx(rev(sto,.8,.3),ud,.8);fx(crash[:int(.8*SR)],ud,.35);[drip(ud+.6+i*.23,.05,900) for i in range(4)];motor(S['tup'][1]-1.2,S['tup'][1],.2,90);fx(eng,S['tup'][1]-1.4,.35);fx(rev(sto,.5,.3),S['tup'][1]-.4,.4);sirena(0,ud,.035,1.)
    a,b=S['m1'][0],S['m3'][1];fx(nois(b-a,400,5200,3)*(.7+.3*np.sin(np.arange(int((b-a)*SR))/SR*7)),a,.075);lap(a,b,.42,lambda x:fx(nois(.3,900,5000,int(x*50))*np.sin(np.pi*np.linspace(0,1,int(.3*SR)))**2,x,.10));p=e(17)-.30;fx(rev(tick,.3,.2),p,.6);fx(spark,p+.05,.30);[fx(pop,x,.10) for x in np.arange(a+.6,b,.9)]
    a=S['v1'][0];wh(a,.8,.25,200,2000);fx(spark,a+.85,.32);motor(a,a+.9,.12,60);[fx(pop,a+.9+i*.8,.10) for i in range(5)];fx(bnc,a+.9,.18)
    fx(rev(stamp,.4,.2),S['de1'][0]+.12,.4);sirena(S['de1'][0],S['de2'][1],.022,.6);wh(S['de1'][0],.3,.3);wh(AT[24],.25,.2)
    g0=e(25)-.25;fx(skid,g0,.5);motor(S['v3'][0],g0+.7,.18,88);[ (wh(g0+q-.5,.5,.3),sirena(g0+q-.5,g0+q+.2,.08,q)) for q in(.55,.95)];[(fx(spark,g0+1.15+i*.18,.35),fx(pop,g0+1.3+i*.18,.3)) for i in range(2)]
    a,b=S['u1'];z=AT[28]+DLV[28]*.45;motor(a,z,.19,86);fx(eng,a,.3);bum(z,.9,46,5,.8);fx(crash[:int(.7*SR)],z,.45);fx(rev(met,.5,.3),z,.4);wh(z,.7,.4,200,2400)
    a,b=S['kr'];wh(a,b-a,.45,200,1900);svist(a,b-a,.10,1500,420);a=S['au'][0];wh(AT[29],.2,.25);wh(AT[29]+.35,.2,.25);svist(a,1.6,.05,700,300)
    a=S['was'][0];bum(a+.35,1.1,40,3.6,1.6);fx(crash,a+.35,.55);fx(rev(can,1.2,.5),a+.62,.35);bum(a+.62,.8,33,2.2,2.)
    a,b=S['b1'][0],S['b7'][1];fon_(nois(3.,80,300,9),a,b,.03);[bip(x,950,.045,.12) for x in np.arange(a+.3,S['b3'][0],1.15)];fx(rev(ko,.5,.3),a+.2,.16);wh(AT[30]+DLV[30]*.4,.5,.25,900,6000);fx(coin,S['b3'][1]-.2,.35);lap(S['b3'][0]+.2,S['b3'][1],.5,lambda x:drip(x,.05,700));fx(ding,AT[37]-.45,.35);lap(S['b6'][0]+.4,S['b6'][1]-.3,.10,lambda x:fx(tick,x,.13));lap(S['b6'][0]+.2,S['b6'][1]-.4,.45,lambda x:tup(x,.12));[fx(bnc,AT[37]+i*.26,.15) for i in range(3)];wh(e(37)+.15,.4,.2)
    mu('G',2.2,0,ud,1.1,900,.6);mu('G',60.,ud+.05,S['tup'][1],1.5,2400,.3,.05);mu('O',2.,S['m1'][0],S['v1'][1],1.4,3500,.2);mu('D',26.,S['de1'][0],g0,1.1,1200,.5,.1);mu('G',84.,g0,z,1.6,2600,.3,.05,.03);mu('C',4.,S['b1'][0]+.2,AT[34]-.1,1.1,3000,.3,.8);mu('C',40.,S['b5'][0],T,1.05,3000,.3,.4,.3);mute=[(z+.55,z+.62)]
if GL=='g6':
    x=rd(B+'music_lib/'+MF['Y']+'.mp3',30,20.);env=np.abs(fil(x,None,150));env=env[:len(env)//480*480].reshape(-1,480).mean(1);d=np.maximum(0,np.diff(env));per=60/128*100;ph=max(range(int(per)),key=lambda p:sum(d[int(round(p+k*per))] for k in range(int((len(d)-p)/per)-1)));o=30+ph/100;print('фаза',o)
    sy=S['s1'][0];mu('Y',o,0,S['c2'][1],1.5,1500,.45,.1,.05);mu('Y',o+S['d1'][0],S['d1'][0],sy,2.6,6000,.0,.03,.12);mu('Y',o+S['c5'][0],S['c5'][0],T,1.7,2200,.3,.1,.3);mu('Y',o+S['c4'][0],S['c4'][0],S['c5'][0],.8,500,.8,.3,.1)
    [fx(rev(zap,.2,.1),x_,.07) for x_ in np.arange(S['d1'][0],S['d1'][1],60/128/1)];fx(cheer,S['d2'][0],.18);[wh(x_,.35,.18) for x_ in np.arange(S['d3'][0]+.3,S['d3'][1],.45)];fx(cheer,AT[109]+DLV[109]-.2,.42);fx(cheer,AT[110]+DLV[110],.45);fx(rev(met,.2,.1),sy,.12);skrip(sy-.05,.3,.22,900);fx(stamp,AT[111]+DLV[111]*.25,.45);fx(gasp,sy+.05,.35);fx(stamp,S['s2'][0]+.12,.45);fx(gas,S['dy'][0]-.1,.45);lap(S['dy'][0]+.5,S['dy'][1]-.2,.09,lambda x_:tup(x_,.12))
if GL=='g3':
    a,b=S['b1'][0],S['h1'][1];fon_(cric,a,b,.10,.5);motor(a,S['b2'][0],.05,42,.03);lap(1.,S['b5'][1],1.9,lambda x:drip(x,.08,520));fx(rev(jr,.6,.4)*.6,AT[40]-.35,.05)
    a=S['b3'][0];fx(splash,a,.7);bum(a,.8,44,5,.9);fx(rev(fil(gw,None,1400),.4,.2),a+.05,.5);fx(snap,S['b3'][1]-.12,.8);lap(S['b4'][0]+.2,S['b4'][1],.45,lambda x:fx(snap,x,.16));fx(coin,S['b4'][0],.2)
    q=e(45)+.12;bum(q,.7,50,5,.8);fx(rev(met,.5,.3),q,.3);vert(q,S['b7'][1],([q,q+1.2,S['b7'][0],S['b7'][1]],[.25,1.,.7,.45]),.42)
    a,b=S['b6'][0],S['b7'][1];motor(a,b,.20,96);fx(eng,a,.35);fon_(nois(3.,500,4500,4),a,b,.055);sirena(a,b,.03);g0=e(49)+.10;wh(g0-.1,.55,.5,150,1700);fx(crash,g0+.62,.5);fx(rev(met,.6,.3),g0+.62,.5);svist(g0+.9,1.1,.07,1100,400);fx(splash,g0+1.5,.4)
    a,b=S['z1'][0],S['z10'][1];fon_(wind,a,b,.075,.8);[tup(x,.2) for x in(AT[56]+.35,e(56)-.15,e(57)+.1)];wh(AT[58]+DLV[58]*.42,.6,.18,200,1500);tup(AT[58]+DLV[58]*.42+.55,.25);motor(S['z9'][0],S['z9'][1],.07,58,.03);motor(*S['z10'],.07,60,.03);fx(eng*.7,S['z9'][0],.10);skrip(S['z1'][0]+.6,.9,.02,600)
    mu('R',4.,0,S['b3'][0],1.0,700,.6,.8,.05);mu('O',60.,S['b4'][0],q-.02,1.1,2600,.3,.2,.03);mu('T',40.,S['h1'][0],S['b7'][1],1.45,2400,.35,.1,.6);mu('D',20.,S['z1'][0]+.5,S['z7'][1],1.0,800,.6,1.,.6);mu('M',14.,S['z8'][0],T,1.25,2600,.3,1.2,.8)
if GL=='g7':
    fon_(cric,0,T,.12,.4);fon_(wind,0,T,.05,.6);lap(S['k2'][0]+.1,S['k2'][0]+1.6,.28,lambda x:tup(x,.28));fx(rev(fil(gw,None,900),.4,.25),S['k2'][0]+1.7,.14);fx(rev(fil(gw,None,900),.4,.25),S['k3'][0]+.05,.08);[fx(tick,e(120)+x,.35) for x in(.62,.85)];mu('M',32.,.4,T,1.2,2200,.35,1.2,.5)
if GL=='g4':
    a,b=S['p1'][0],S['p5'][1];fon_(ocean,a,b,.14,.6);[fx(pop,x,.08) for x in(1.,2.4)];lap(e(63),S['p2'][1],.09,lambda x:tup(x,.22));g0=S['p3'][0]+.12;bum(g0,1.,42,4,1.2);fx(rev(sto,.6,.3),g0,.6);[(wh(g0+.45+i*.12,.2,.2),fx(bnc,g0+.5+i*.12,.25)) for i in range(3)];wh(AT[64]-.2,.25,.25)
    a=S['o1'][0];b=S['o2'][1];motor(a,b,.15,104);fx(moto,a,.45);fx(crash,a+.55,.45);[fx(rev(wood,.3,.2),a+.6+i*.13,.3) for i in range(3)];fx(moto,S['o2'][0]+.2,.3);sirena(a,b,.03);fx(ding,e(68)-.4,.18);fx(tick,e(68),.3)
    a=S['o3'][0];motor(a,S['o3'][1],.12,110);KX=(330,680,1030,1380,1730);[(fx(splash[:int(.5*SR)],a+dl+(x+260)/2460*2.,.20),fx(bnc,a+dl+(x+260)/2460*2.,.28)) for dl in(0,.45,.95) for x in KX if a+dl+(x+260)/2460*2.<S['o3'][1]+.2];fx(whis,AT[70]-.45,.35);lap(S['o4'][0],AT[70]+.3,.13,lambda x:tup(x,.2));lap(AT[70]+.6,S['o4'][1],.5,lambda x:tup(x,.12))
    fon_(wind,*S['o5'],.05,.4);motor(*S['o5'],.05,58,.03);a,b=S['m1'];motor(a,b,.15,100);fx(moto,a,.35);[fon_(tankr,S[k][0],S[k][1],g,.15) for k,g in(('m2',.32),('m4',.42),('m7',.25))];fx(rev(met,.9,.4),S['m4'][0],.25);q=AT[76];fon_(nois(3.,40,220,6),q,S['m5'][1],.5,.3);skrip(q+.2,1.6,.14,180);skrip(q+1.7,1.4,.10,150);fx(rev(met,1.,.5),S['m5'][1]-.5,.4)
    fon_(wind,S['m6'][0],S['m9'][0]+.6,.13,.5);wh(AT[78]+DLV[78]*.5,.4,.2);a=S['m8'][1]-.9;fon_(plane,a,S['m11'][1],.20,.8);wh(S['m9'][0]+.1,1.2,.5,150,2000);fx(cheer,S['m10'][0],.0+.15);g0=e(82)-.35;[wh(g0+i*.12,.8,.24,300,2600) for i in range(3)];[tup(g0+.95+i*.12,.35) for i in range(3)];wh(g0+1.25,1.,.4,150,1800)
    mu('L',6.,0,S['p3'][0]+.1,1.3,3500,.25,.5,.04);mu('G',24.,g0*0+S['p3'][0]+.15,S['o2'][1],1.6,2600,.3,.05,.1);mu('G',52.,S['o3'][0],S['o4'][1]-.2,1.5,3000,.25,.1,.3);mu('M',52.,S['o5'][0],S['o5'][1],1.1,2200,.35,.5,.5);mu('T',60.,S['m1'][0],S['m5'][1],1.4,2200,.35,.1,.8);mu('M',74.,S['m8'][0],S['m9'][0]+.1,1.,1600,.5,.5,.2);mu('H',201.,S['m9'][0]+.15,T,1.9,4500,.15,.08,.3)
if GL=='g8':
    a=S['t1'][0];motor(a,a+.9,.14,90);fx(skid[:int(.6*SR)],a+.5,.25);[motor(S[k][0],S[k][1],.05,46,.02) for k in('t1','t2','t3','t4','t5','t6','t8','t9')];wh(S['t3'][0],.25,.2);fx(coin*.6,S['t4'][0],.12)
    for i in range(4): fx(rev(met[:int(.12*SR)],.2,.15),AT[126]+DLV[126]*(i+.15)/4,.22)
    [fx(rev(met[:int(.12*SR)],.2,.15),AT[130]+DLV[130]*x,.22) for x in(.02,.32)];fx(ding,AT[130]+DLV[130]*.5,.18);sirena(S['t6'][0],S['t6'][1],.09,.5);sirena(*S['t7'],.02,1.);[fx(rev(met[:int(.12*SR)],.2,.15),S['t10'][0]+x,.2) for x in(.05,.2)];a=S['t11'][0];fx(stamp,a,.3);wh(a,.4,.2);motor(a,T,.2,104);fx(moto,a+.3,.5);fx(skid[:int(.7*SR)],a+.45,.3)
    mu('C',10.,.5,S['t6'][0],1.0,2600,.3,.5,.1);mu('G',30.,S['t6'][0],S['t7'][0],1.3,2200,.3,.05,.05);mu('C',52.,S['t7'][0]+.1,S['t11'][0],1.0,2600,.3,.3,.05);mu('G',96.,S['t11'][0]+.02,T,1.8,3000,.2,.05,.4)
if GL=='g5':
    a=S['a1'][0];b=S['a6'][0];fon_(plane,a,S['r7'][1],.11,.5);fon_(wind,a,S['r7'][1],.05,.5);lap(S['a2'][0],S['a2'][1],.40,lambda x:fx(snap,x,.22));g0=S['a3'][0]+.32;bum(g0,.8,46,5,.8);fx(rev(wh_:=nois(.5,900,6000,4)*np.linspace(1,0,int(.5*SR))**2,.3,.2),g0,.35);fx(coin,g0,.5);fx(coin,g0+.5,.3);wh(S['a4'][0],1.6,.3,150,1500);[fx(coin*.7,S['a4'][0]+x,.10) for x in(.6,1.5,2.4)];fx(cheer,S['a6'][0],.40);fx(cheer,S['a6'][0]+2.4,.30);lap(S['a6'][0],S['a6'][1],.52,lambda x:tup(x,.10))
    [bip(S['r1'][0]+x,1400,.05,.07) for x in np.arange(AT[89]+DLV[89]*.5-S['r1'][0],S['r2'][1]-S['r1'][0],.62)];fx(rev(met,.3,.2),S['r3'][0],.18);[fx(pop,x,.10) for x in np.arange(S['r4'][0]+.3,S['r4'][1],.42)];[(fx(rev(tick,.2,.2),S['r5'][0]+.12+i*.55,.6),wh(S['r5'][0]+.02+i*.55,.2,.3)) for i in range(6)];fx(gas[:int(1.2*SR)],S['r6'][0],.22);bum(S['r6'][0],.7,45,5,.8)
    a,b=S['i1'][0],S['i10'][1];fon_(ocean,a,b,.10,.6);motor(a,a+1.3,.08,52);fx(pop,AT[95]-.2,.35);lap(AT[95]+DLV[95]*.4,e(95),.07,lambda x:fx(tick,x,.12));fx(score,e(95),.4);fx(cheer,S['i2'][0],.12);fx(fanf,S['i2'][0],.16);fx(stamp,S['i3'][0]+.3,.45);fx(stamp,AT[98]+DLV[98]*.56,.45);wh(AT[100]-.55,.4,.2);fx(spark,AT[100]-.1,.22);[fx(pop,S['i6'][1]+i*.35,.16) for i in range(5)];wh(e(102)-.3,.5,.22);fx(score,S['i9'][0]+1.1,.4);fx(cheer,S['i10'][0],.16);z=S['i10'][0]+1.75;svist(z,.28,.18,3200,300);fx(rev(tick,.3,.2),z+.2,.6);a=S['i11'][0];fon_(nois(3.,300,5000,8),a,T,.012,.1);lap(a+.4,T-.3,.63,lambda x:fx(snap,x,.09))
    mu('H',30.,0,g0,1.35,2600,.3,.4,.03);mu('M',30.,S['a5'][0],S['a6'][0],1.,1600,.45,.5,.2);mu('Y',60.,S['a6'][0],S['r1'][0]+.4,1.9,5000,.1,.2,.5);mu('D',20.,S['r1'][0]+.8,S['r3'][1],.9,700,.6,.6,.03);mu('Y',92.,S['r4'][0],S['r6'][0],1.7,4000,.15,.05,.03);mu('M',14.,S['i1'][0],AT[95]+DLV[95]*.4,1.1,2400,.3,.8,.2);mu('H',204.,S['i2'][0],S['i3'][0]+.28,1.8,4500,.1,.05,.02);mu('C',4.,S['i3'][0]+.9,S['i6'][0],.9,2200,.4,.4,.4);mu('M',30.,S['i6'][0]+.2,S['i9'][0],1.2,2600,.3,.6,.3);mu('H',201.,S['i9'][0]+.9,S['i10'][0]+1.75,1.9,4500,.1,.1,.02);mu('O',2.,S['i11'][0]+.5,T,1.1,2200,.4,.6,1.2)
fin('zv_'+GL,duckfx=.70,fo=.04,dr_=.2,lufs=-16.5,mute=mute)
