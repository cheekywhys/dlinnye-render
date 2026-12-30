# вставка «эфир»: ролик глазами зрителя на экране телефона, 15 кусков по 18 кадров
import cv2,numpy as np,os
R='/home/claude/';D=R+'cn_MN';os.makedirs(D,exist_ok=True)
CL=[('cn_A',22),('cn_B',470),('cn_P',372),('c_K',330),('cn_Q1',236),('cn_Q3',690),('cn_Q5',900),('cn_S1',425),('cn_Q7',500),('cn_Q8',345),('cn_Q9',640),('cn_R1',85),('cn_S2',520),('cn_R3',535),('cn_R5',150)]
W,H=1920,1080;pw,ph=1500,844;x0,y0=(W-pw)//2,(H-ph)//2
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def rr(x,y,w,h,r):
    qx=np.abs(xx-(x+w/2))-(w/2-r);qy=np.abs(yy-(y+h/2))-(h/2-r);d=np.hypot(np.maximum(qx,0),np.maximum(qy,0))+np.minimum(np.maximum(qx,qy),0)-r;return np.clip(.5-d,0,1)[...,None]
body=rr(x0-34,y0-34,pw+68,ph+68,70);edge=rr(x0-42,y0-42,pw+84,ph+84,78);scr=rr(x0,y0,pw,ph,40);sh=cv2.GaussianBlur(edge,(0,0),40)[...,None];cam=rr(x0-24,H/2-60,14,120,7)
n=0
for i,(d,a) in enumerate(CL):
    for j in range(18):
        f=cv2.imread('%s%s/%05d.jpg'%(R,d,a+int(j*1.6)));f=cv2.resize(f,(W,H)) if f.shape[1]!=W else f;f=f.astype(np.float32)
        z=1+.05*j/18;bg=cv2.GaussianBlur(cv2.resize(f,(W//4,H//4)),(0,0),12);bg=cv2.resize(bg,(W,H))*.45;g=bg*(1-.6*sh);g=g*(1-edge)+np.float32([70,62,66])*edge;g=g*(1-body)+np.float32([18,14,16])*body
        s=cv2.resize(f,(pw,ph),interpolation=cv2.INTER_AREA);p=np.zeros_like(f);p[y0:y0+ph,x0:x0+pw]=s;g=g*(1-scr)+p*scr;g=g*(1-cam)+8*cam
        if j<3: g=g+(255-g)*(.38-.13*j)
        M=np.float32([[z,0,(1-z)*W/2],[0,z,(1-z)*H/2]]);dx=(9*(1 if i%2 else -1))*max(0,3-j)/3;M[0,2]+=dx;g=cv2.warpAffine(g,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        cv2.imwrite('%s/%05d.jpg'%(D,n),np.clip(g,0,255).astype(np.uint8),[1,94]);n+=1
print(n)
