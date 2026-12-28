# zvuk.py — звук пробы главы 1
import sys;sys.path.insert(0,'/home/claude/zv');sys.argv=['x']
import lib,os,json
GV='/home/claude/gta/v/';os.makedirs(GV,exist_ok=True)
if not os.path.exists(GV+'lines.json'): lib.VO='/home/claude/gta/v0/';os.makedirs(lib.VO,exist_ok=True);open(lib.VO+'lines.json','w').write('{"lines":[]}')
else: lib.VO=GV
from lib import *
lib.TR['G']='Racecar';lib.OUT='/home/claude/gta/'
AT=json.load(open('/home/claude/gta/at.json'));AT={int(k):v for k,v in AT.items()};T=46.1
OF=lambda t:0 if t<4.4 else 1.0 if t<11. else 1.6
RT={n:a if n<3 else a+1.0 if n<5 else a+1.6 for n,a in AT.items()}
import scipy.signal as ssg,shutil
if os.path.exists(GV+'011_DE.wav'):
    os.makedirs('/home/claude/gta/vz/',exist_ok=True);[shutil.copy(GV+f,'/home/claude/gta/vz/'+f) for f in os.listdir(GV)];lib.VO='/home/claude/gta/vz/'
    w=wave.open(GV+'011_DE.wav');r_=w.getframerate();x=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768;w.close();x=ssg.sosfilt(ssg.butter(4,[480,3200],'band',fs=r_,output='sos'),x);x=np.tanh(x/np.abs(x).max()*3.2)*.6;x=ssg.sosfilt(ssg.butter(2,4200,fs=r_,output='sos'),x);w=wave.open('/home/claude/gta/vz/011_DE.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(r_);w.writeframes((x*32767).astype(np.int16).tobytes());w.close()   # рупор
HIT,BRO,STR_,SV=13.92,19.30,20.35,31.35
init(T,1,RT,{0:.03,10:.10,11:.05,12:.14,13:.14},{1:1.3,4:1.2,5:1.45,6:1.5,7:1.15,10:.95,13:1.0})
O=[0.];lib.fx=fx=lambda x,at,g:add(G.FX,x,at+O[0],g)
eng,skid,crash,wood,pop,score,ko,bnc,coin,stamp,cric=[L(f) for f in('vehicles/car_engine_rev.wav','vehicles/car_skid.wav','vehicles/car_crash_cartoon.wav','impacts/wood_break.wav','ui/notification_pop.wav','ui/score_up.wav','impacts/ko_stars_ring.wav','impacts/bounce_rubber.wav','heroes/coins_throw.wav','ui/elimination_stamp.wav','nature/night_crickets_loop.wav')]
def motor(a,b,g,f0=74,sw=.10):                                       # ровный гул мотора
    n=int((b-a)*SR);q=np.arange(n)/SR;f=f0*(1+sw*np.sin(q*2.3)+.05*np.sin(q*5.1));ph=2*np.pi*np.cumsum(f)/SR;x=sum(np.sin(ph*k+k)/k**.8 for k in(1,2,3,4,6,8))*(1+.25*np.sin(ph*.5));x=fil(x+.5*nois(b-a,90,700,7),50,1300);fx(x/np.abs(x).max()*np.minimum(1,q/.10)*np.minimum(1,(b-a-q)/.12),a,g)
def sirena(a,b,g,ph=0.,sp=.33):                                      # полицейская сирена: вой вверх-вниз, вдалеке
    n=int((b-a)*SR);q=np.arange(n)/SR;f=780+330*np.sin(2*np.pi*sp*q+ph);x=np.sin(2*np.pi*np.cumsum(f)/SR);x=fil(np.tanh(2.2*x),350,2300);fx(rev(x*np.minimum(1,q/.25)*np.minimum(1,(b-a-q)/.25),.8,.35)[:n],a,g)
def svist(a,d,g,f0,f1): n=int(d*SR);q=np.arange(n)/SR;fx(np.sin(2*np.pi*np.cumsum(np.linspace(f0,f1,n))/SR)*np.sin(np.pi*q/d)**.7,a,g)
# 1 погоня
fx(skid,0.,.42);fx(eng,.0,.30);motor(0,5.4,.17,78);sirena(0,5.4,.085,1.);fx(rev(met,.5,.25),4.5,.45);fx(crash[:int(.9*SR)],4.5,.30);wh(4.4,.3,.2);fx(coin,4.6,.20);O[0]=1.0
# 2 Германия
motor(4.4,11.0,.085,58,.03);sirena(4.4,11.0,.045,2.);[fx(tick,round(x,3),.16) for x in np.arange(4.4,10.9,.3125/2*2)]
q=np.arange(int(.10*SR))/SR
for a in np.arange(8.17,10.0,.105): fx(nois(.085,1500,5200,int(a*100))*np.sin(np.pi*np.linspace(0,1,int(.085*SR)))**.6,a,.085)
fx(stamp,10.33,.55);wh(10.15,.2,.18);O[0]=1.6
# 3 налево
motor(10.4,16.3,.13,80);sirena(10.4,16.3,.06,.4);bip(10.55,1250,.07);bip(10.68,1650,.07);fx(skid,12.05,.40);wh(13.1,.8,.30,200,1800)
fx(crash,HIT,.55);fx(rev(wood,.5,.2),HIT,.55);bum(HIT,.6,46,6,.8);[fx(bnc,HIT+.25+i*.17,.16-.02*i) for i in range(5)];fx(sq_,14.12,.65);fx(pop,14.10,.30);skrip(14.7,1.3,.05,900);[fx(sq_*.6,14.75+i*.28,.10) for i in range(5)]
# 4 дверь
motor(16.3,22.5,.12,72);sirena(16.3,20.4,.075,0.);wh(18.35,.45,.24);fx(rev(met,.6,.3),18.55,.32);wh(BRO-.12,.4,.32);fx(rev(met,.8,.35),BRO+.42,.55);bum(BRO+.42,.45,52,8,.5);rl=int((STR_-BRO-.4)*SR);fx(nois(rl/SR,60,420,3)*np.linspace(.5,1,rl)*(1+.5*np.sin(np.arange(rl)/SR*62)),BRO+.42,.36)
for i in range(3): fx(rev(crash,.6,.2),STR_+.16*i,.50-.06*i);fx(rev(met,.5,.3),STR_+.16*i+.03,.34)
bum(STR_,.7,44,5,1.);fx(rev(ko,.4,.2),STR_+.55,.20);svist(20.95,.9,.05,900,2100)
# 5 разговор
motor(22.5,26.4,.075,66,.05)
# 6 переулок: тормоза, мотор глохнет, сверчки
fx(skid,26.4,.35);motor(26.4,27.55,.12,60);fx(rev(tick,.3,.2),27.6,.4);cr=loop(cric,int(3.9*SR));fx(cr*np.minimum(1,np.arange(len(cr))/SR/.4),27.45,.09);[drip(a,.07) for a in(27.9,29.0,30.75)]
# 7 свет
bum(SV,1.0,42,4,1.4);fx(rev(can,.9,.4),SV,.30);fx(rev(met,.7,.4),SV+.02,.30);sirena(SV+.02,SV+.70,.13,0.,1.1);sirena(32.0,44.4,.020,1.2);fx(score,SV+.35,.18);fx(score,SV+.55,.22)
# 8 кто из нас
bum(C8:=35.65,.7,40,4,1.2);[bum(a,.42,44,9,.35) or bum(a+.22,.28,40,9,.35) for a in(37.9,38.9,39.9,40.9,41.7,42.4,43.1,43.7)];[wh(a,.16,.10,500,3000) for a in(39.85,41.2,42.3,43.05)]
bt=lambda t:t+1.6
muz('G',13.05,0,bt(13.90),1.75,lo=2600,mixl=.25,fi=.03,fo=.03);muz('G',29.6,bt(14.35),bt(22.5),1.75,lo=2600,mixl=.25,fi=.10,fo=.12);muz('G',37.9,bt(22.5),bt(27.45),1.25,lo=1500,mixl=.55,fi=.1,fo=.35)
muz('G',4.2,bt(31.40),bt(35.6),1.2,lo=1800,mixl=.4,fi=.05,fo=.2);muz('S',0,bt(37.6),bt(44.4),1.05,lo=900,mixl=.5,fi=.5,fo=.25)
fin('zv1',duckfx=.72,fo=.12,dr_=.35,lufs=-16.5)
