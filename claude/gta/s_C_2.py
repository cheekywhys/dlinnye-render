from dv2 import *
T=init('C');AT.update({4:.3})
def bumaga(c,x,y,s,a,u):                                              # штраф: заголовок и строки
    c.save();c.translate(x,y);c.rotate(a);c.rectangle(-s*.6,-s*.8,s*1.2,s*1.6);fs(c,'#fffbe8',s*.07);c.rectangle(-s*.6,-s*.8,s*1.2,s*.42);fs(c,'#e8323c',s*.05);nadpis(c,'TICKET',0,-s*.49,s*.30,(1,1,1),(.4,0,.05),.08)
    for i in range(4):
        q=min(1,max(0,u*4-i))
        if q>0: c.move_to(-s*.45,-s*.15+i*s*.24);[c.line_to(-s*.45+s*.9*q*j/12,-s*.15+i*s*.24+s*.04*math.sin(j*2.1+i)) for j in range(1,13)];c.set_source_rgb(.12,.12,.4);c.set_line_width(s*.06);c.stroke()
    c.restore()
def frame(n):
    k=Kadr(n);t=k.t;f=k.img;P=T.kd(t);P2_=T.k2(t);h=T.hero(t)
    if t<T.BU: f=kopbal(k,f,P2_,t,0,g=ZLO if t<4.6 else A(WOW,cl=.3))
    else:
        for sg in(-1,1): d=t-T.BU;z=1.3+(7+sg)*d-6*d*d;f=sh2(k,f,('fr','it')[sg>0],A(WOW,cl=.35),(T.BX-1+sg*(1+2.5*d),T.BY+1-7*d,z),.27,rot=d*9*sg,S=ST(t,2.)) if z>0 else f
    G=dict(us=blink(A(HA,yaw=-.2,px=-.4),t),br=A(WOW,yaw=-.3,px=-.7,cl=.1),au=A(SMI,yaw=-.3,px=-.6));G['in']=A(CALM,yaw=-.2,px=-.6)
    with bez('au') if 0 else open('/dev/null'): f=ekip(k,f,G,h,T.mesto)
    C=lok_((-1.0,-.35,1.28),P);wr=.7<t<3.3;g=blink(tk(A(SUS,U=.17,D=.18,bt=0,yaw=.10,px=.2,py=.45 if wr else 0),4,k.f,0,.27),k.f,.3)
    f=sh2(k,f,'de',g,C,.33,rot=.03*s_(t*5),S=ST(t,.4),**RIC)
    # штраф
    e=ss(t,.4,.7);kl=ss(t,3.5,3.8);A_=[C[0]-.42,C[1]-.62,C[2]-.05-.7*(1-e)];B_=lok_((-.30,-1.15,1.14),P);u=ss(t,.9,3.2)
    if t<4.25:
        X=[mx(a,b,kl) for a,b in zip(A_,B_)];x,y,z,p=k.P(X);f=k.za(f,lambda q:ov(q,lambda c:bumaga(c,x,y,.20*p,-.06+.03*s_(t*13)+.25*kl,u)),z-.35)
        if t<3.6: px=x+(-.10+.22*((t*1.7)%1))*p;f=ruki(ov(f,lambda c:(c.move_to(px,y+(.02+.10*u)*p),c.line_to(px+.07*p,y-.10*p+(.02+.10*u)*p),c.set_line_cap(1),c.set_source_rgb(.1,.1,.2),c.set_line_width(.03*p),c.stroke())),[(px+.09*p,y+(-.10+.10*u)*p,.0011*p,.3,1)]) if wr else f;f=ruk(k,f,[((X[0],X[1]+.16,X[2]-.14),0,-1,.0010)],.6)
    elif t<4.62:                                                      # сорвало ветром
        w=(t-4.25)/.37;D=lok_((.0,-1.05,1.22),P2_);X=[mx(a,b,w) for a,b in zip(lok_((-.30,-1.15,1.14),T.kd(4.25)),D)];X[1]=mx(lok_((-.30,-1.15,1.14),P)[1],D[1],w);X[2]+=.9*math.sin(math.pi*w);x,y,z,p=k.P(X);f=ov(f,lambda c:bumaga(c,x,y,.20*p*(1+.5*w),w*9,1)) if z>.7 else f
    elif t<T.BU: x,y,z,p=k.P(lok_((0,-1.0,1.20),P2_));f=k.za(f,lambda q:ov(q,lambda c:bumaga(c,x,y,.34*p,.05*s_(t*21),1)),z-.6)
    f=isk(k,f,(T.BX,T.BY+1,1),T.BU,60,1.4)
    for i,(a,x,y,R) in enumerate(((T.BU+.04,0,0,2.6),(T.BU+.22,1.4,-2,2.2),(T.BU+.40,-1.6,-1.5,2.0),(T.BU+.62,.6,-4.,2.6))): f=babah(k,f,(T.BX+x,T.BY+y,1.1),a,R,i)
    f=dymm(k,f,(T.BX-3,T.BY+5,.3),4.95,8,1.,(.86,.82,.9),.8)
    return fin(f,k.f,4,573000+k.f*3000,600000+k.f*22000)
main(frame)
