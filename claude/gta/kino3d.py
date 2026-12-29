# kino3d.py — общее для настоящих 3D-сцен: материалы города и мест, вся техника, экземпляры, съёмка кадра со смазом и карта глубины
# подключать: AK=[масштаб,проб,папка]; exec(open('kino3d.py').read())
import sys,os
GDR='/home/claude/gta/';sys.path[:0]=[GDR,'/home/claude/z']
_g=open(GDR+'gorod.py').read();_g=_g[:_g.index("if VID in('tupik'")];sys.argv=['x',AK[0],AK[1],AK[2],'nope','0','0'];exec(_g)
from mathutils import Matrix,Euler
import numpy as np
_t=open(GDR+'teh.py').read();MIG=0;KTO='x'
_NS=dict(globals());exec(_t[_t.index('FONT=bpy.data'):_t.index('MD=dict(')],_NS)
_p=open(GDR+'pred3d.py').read();exec(_p[_p.index('def sejf():'):_p.index('MD.update(')],_NS)
ZAP=bpy.data.collections.new('zapas')                                  # склад образцов: в сцену не входит
KOL={}
def novye(fn,*a):                                                     # что создала функция
    was=set(s.collection.objects);r=fn(*a);return [o for o in s.collection.objects if o not in was],r
def _koleso(x,y,r,w,sg,*a,**k):                                       # колесо — на своей оси, чтобы крутилось
    nw,_=novye(_K0,x,y,r,w,sg,*a,**k);bpy.context.view_layer.update();e=bpy.data.objects.new('os',None);s.collection.objects.link(e);e.location=(x,y,r);e['r']=r;m=Matrix.Translation((-x,-y,-r))
    for o in nw: o.parent=e;o.matrix_parent_inverse=m
_K0=_NS['koleso'];_NS['koleso']=_koleso
def koll(n,fn,*a):                                                    # образец как коллекция
    nw,_=novye(fn,*a);c=bpy.data.collections.new(n);KOL[n]=c
    for o in nw: s.collection.objects.unlink(o);c.objects.link(o)
    return c
def ekz(n):                                                          # экземпляр: пустышка с коллекцией
    e=link('e_'+n,None);e.instance_type='COLLECTION';e.instance_collection=KOL[n];return e
def prok(r,col=(.6,.5,.5)):                                           # невидимый шар: даёт тень и отражение вместо нарисованного героя
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,segments=24,ring_count=12);o=bpy.context.object;o.data.materials.append(mat('prok%d'%len(bpy.data.objects),col,.6));o.visible_camera=False;return o
def tochka(e,c,r=.3): L_=bpy.data.lights.new('p','POINT');L_.energy=e;L_.color=c;L_.shadow_soft_size=r;o=link('p',L_);o.visible_glossy=False;return o
def prozh(e,c,an=70,bl=.6,r=.12): L_=bpy.data.lights.new('sp','SPOT');L_.energy=e;L_.color=c;L_.spot_size=math.radians(an);L_.spot_blend=bl;L_.shadow_soft_size=r;return link('sp',L_)
def poza(o,P):                                                       # P=(x,y,z,поворот z,тангаж x,крен y) или матрица
    if P is None: o.hide_render=True;return
    o.hide_render=False
    if isinstance(P,Matrix): o.matrix_world=P;return
    x,y,z,a,p,r=(tuple(P)+(0,)*6)[:6];o.location=(x,y,z);o.rotation_mode='QUATERNION';o.rotation_quaternion=(Matrix.Rotation(a,3,'Z')@Matrix.Rotation(p,3,'X')@Matrix.Rotation(r,3,'Y')).to_quaternion()
_KAD=[]
def klyuch(o,fr):
    o.keyframe_insert('location',frame=fr);o.keyframe_insert('rotation_quaternion' if o.rotation_mode=='QUATERNION' else 'rotation_euler',frame=fr);_KAD.append(o) if o not in _KAD else None
def liney():
    for o in _KAD:
        ac=o.animation_data.action
        for fc in ([c for l_ in ac.layers for st in l_.strips for b in st.channelbags for c in b.fcurves] if not hasattr(ac,'fcurves') or ac.is_action_layered else ac.fcurves):
            for k in fc.keyframe_points: k.interpolation='LINEAR'
def chist():
    for o in _KAD: o.animation_data_clear()
    _KAD.clear()
def nastr(ex=.3,ws=.55,thr=.12):
    setup(ex,ws);s.cycles.denoising_quality='BALANCED';s.cycles.adaptive_threshold=thr;s.render.use_motion_blur=True;s.render.motion_blur_shutter=1.;s.render.motion_blur_position='START';s.view_layers[0].use_pass_z=True;s.render.use_persistent_data=True
def snyat(p,stav,t0,t1,cam_):                                         # stav(t) расставляет всё и возвращает список подвижных объектов
    chist()
    for fr,t in((0,t0),(1,t1)):
        for o in stav(t,fr): klyuch(o,fr)
    liney();s.frame_set(0);bpy.ops.render.render(write_still=False);R=bpy.data.images['Render Result'];im=s.render.image_settings;im.media_type='IMAGE';im.file_format='JPEG';im.quality=94;R.save_render(p+'.jpg')
    im.media_type='MULTI_LAYER_IMAGE';im.file_format='OPEN_EXR_MULTILAYER';im.color_depth='32';R.save_render('/tmp/_z.exr')
    import OpenEXR;P=OpenEXR.File('/tmp/_z.exr',separate_channels=True);z=None
    for q in P.parts:
        for n,c in q.channels.items():
            if n.lower().endswith(('depth.z','depth.v')) or n.split('.')[-1]=='Z' and 'epth' in n: z=c.pixels
    assert z is not None,[list(q.channels) for q in P.parts]
    np.savez_compressed(p+'.npz',z=np.where(z<120,z*50,60000).astype(np.uint16))
