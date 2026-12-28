# run3d.py - run one 3D render job: {"n":0,"s":"gta/gorod.py","a":["1","24","out/","pered","0","1"]}
import json,os,re,subprocess,sys,time
j=json.loads(os.environ['J']);s=j['s'];assert re.fullmatch(r'[\w/]+\.py',s);t=time.time()
r=subprocess.run([sys.executable,'claude/'+s,*map(str,j['a'])]).returncode;print('sec',round(time.time()-t),flush=True);sys.exit(r)
