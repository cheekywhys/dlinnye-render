exec(open('/home/claude/gran/bl0.py').read())
K=np.load('/home/claude/gran/karta.npz');X0,X1,Y0,Y1,PX=K['ext'];land=K['land'];z=K['z'].astype(np.float32);H,W=land.shape;ix=np.arange(H*W).reshape(H,W);x=X0+np.arange(W)/PX;y=Y1-np.arange(H)/PX;XX,YY=np.meshgrid(x,y);V=np.c_[XX.ravel(),YY.ravel(),z.ravel()].astype(np.float32)
q=land[:-1,:-1]&land[1:,:-1]&land[:-1,1:]&land[1:,1:];F=np.c_[ix[:-1,:-1][q],ix[1:,:-1][q],ix[1:,1:][q],ix[:-1,1:][q]];p=np.pad(q,1);E=[]
j,i=np.nonzero(q&~p[:-2,1:-1]);E.append(np.c_[ix[j,i],ix[j,i+1]]);j,i=np.nonzero(q&~p[2:,1:-1]);E.append(np.c_[ix[j+1,i+1],ix[j+1,i]]);j,i=np.nonzero(q&~p[1:-1,:-2]);E.append(np.c_[ix[j+1,i],ix[j,i]]);j,i=np.nonzero(q&~p[1:-1,2:]);E.append(np.c_[ix[j,i+1],ix[j+1,i+1]]);E=np.vstack(E)
# сгладить берег: крайние точки — к середине соседей
for _ in range(6):
    S=np.zeros((H*W,2),np.float32);N=np.zeros(H*W,np.float32);np.add.at(S,E[:,0],V[E[:,1],:2]);np.add.at(S,E[:,1],V[E[:,0],:2]);np.add.at(N,E[:,0],1);np.add.at(N,E[:,1],1);k=N>0;V[k,:2]=.4*V[k,:2]+.6*S[k]/N[k,None]
u,inv=np.unique(F,return_inverse=True);ML=mat('land',(.42,.42,.42),.8);mesh('land',V[u],inv.reshape(F.shape),ML)
ob,_=noise(mat('bereg',r=.85),30,(.55,.30,.12),(.92,.68,.36),.5,.01,(1,1,4));a,b=V[E[:,0]],V[E[:,1]];c,d=b.copy(),a.copy();c[:,2]=d[:,2]=-.04;n=len(E);k=np.arange(n);mesh('sk',np.vstack([a,b,c,d]),np.c_[k,k+3*n,k+2*n,k+n],ob,False)
im=bpy.data.images.new('sea',W,H);im.colorspace_settings.name='sRGB';im.pixels.foreach_set(np.dstack([K['sea'][::-1].astype(np.float32)/255,np.ones((H,W),np.float32)]).astype(np.float32).ravel());im.pack()
M=mat('more',r=.22,Coat_Weight=.25);T=M.node_tree;N_=T.nodes.new;L=T.links.new;b=T.nodes['Principled BSDF'];g=N_('ShaderNodeNewGeometry');mp=N_('ShaderNodeMapping');mp.vector_type='TEXTURE';mp.inputs['Location'].default_value=(X0,Y0,0);mp.inputs['Scale'].default_value=(X1-X0,Y1-Y0,1);ti=N_('ShaderNodeTexImage');ti.image=im;ti.extension='EXTEND';L(g.outputs['Position'],mp.inputs[0]);L(mp.outputs[0],ti.inputs[0]);L(ti.outputs[0],b.inputs['Base Color'])
nz=N_('ShaderNodeTexNoise');nz.noise_dimensions='4D';nz.inputs['Scale'].default_value=16;nz.inputs['Detail'].default_value=3;L(g.outputs['Position'],nz.inputs['Vector']);B_=N_('ShaderNodeBump');B_.inputs['Strength'].default_value=.12;B_.inputs['Distance'].default_value=.02;L(nz.outputs[0],B_.inputs['Height']);L(B_.outputs[0],b.inputs['Normal'])
mesh('sea',[(X0-9,Y0-9,0),(X1+9,Y0-9,0),(X1+9,Y1+9,0),(X0-9,Y1+9,0)],[(0,1,2,3)],M)
solnce(3.6,(math.radians(46),math.radians(-18),math.radians(-35)),(1,.95,.86),.03);nebo((.62,.76,1.),.75)
def DV(t): nz.inputs['W'].default_value=t*.5
PROP=lambda f:f<=495 or f>=1112
zapusk(DV)
