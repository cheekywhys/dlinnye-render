# скелет зверя: позы и перенос вершин (numpy, без Блендера)
import numpy as np,math
def R(ax,a): c,s=math.cos(a),math.sin(a);return np.array({'y':[[c,0,s],[0,1,0],[-s,0,c]],'x':[[1,0,0],[0,c,-s],[0,s,c]],'z':[[c,-s,0],[s,c,0],[0,0,1]]}[ax])
class Skel:
    def __init__(k,KOST): k.K=KOST;k.i={q[0]:i for i,q in enumerate(KOST)};k.a=[np.array(q[2],float) for q in KOST];k.b=[np.array(q[3],float) for q in KOST]
    def poza(k,p):                                                     # p: кость → (ry,rx,rz[,s]); → M (n,3,4). ry<0 — нос вверх
        M=[]
        for n,par,_,_ in k.K:
            q=p.get(n,(0,0,0));L=R('z',q[2])@R('x',q[1])@R('y',q[0])*(q[3] if len(q)>3 else 1);a=k.a[k.i[n]]
            if par is None: o=np.array(p.get('_',(0,0,0)),float);M.append((L,a-L@a+o))
            else: A,t=M[k.i[par]];M.append((A@L,A@(a-L@a)+t))
        return np.array([np.c_[A,t] for A,t in M])
    def ten(k,M,v,w): A=np.einsum('vi,ijk->vjk',w,M);return np.einsum('vjk,vk->vj',A[:,:,:3],v)+A[:,:,3],A
def napr(A,d): q=np.einsum('vjk,vk->vj',A[:,:,:3],d);return q/(np.linalg.norm(q,axis=1)[:,None]+1e-9)
