# run.py — кусок съёмки: python3 run.py <часть> <всего частей> <план g1:1383,g2:2512,…> [кадры для сверки g5:300,…]
import sys,os,subprocess,shutil,time
k,n=int(sys.argv[1]),int(sys.argv[2]);plan=[(q[0],int(q[1]),int(q[2]) if len(q)>2 else 0) for q in (x.split(':') for x in sys.argv[3].split(','))];still=[x.split(':') for x in (sys.argv[4] if len(sys.argv)>4 else '').split(',') if x]
H='/home/claude/';FR=H+'kadry/';OUT=os.environ.get('OUT','out');os.makedirs(OUT,exist_ok=True);CPU=os.cpu_count() or 2;env=dict(os.environ,OMP_NUM_THREADS='1');T=sum(q[1] for q in plan);a0,b0=T*k//n,T*(k+1)//n;g=0;t0=time.time()
def shoot(m,a,b):
    w=min(CPU,b-a);L=[(m,a+(b-a)*o//w,a+(b-a)*(o+1)//w) for o in range(w)];L=[j for j in L if j[1]<j[2]];act=[];go=lambda j:subprocess.Popen(['/usr/bin/python3.12','-W','ignore',j[0]+'.py','r',str(j[1]),str(j[2]),FR+j[0]],cwd=H+'gta',env=env)
    while L or act:
        while L and len(act)<CPU: j=L.pop(0);act.append([go(j),j,0]);time.sleep(1)
        for q in act[:]:
            r=q[0].poll()
            if r is None: continue
            act.remove(q)
            if r:
                if q[2]>=4: sys.exit(f'ошибка съёмки {q[1]}')
                print('повтор',q[1],r,flush=True);act.append([go(q[1]),q[1],q[2]+1])
        time.sleep(.5)
if k==0:
    for m,i in still: shoot(m,int(i),int(i)+1);shutil.copy(FR+f'{m}/{int(i):04d}.jpg',f'{OUT}/still_{m}_{int(i):05d}.jpg')
for m,c,s in plan:
    a,b=max(a0,g)-g,min(b0,g+c)-g
    if a<b:
        G=g+a;a+=s;b+=s;shoot(m,a,b);miss=[i for i in range(a,b) if not os.path.exists(FR+f'{m}/{i:04d}.jpg')]
        if miss: sys.exit(f'нет кадров: {m} {miss[:3]}')
        f=f'{OUT}/seg_{G:06d}.mp4';subprocess.run(['ffmpeg','-y','-v','error','-framerate','30','-start_number',str(a),'-i',FR+f'{m}/%04d.jpg','-frames:v',str(b-a),'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','medium','-crf','18','-g','60','-bf','0','-video_track_timescale','30000',f],check=True);print(f,b-a,'кадров',round(time.time()-t0),'с',flush=True)
    g+=c
