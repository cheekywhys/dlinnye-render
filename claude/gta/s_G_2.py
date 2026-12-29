from dv2 import *
T=init('G');AT.update({67:.75})
POLO=dict(fr='#ff5a8a',jp='#3ac0ff',ca='#ffd23a',eg='#5ae08a',gb='#b06aff')
def kru(c,X,Y,R): c.new_path();c.save();c.translate(X,Y-R*.55);c.scale(1,.42);c.arc(0,0,R*1.12,0,7);c.restore();c.set_source_rgb(*hx('#1a0a12'));c.set_line_width(R*.44);c.stroke();[(c.new_path(),c.save(),c.translate(X,Y-R*.55),c.scale(1,.42),c.arc(0,0,R*1.12,i*.785,i*.785+.785),c.restore(),c.set_source_rgb(*hx(('#ff5a4a','#fff6ea')[i%2])),c.set_line_width(R*.34),c.stroke()) for i in range(8)]
def frame(n):
    k=Kadr(n);t=k.t;f=k.img;h=T.hero(t);L=[(k.P(T.prok_(i,t)[0])[2],i) for i in range(len(T.PRO))]
    for z,i in sorted(L,reverse=True):
        a,n_,dx,v=T.PRO[i];P,r,rot=T.prok_(i,t);d=t-a
        if z<.7 or z>38 or d>1.3: continue
        if d<0: f=sh2(k,f,n_,A(WOW,cl=.3,yaw=.2*s_(t*9)) if d>-1.5 else blink(A(SMI,yaw=.2*s_(t+i)),t,i*.2),P,r,rot=.15*s_(t*15+i),S=ST(t,1.5),post=kru if i%3==0 else None,**RIM);f=ruk(k,f,[((P[0]+sg*.40,P[1]-.1,P[2]+.42+.1*s_(t*20)),sg*.5,sg,.0011) for sg in(-1,1)],.3) if -1.3<d else f
        else: x,y,q,p=k.P(P);f=k.za(f,lambda w:trup(w,n_,t,x,y+r*p,r*p,rot=rot),q);X=T.prok_(i,a)[0];x,y,q,p=k.P((P[0],P[1],P[2]));f=isk(k,f,(X[0],T.Yh(t)-2.6,.9),a,22,.7);f=zvezdy(f,x,y-r*p*1.3,r*p,t)
    for i,t0 in enumerate((1.5,2.6,4.1,5.5)): P=T.hx(t0),T.Yh(t0)-2.6,1.;f=isk(k,f,P,t0,40,1.,((1,1,1),(1,.5,.6),(.4,.8,1)))
    P,r,rot=T.ital(t);x,y,z,p=k.P(P)
    if z>.6 and z<38:
        if t<T.SP: f=sh2(k,f,'it',A(WOW,cl=.3),P,r,rot=.15*s_(t*15),S=ST(t,1.5),**RIM)
        else:
            u=t-T.SP;f=k.za(f,lambda w:trup(w,'it',t,x,y+r*p,r*p,rot=rot,sq=.10+.25*math.exp(-u*9)),z);f=isk(k,f,lok_((0,-1.3,1.),h),T.SP,50,1.1);f=zvezdy(f,x,y-r*p*1.3,r*p,t) if t<5.4 else f
            if t<4.75: f=ruk(k,f,[((P[0]+sg*.52,P[1]+.05,P[2]-.05),sg*.9,sg,.0012) for sg in(-1,1)],.35)
    st=.25*s_(t*2.6);f=ruk(k,f,[(lok_((.40+.165*math.cos(q+st),-.60,.94+.15*math.sin(q+st)),h),sg*.5,-sg,.0016) for q,sg in((2.7,-1),(.45,1))],.4)
    f=zerk(f,k.f,tk(A(WOW,yaw=.1*s_(t*3),px=.2),67,k.f,.03,.36),A(WOW,cl=.20+.16*abs(s_(t*9)),yaw=.1))
    return fin(f,k.f,4,636000+k.f*3000,1100000+k.f*24000)
main(frame)
