# zvK.py — звук миссий 1–4 (3D)
import sys,json,wave,glob,importlib
import plan2 as PP
AT_=PP.AT;DL_={k:(lambda w:w.getnframes()/w.getframerate())(wave.open(glob.glob('/home/claude/gta/v/%03d_*.wav'%k)[0])) for k in AT_}
S_=sorted((a,k,a+DL_[k]) for k,a in AT_.items());[print('НАХЛЁСТ',k,q,round(e-b,2)) for (a,k,e),(b,q,_) in zip(S_,S_[1:]) if b<e+.02]
json.dump(dict(AT=AT_,DL=DL_,R=[['x',0,PP.T]]),open('/home/claude/gta/vr_f2.json','w'))
_z=open('/home/claude/gta/zvG.py').read();_h=_z[:_z.index("if GL=='b1':")];_b=_z[_z.index("if GL=='b1':"):];_b=_b[_b.index('\n')+1:_b.index("    mu('G',24.")]
import re;_b=re.sub(r'^    ','',_b,flags=re.M);sys.argv=['zvG.py','f2'];exec(_h);exec(_b[:_b.index("s1,s2,s3,s4,s5,s6=")])
_p=open('/home/claude/gta/zvP.py').read();PROBA=_p[_p.index("motor(0,14.8"):_p.rindex("mu('G',24.")]
def steklo(a,g=.4): fx(rev(gls,.6,.25),a,g)
NN=G.N;OUTF=np.zeros(NN);CUR=[None]
def sc(n):                                                            # каждая сцена пишется в свой буфер, потом вклеивается
    if CUR[0]:
        q,a,b=CUR[0];x=G.FX;i0=int(a*SR);i1=int((b+.9)*SR);y=x[i0:i1].copy();m=int(.9*SR);y[-m:]*=np.linspace(1,0,m)**2;y[:240]*=np.linspace(0,1,240);i=int((PP.OF[q]+a)*SR);k=min(len(y),NN-i);OUTF[i:i+k]+=y[:k]
    CUR[0]=None
    if n: a,b=[(a/30,b/30) for q,_,a,b in PP.PL if q==n][0];CUR[0]=(n,a,b);G.N=int((b+3)*SR);G.FX=np.zeros(G.N)
M=lambda q:importlib.import_module('s_%s_t'%q);F=PP.F
def udar(a,g=1.): fx(rev(crash,.6,.3),a,.6*g);bum(a,.7*g,46,5,.9);fx(rev(met,.5,.3),a,.4*g)
# A
sc('A');T_=M('A');bo=F(T_,T_.BO);BUM(bo,1.7);BUM(bo+.18,1.);BUM(bo+.28,1.);steklo(bo+.1,.5);fx(rev(sto,1.,.4),bo+.1,.7);l_=F(T_,1.22);bum(l_,.9,46,5,1.);fx(met,l_,.4);fx(skid,l_+.1,.4);fx(eng,F(T_,.4),.5);motor(F(T_,.5),5.4,.15,80);s_l=F(T_,1.66);bum(s_l,1.1,40,4,1.2);fx(rev(met,.6,.3),s_l,.6);fx(skid,F(T_,2.),.45);[fx(coin,.6+i*.17,.16) for i in range(20)]
# B
sc('B');T_=M('B');motor(0,22.4,.12,82);sirena(6.8,22.,.03);[fx(rev(met,.2,.15),a,.08) for a in np.arange(.2,19.,.41)];[bum(a,.18,60,7,.5) for a in np.arange(.4,19.,.507)];tl=F(T_,T_.TL);udar(tl,1.);[fx(pop,tl+.1+i*.09,.22) for i in range(7)];fx(sq_[:int(.3*SR)],tl+.25,.5);bip(9.6,900,.05,.08);fx(skid,14.6,.25);wh(16.2,1.2,.3);za=F(T_,T_.ZAS);BUM(za,1.5);udar(za,1.4);udar(za+.05,1.);[fx(coin,za+.3+i*.13,.2) for i in range(16)];udar(za+1.6,.5);udar(za+2.0,.4);fx(skid,17.9,.3)
sc('P')
_q=PROBA[:PROBA.index("o=O2;PA=")].replace("F=lambda w","F_=lambda w").replace("F(","F_(");import pog_t as PT;HL=json.load(open('/home/claude/gta/pog_dyr.json'));F_=lambda w:w if w<14.8 else 14.8+(w-14.82)/.42 if w<15.83 else 17.2+(w-15.83);u2,u3,ud,b1=F_(PT.UD2),F_(PT.UD3),F_(PT.UDAR),PT.BUM1
exec(_q);fon_(L('nature/campfire_crackle_loop.wav'),18.,24.7,.10);motor(22.6,24.7,.10,60)
# C
sc('C');T_=M('C');motor(0,6.6,.12,90);sirena(0,6.,.04);lap(.8,3.2,.17,lambda x:fx(tick,x,.16));fx(stamp,3.75,.35);wh(4.2,.4,.3);fx(rev(whip,.2,.1),4.6,.4);fx(skid,4.65,.5);b_=F(T_,T_.BU);udar(b_,1.);[BUM(F(T_,T_.BU+a),1.1) for a in(.04,.22,.40,.62)]
# D
sc('D');T_=M('D');bo=F(T_,T_.BO+.05);steklo(bo,1.);steklo(bo+.12,.7);fx(rev(crash,.6,.3),bo,.6);bum(bo,1.,44,5,1.);fx(eng,.1,.4);motor(.1,3.5,.13,84);bum(F(T_,1.04),.9,46,5,1.);fx(skid,F(T_,1.3),.45);q_=F(T_,T_.PAD+1.11);skrip(F(T_,.5),.8,.10,300);bum(q_,1.2,38,4,1.3);bum(q_+.65,.7,44,5,1.)
# F
sc('F');T_=M('F');motor(0,11,.12,86);sirena(0,1.6,.04);h_=F(T_,T_.HOP);udar(h_,1.);bum(h_+.45,1.,38,4,1.2);[bum(a,.30,40,5,.9) for a in np.arange(2.3,9.4,.63)];fon_(nois(3,200,900,3),2.2,9.6,.05);lap(3.,6.4,.37,lambda x:fx(sq_[:int(.09*SR)],x,.22));b_=F(T_,T_.BAM);udar(b_,1.3);[fx(pop,b_+.1+i*.07,.28) for i in range(14)];fx(rev(splash,.5,.2),b_,.4)
# G
sc('G');T_=M('G');motor(0,7.4,.13,92);bum(.36,.8,48,5,.9);fx(skid,.1,.4)
for i,(a,*_) in enumerate(T_.PRO): fx(rev(bod,.3,.2),a,.7);fx(pu[i%3],a,.6);svist(a+.05,.6,.06,900+90*i,300)
for a in(1.5,2.6,4.1,5.5): fx(rev(wood,.4,.2),a,.5);fx(rev(crash,.3,.15),a,.3)
fx(rev(bod,.3,.2),T_.SP,.9);bum(T_.SP,.7,50,5,.8);fx(sq_[:int(.4*SR)],4.3,.35)
# H
sc('H');T_=M('H');motor(0,9.8,.10,90);sirena(0,9.,.025);p_=F(T_,T_.POP);z_=F(T_,T_.ZEM);vert(0,z_,([0,1.4,p_,z_],[.15,1.,1.,.4]),.20);OCH(1.6,6.4,.10,.10,6);RIC(1.7,6.4,.13,12,5);[BUM(F(T_,a),.45 if a<3 or a>4.8 else .2) for _,a,_ in T_.BO];wh(F(T_,T_.PUSK),.4,.6,200,2600);BUM(p_,1.2);svist(p_+.1,z_-p_,.10,1300,260);BUM(z_,1.6);BUM(z_+.28,1.);udar(z_,1.)
# I
sc('I');T_=M('I');motor(0,3.4,.14,96);sirena(0,3.6,.03);fx(eng,1.6,.4);j_=F(T_,T_.TK);wh(j_,2.6,.35,120,900);fon_(wind,j_,F(T_,T_.TK+T_.TP),.16);[fx(coin,j_+.4+i*.3,.10) for i in range(6)];l_=F(T_,T_.TK+T_.TP);bum(l_,1.3,38,3.6,1.3);udar(l_,.8);fx(skid,l_+.1,.4)
for a,_ in T_.VT: b_=F(T_,a);svist(b_-1.,1.,.07,1100,300);fx(rev(splash,.8,.3),b_,.85);bum(b_,.6,50,5,.9)
# J
sc('J');T_=M('J');motor(0,1.2,.13,90);fx(skid,.3,.55);motor(1.2,5.3,.04,48);sirena(2.,6.9,.04);wh(2.65,.5,.35);BUM(T_.PR1,.8);fx(rev(sto,.9,.35),T_.PR1,.75);fx(eng,5.3,.5);motor(5.3,6.9,.16,100);BUM(T_.PR2,1.1);fx(rev(sto,1.2,.4),T_.PR2,.9);bum(T_.PR2,1.1,42,4,1.2);fx(skid,6.0,.4)
# K
sc('K');T_=M('K');BUM(.05,1.3);fx(rev(sto,1.2,.4),.05,.9);fx(skid,.2,.35);bum(.9,.5,55,6,.6);[fx(rev(met[:int(.15*SR)],.2,.15),1.15+i*.13,.35) for i in range(4)];[fx(rev(met[:int(.12*SR)],.2,.15),a,.3) for a in(3.55,5.55,6.9)];lap(1.4,8.5,.86,lambda x:bum(x,.16,52,9,.4));[bip(8.38+i*.09,(1320,1660)[i%2],.12,.08) for i in range(7)]
OCH(T_.OG,17.3,.20,.085,21,.8);OCH(T_.OG+.1,17.2,.14,.12,22,.75,gp);RIC(8.7,17.3,.15,22,4);fon_(nois(3,900,5000,3),15.4,17.5,.05);[fx(rev(met[:int(.12*SR)],.15,.1),a,.4) for a in(15.35,15.75,16.2,20.5,20.8)];OCH(17.3,21.3,.07,.17,23,.6)
for i,(x,y,a) in enumerate(T_.BO): BUM(a,1.5 if i<2 else 1.)
svist(17.6,.9,.13,500,1900);wh(21.52,.3,.5,200,2600);svist(T_.DIV,.8,.10,500,1700);svist(T_.JB,.8,.10,450,1500);udar(T_.JB+2.2,.9);fx(rev(splash,1.2,.4),T_.BAS+.1,1.);bum(T_.BAS+.1,1.,38,3.5,1.3);fon_(nois(3,1500,7000,3),24.2,27.4,.05);fon_(L('nature/campfire_crackle_loop.wav'),22.5,30.,.15);fx(rev(bod,.3,.2),26.73,.6);fx(sq_[:int(.25*SR)],26.75,.5);[fx(bnc,27.9+i*.14,.32) for i in range(4)];fx(eng,28.1,.5);motor(28.2,30.,.15,72)
# L
sc('L');T_=M('L');motor(0,12.6,.13,72);sirena(0,9.6,.035);OCH(.9,9.7,.21,.055,31,1.);[fx(coin*.6,q,.05) for q in np.arange(1.,9.6,.23)];[(BUM(a,.5 if 1.9<a<4.6 else 1.),svist(a+.1,.8,.05,800,280),udar(a+1.5,.25)) for *_,a in T_.KP];[fx(tick,9.8+i*.13,.3) for i in range(5)]
# S
sc('S');O2=0.;_q=PROBA[PROBA.index("o=O2;PA="):].replace(",o+17,.05)",",o+19,.05)");ST_=importlib.import_module('shop_t');exec(_q)
fx(tick,17.2,.3);skrip(17.6,.5,.06,420);BUM(18.62,1.5);wh(18.62,.6,.6,200,2600);fx(rev(sto,1.,.4),19.09,.8)
sc('N');T_=M('N')
for u in T_.UD: a=F(T_,u);fx(rev(sto,.9,.35),a,.85);bum(a,1.,44,4,1.)
svist(.1,2.2,.09,900,1500);a=F(T_,T_.TL);fx(rev(met,.9,.45),a,.8);fx(rev(ko,.6,.3),a+.1,.4);skrip(a+.4,1.,.06,380);bum(a+1.5,.35,60,6,.5)
sc('S2');lap(20.2,22.8,.10,lambda x:fx(tick,x,.18));fx(ding,22.9,.25);[bum(22.4+i*.2,.3,60,6,.5) for i in range(3)];fx(tick,31.95,.5);bip(33.0,520,.09,.25);lap(33.2,36.2,.24,lambda x:fx(tick,x,.40));wh(34.6,.7,.4);steklo(35.3,.6);lap(35.2,36.2,.09,lambda x:fx(tick,x,.34));fon_(wind,19.3,34.,.04)
sc('O');T_=M('O');a=F(T_,T_.BO);BUM(a,1.8);BUM(a+.3,1.1);BUM(a+.5,1.1);BUM(a+1.2,.9);steklo(a+.05,.8);fx(rev(crash,.9,.4),a,.6);fx(eng,.3,.5);motor(.3,2.6,.16,76);[fx(bnc,a+.7+i*.12,.13) for i in range(10)];[fx(rev(met,.3,.2),a+1.0+i*.17,.16) for i in range(8)];fon_(L('nature/campfire_crackle_loop.wav'),2.,6.6,.20);[bum(3.3+i*.22,.25,60,6,.5) for i in range(4)];fx(tick,4.05,.35);fx(tick,5.62,.35)
sc(None);G.FX=OUTF;G.N=NN
# музыка: разная по кускам, тихая
X=PP.OF
mu('G',24.,.1,X['P'],1.5,2600,.3,.05,.1);mu('T',20.,X['P'],X['C'],1.4,2600,.3,.1,.1);mu('D',30.,X['C'],X['H'],1.4,2600,.3,.1,.1);mu('Y',20.,X['H'],X['J'],1.4,2600,.3,.1,.1);mu('O',24.,X['J']+1.2,X['K']+T.__class__ and X['K']+8.4,1.1,1900,.4,.2,.05) if 0 else mu('O',24.,X['J']+1.2,X['K']+8.4,1.1,1900,.4,.2,.05);mu('G',74.,X['K']+8.6,X['L']+9.8,1.5,2700,.3,.05,.2);mu('T',74.,X['L']+9.8,X['S'],1.2,2400,.3,.2,.1);mu('H',30.,X['S']+.1,X['S']+12.,1.2,2300,.35,.1,.05);mu('O',50.,X['S']+13.3,X['S']+18.5,.9,1800,.4,.2,.05);mu('G',110.,X['S']+18.62,X['S2']+19.25,1.3,2600,.3,.05,.2);mu('H',60.,X['S2']+19.3,X['S2']+33.2,1.,2000,.35,.2,.1);mu('G',120.,X['O']+.5,PP.T,1.3,2600,.3,.05,.6)
fin('zv_f2',duckfx=.72,fo=.15,dr_=.2,lufs=-16.5,mute=mute)
