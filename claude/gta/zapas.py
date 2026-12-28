s=open('gl.py').read()
s=s.replace("        while not os.path.exists(p): i=(i-1)%64;p=s.d+'%03d.jpg'%i","        n_=0\n        while not os.path.exists(p) and n_<64: i=(i-1)%64;n_+=1;p=s.d+'%03d.jpg'%i\n        if n_>=64: p=GD+'zapas.jpg'")
open('gl.py','w').write(s)
