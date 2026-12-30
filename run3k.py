# run3k.py — часть ролика: 3D-ключи (или готовые из прошлого запуска) + сборка кадров в mp4
import json,os,subprocess,sys,time
j=json.loads(os.environ['J']);iz=os.environ.get('IZ','');Q,S=os.environ.get('QS','.75 8').split();n,g,a,b=j['n'],j['g'],int(j['a']),int(j['b']);F='/home/claude/gran/f';t=time.time();os.makedirs('out',exist_ok=True);os.makedirs('kl',exist_ok=True);ks=[k for k in j['k'].split(',') if k]
if g=='pr':                                                            # проба «поезд»: свой мир и своя сборка
    subprocess.run('tar xJf claude/p/pak.txz -C /home/claude',shell=True,check=True);W='/home/claude/poezd'
    ne=[k for k in ks if not os.path.exists('kl/%05d.npz'%int(k))]
    if ne: subprocess.run(['python',W+'/mir3d.py',Q,S,os.path.abspath('kl'),'poezd','0','0','1',','.join(ne)],cwd=W,stdout=sys.stdout)
    assert all(os.path.exists('kl/%05d.npz'%int(k)) for k in ks);print('ключи',round(time.time()-t),flush=True);P=[]
    for i in range(4):
        x,y=a+(b-a)*i//4,a+(b-a)*(i+1)//4;P.append(subprocess.Popen(['/usr/bin/python3.12',W+'/f/kadry.py',os.path.abspath('kl'),'r',str(x),str(y),os.path.abspath('out/pr_%05d.mp4'%x)],env={**os.environ,'OMP_NUM_THREADS':'1'}))
    R=[p.wait() for p in P];print('готово',round(time.time()-t),R,flush=True);sys.exit(max(R))
sh=lambda *c,**k:subprocess.run(list(c),check=True,**k)
if ks:
    ne=[k for k in ks if not os.path.exists('kl/%05d.npz'%int(k))];print('ключей',len(ks),'снять',len(ne),flush=True)
    if ne: subprocess.run(['python',F+'/snyat.py',g,Q,S,os.path.abspath('kl'),'0','1',','.join(ne)],cwd=F,stdout=sys.stdout)
    assert all(os.path.exists('kl/%05d.npz'%int(k)) for k in ks)
print('ключи',round(time.time()-t),flush=True);m=min(4,max(1,(b-a)//20));P=[]
for i in range(m):
    x,y=a+(b-a)*i//m,a+(b-a)*(i+1)//m;P.append(subprocess.Popen(['/usr/bin/python3.12',F+'/sbor_gl.py',g,str(x),str(y),os.path.abspath('kl'),os.path.abspath('out/%s_%05d.mp4'%(g,x))],env={**os.environ,'OMP_NUM_THREADS':'1'}))
R=[p.wait() for p in P];print('готово',round(time.time()-t),R,flush=True);sys.exit(max(R))
