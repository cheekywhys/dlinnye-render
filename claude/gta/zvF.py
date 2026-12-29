# zvF.py f1 — звук смонтированного куска. Эффекты пишутся во времени модуля, потом режутся по плану монтажа
import sys;PLN=sys.argv[1]
_z=open('/home/claude/gta/zvG.py').read();_h=_z[:_z.index("if GL=='b1':")];_b=_z[_z.index("if GL=='b1':"):];_b=_b[_b.index('\n')+1:_b.index("    mu('G',24.")]
import re;_b=re.sub(r'^    ','',_b,flags=re.M)
sys.argv=['zvG.py',PLN];exec(_h)
import plan1 as PP
_def=_b[:_b.index("s1,s2,s3,s4,s5,s6=")];exec(_def);GFX={}
def modul(m,dl,fn): G.N0=G.N;G.FX=np.zeros(int((dl+3)*SR));fn();GFX[m]=G.FX
def boj():                                                            # куски пробы
    global S;S={'s%d'%(i+1):(a,b) for i,(a,b) in enumerate(zip((0,9.4,18.4,26.0,36.0,52.2),(9.4,18.4,26.0,36.0,52.2,62.0)))};exec(_b[_b.index("s1,s2,s3,s4,s5,s6="):],globals())
slurp=lambda a,b,dt,g,f=640:[bip(x,f+80*(i%3),g,.05) for i,x in enumerate(np.arange(a,b,dt))]
def steklo(a,g=.4): fx(rev(gls,.6,.25),a,g)
def m1():
    BUM(.12,1.5);BUM(.28,.9);BUM(.36,.8);steklo(.2,.5);motor(.3,5,.14,80);fx(eng,.3,.45);wh(.4,1.2,.4,200,1800);bum(1.75,.6,48,5,.9);fx(met,1.76,.35);fx(skid,1.8,.3);[fx(coin,.5+i*.33,.14) for i in range(5)]
    fx(rev(sto,.8,.3),2.0,.4);BUM(2.42,.8);bum(2.75,.7,44,4,1.1);fx(rev(met,.5,.3),2.76,.5);sirena(3.4,11,.02);motor(5,20.2,.12,86);motor(20.2,32.6,.13,90)
    lap(5.1,10.1,.42,lambda x:fx(rev(met,.2,.15),x,.10));fon_(nois(3,400,3000,3),5.0,20.2,.05);OCH(8.7,10.2,.15,.12,2);wh(9.7,.5,.4);BUM(10.2,1.1);svist(10.35,.9,.08,900,300)
    for a in (12.75,15.4,17.9): fx(rev(met,.5,.3),a,.55);bum(a,.6,46,5,.8);fx(rev(crash,.4,.2),a,.45);svist(a+.05,.6,.07,600,1200)
    fx(rev(wood,.3,.2),15.42,.5);[fx(pop,15.6+i*.11,.22) for i in range(6)];fx(rev(sq_,.2,.2),16.35,.7);bip(16.42,300,.12,.12)
    sirena(20.2,26,.045);fx(skid,20.9,.2);wh(25.5,.45,.35);BUM(26.0,1.1);fx(rev(met,.4,.2),26.0,.4);motor(27.2,32.6,.04,60)
    fx(rev(whip,.3,.2),27.75,.7);svist(27.8,.75,.13,500,1700);fx(bnc,28.55,.5);bum(28.55,.4,60,6,.6)
    for i in range(5): a=29.2+i*np.pi/4.1; bum(a,.7,42,5,1.);fx(rev(met,.5,.25),a,.4)
    motor(32.6,40,.14,96)
    for i in range(5):
        a=32.6+i*np.pi/4.6
        if a<36: bum(a,.65,42,5,.9);fx(rev(met,.5,.25),a,.32)
    OCH(32.9,34.9,.16,.10,4);sirena(32.6,35.8,.04);BUM(36.0,1.5);BUM(36.2,1.);BUM(36.32,.9);[fx(coin,36.2+i*.17,.22) for i in range(16)];[(bum(a,.4,60,6,.6),fx(pu[i],a,.4),fx(score,a+.02,.3)) for i,a in enumerate((37.12,37.57,38.32))]
def m2():
    motor(0,20.3,.12,88);sirena(0,3.9,.05);OCH(.1,3.8,.13,.13,5);RIC(.2,3.7,.14,6);lap(.6,2.9,.16,lambda x:fx(tick,x,.16));wh(3.15,.4,.35);fx(stamp,2.95,.3)
    sirena(3.9,10.2,.03);OCH(4,10,.12,.13,6);RIC(4.4,10,.10,6);steklo(4.35,.5);BUM(4.35,.7);fon_(L('nature/campfire_crackle_loop.wav'),4.4,7.5,.14)
    motor(10.2,14.5,.04,120);[fx(rev(fil(L('vehicles/ship_horn.wav'),200,None),.3,.2)[:int(.8*SR)],a,.32) for a in(11.4,12.3)];fx(skid,12.4,.45);wh(14.15,.4,.22,150,1800)
    fx(rev(met,.5,.3),14.62,.55);skrip(14.65,.6,.12,320);bum(15.35,1.,40,4,1.1);fx(rev(crash,.5,.2),15.36,.45);fx(bnc,15.55,.35);[fx(pop,16.2+i*.09,.25) for i in range(3)];BUM(16.6,1.1);BUM(17.15,1.2);svist(16.7,.9,.07,800,260);svist(17.3,.9,.07,700,240);[fx(met,17.9+i*.4,.10) for i in range(4)]
    BUM(20.62,1.1);steklo(20.63,.8);steklo(20.8,.5);fx(eng,20.7,.4);bum(21.5,.5,50,5,.8);svist(20.95,.65,.10,1100,350)
    for i in range(4): a=21.66+i*np.pi/5.5;bum(a,.9*np.exp(-i*.35),38,4,1.1);fx(bnc,a,.35*np.exp(-i*.3))
    motor(21.9,35.4,.13,88);motor(23.6,33.5,.06,46);sirena(23.6,30.4,.03);OCH(23.8,30.3,.10,.14,7);lap(23.6,33.5,np.pi/3.4,lambda x:bum(x,.35,44,6,.7));BUM(31.0,.95);fx(rev(crash,.5,.2),31.0,.5)
    lap(31.7,33.5,.13,lambda x:fx(sq_[:int(.09*SR)],x,.32));fx(rev(sq_,.4,.2),33.6,.7);fx(pop,33.62,.5);[fx(bnc,34.2+i*.2,.25*(.75**i)) for i in range(5)]
    motor(35.4,39.35,.15,100);sirena(35.4,41,.03);OCH(35.5,38,.12,.13,8);wh(38.3,.7,.5,150,2000);fx(eng,38.4,.4)
    wh(39.35,2.6,.35,120,900);fon_(wind,39.4,45.2,.16);svist(39.4,1.6,.06,300,900);[fx(coin,39.8+i*.35,.10) for i in range(6)]
    for i,a in enumerate((41.0,42.1,43.2)): svist(a,1.0,.08,1100,300);fx(rev(splash,.6,.25),a+1.05,.75);bum(a+1.05,.5,50,5,.8)
    svist(44.2,1.,.09,900,400);bum(45.2,1.2,38,3.6,1.3);fx(rev(crash,.6,.3),45.2,.5);fx(skid,45.3,.35);motor(45.4,46.7,.14,96)
def m3():
    fx(skid,0,.5);motor(0,1.2,.12,90);motor(1.2,5.5,.04,50);sirena(0,6.9,.045);wh(2.75,.6,.35);BUM(3.55,.8);fx(rev(sto,.9,.35),3.56,.7);motor(5.5,6.5,.16,110);fx(eng,5.5,.45);BUM(6.35,1.1);fx(rev(sto,1.,.4),6.36,.8)
    fon_(L('nature/night_crickets_loop.wav'),6.9,7.55,.10,.05);BUM(7.55,1.4);fx(rev(sto,1.,.4),7.6,.8);fx(skid,8.0,.35);bum(8.75,.4,55,6,.6);[fx(rev(met[:int(.15*SR)],.2,.15),8.9+i*.14,.40) for i in range(4)]
    [fx(rev(met[:int(.12*SR)],.2,.15),a,.32) for a in(14.15,15.05,16.55,17.05,18.1)];fon_(wind,19.4,21.4,.10);lap(8.9,24.6,.86,lambda x:bum(x,.16,52,9,.4))
    [[bip(a+i*.09,(1320,1660)[i%2],.13,.08) for i in range(8)] for a in(21.45,)];bip(22.6,900,.1,.06)
    OCH(24.9,39.4,.24,.085,21,.8);OCH(24.95,33.,.15,.12,22,.75,gp);OCH(25,31,.15,.11,23,.7);RIC(25,39,.16,22,4)
    for a in(26.9,31.0,32.2): fx(pu[int(a)%3],a,.7);fx(rev(bod,.3,.2),a+.4,.6);fx(rev(ko,.4,.2),a+.45,.16)
    [fx(rev(met,.3,.2),a,.2) for a in(26.2,29.3,30.6,35.1)];OCH(36.9,37.2,.4,.08,3,1.);[BUM(a,1.05+.1*i) for i,a in enumerate((37.05,37.45,37.85,38.2))];svist(38.3,2.4,.12,1300,240);wh(38.3,2.3,.3,150,1200);fx(rev(splash,1.,.35),40.75,1.);fx(rev(splash,.8,.3),40.9,.6);bum(40.75,1.,38,3.5,1.3);fx(whis[:int(.3*SR)],41.15,.08) if 0 else None
    fx(splash[:int(.3*SR)],44.4,.15);[fx(bnc,44.75+i*.12,.32) for i in range(4)];[bum(45.45+i*.12,.35,60,6,.5) for i in range(4)];fx(eng,45.7,.5);motor(45.8,61,.14,70);sirena(46.4,55.8,.035)
    OCH(47.0,56.4,.40,.055,31,1.);[fx(coin*.6,q,.05) for q in np.arange(47.1,56.3,.21)]
    for i,a in enumerate((48.6,50.0,51.3,52.6,54.0,55.6)): BUM(a,1.05);svist(a+.1,.8,.06,800,280)
    vert(52.6,55.4,([52.6,53.2,55.4],[.2,1.,1.]),.3);svist(53.6,1.8,.09,1200,240);BUM(55.4,1.1);[fx(tick,56.45+i*.13,.3) for i in range(5)]
def m4():
    steklo(.35,.8);steklo(.42,.7);wh(.3,.6,.4);[bum(.95+i*.05,.35,62,6,.5) for i in range(4)];[fx(bnc,.95+i*.07,.25) for i in range(4)];OCH(.6,14.,.10,.13,41);OCH(.7,14,.07,.17,42,.7,gp);RIC(.8,14.,.13,20,8);lap(1.2,13.8,.8,lambda x:fx(wood[:int(.2*SR)],x,.12))
    fx(stamp,4.6,.2);BUM(3.6,.5);BUM(7.4,.5);steklo(3.62,.4);steklo(7.42,.4);fx(rev(met[:int(.2*SR)],.2,.1),8.3,.35);fx(gp,10.35,.8);fx(ric,10.4,.4);fx(ding,10.5,.12);lap(4.9,14.2,1/.9,lambda x:fx(sq_[:int(.07*SR)],x+.7,.20))
    skrip(12.75,1.4,.14,180);skrip(13.3,1.1,.12,240);bum(14.55,1.3,36,3.4,1.4);BUM(14.55,1.);[fx(rev(wood,.5,.3),14.6+i*.11,.6) for i in range(7)];fx(rev(sto,1.,.4),14.7,.6);skrip(16.2,1.5,.03,300)
    fx(rev(met,.3,.2),18.2,.35);fx(rl[:int(.7*SR)],19.95,.65);fx(rev(can,.7,.3),19.96,.6);BUM(20.12,1.2);svist(19.98,.42,.14,500,1700);fx(rev(sto,.8,.3),20.37,.9);bum(20.37,.9,42,4,1.)
    for i,w in enumerate((300,1180,2050,2950)): a=20.9+(w+60)/1500;fx(rev(sto,.7,.3),a,.75);bum(a,.9,44,4,1.);steklo(a,.5)
    svist(20.9,2.2,.09,900,1500);fx(rev(met,.8,.4),23.15,.7);fx(rev(ko,.6,.3),23.3,.35);skrip(23.3,.8,.06,380);fx(bod,24.0,.5);fon_(L('nature/night_crickets_loop.wav'),24.0,25.7,.08)
    OCH(26,44,.05,.17,43);RIC(26.5,43,.07,12,9);lap(26.4,29.2,.09,lambda x:fx(tick,x,.18));fx(ding,29.25,.25);[tup(a,.3) for a in(28.95,29.2,29.45,29.68)];fx(gasp,33.2,.12);[tup(35.3+i*.2,.2) for i in range(4)];[tup(38.7+i*.2,.25) for i in range(3)];bip(39.85,1800,.10,.03);fx(tick,39.86,.5);bip(41.5,520,.10,.25)
    lap(41.6,43.8,.27,lambda x:fx(tick,x,.40));wh(43.95,.5,.4);steklo(44.3,.8);lap(43.9,45.5,.10,lambda x:fx(tick,x,.34));BUM(45.55,1.5)
    BUM(46.75,1.5);BUM(47.0,1.);BUM(47.15,1.);fx(eng,47.2,.5);motor(47.2,49.4,.16,74);[fx(bnc,47.6+i*.13,.13) for i in range(9)];[fx(rev(met,.3,.2),47.9+i*.21,.14) for i in range(6)];fon_(L('nature/campfire_crackle_loop.wav'),48.4,52,.18);bip(50.2,1800,.06,.03);fx(tick,50.21,.35)
dls=dict(gm1=40,b1=62,gm2=46.7,gm3=61,gm4=52)
for m,f in dict(gm1=m1,b1=boj,gm2=m2,gm3=m3,gm4=m4).items(): modul(m,dls[m],f)
OUTF=np.zeros(G.N)
for m,s,d,o in PP.OFF:                                                # склейка: хвосты взрывов тянутся за склейку
    x=GFX[m][int(s*SR):int((s+d+.9)*SR)].copy();n=int(.9*SR);x[-n:]*=np.linspace(1,0,n)**2;x[:240]*=np.linspace(0,1,240);i=int(o*SR);k=min(len(x),G.N-i);OUTF[i:i+k]+=x[:k]
G.FX=OUTF
cut=[o for *_,o in PP.OFF];A3=[o for m,s,d,o in PP.OFF if m=='gm3'][0];A4=[o for m,s,d,o in PP.OFF if m=='gm4'][0];A2=40.
mu('G',24.,.1,A2,1.5,2600,.3,.05,.05);mu('T',20.,A2,A2+76,1.4,2600,.3,.1,.1);mu('D',30.,A2+76,A3+6.9,1.4,2600,.3,.1,.05);mu('O',24.,A3+7.55,A3+24.9,1.1,1800,.4,.1,.05);mu('G',74.,A3+24.9,A3+61,1.6,2800,.3,.05,.1)
mu('H',30.,A4+.3,A4+20.9,1.1,2200,.35,.2,.05);mu('G',110.,A4+20.9,A4+25.7,1.3,2600,.3,.05,.3);mu('H',60.,A4+25.7,A4+46.6,1.1,2000,.35,.2,.05);mu('G',120.,A4+46.7,T,1.3,2600,.3,.05,.6)
fin('zv_'+PLN,duckfx=.72,fo=.1,dr_=.2,lufs=-16.5,mute=mute)
