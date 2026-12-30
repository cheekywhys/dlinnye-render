# общее: сцена, камера, кадр с глубиной
import sys,os,time,math;sys.path[:0]=['/home/claude/gran']
import numpy as np,bpy
from mathutils import Vector
import plan
Q,SP,OUT,A,B=float(sys.argv[1]),int(sys.argv[2]),sys.argv[3],int(sys.argv[4]),int(sys.argv[5]);ST=int(sys.argv[6]) if len(sys.argv)>6 else 1
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU'
def link(n,me): o=bpy.data.objects.new(n,me);s.collection.objects.link(o);return o
def mat(n,col=(1,1,1),r=.6,**k):
    M=bpy.data.materials.new(n);M.use_nodes=True;I=M.node_tree.nodes['Principled BSDF'].inputs;I['Base Color'].default_value=(*col,1);I['Roughness'].default_value=r
    for a,v in k.items(): I[a.replace('_',' ')].default_value=v
    return M
def noise(M,sc,c0,c1,bump=0,bd=.02,scale=(1,1,1),lo=.35,hi=.65,det=5):
    T=M.node_tree;N=T.nodes.new;L=T.links.new;b=T.nodes['Principled BSDF'];g=N('ShaderNodeNewGeometry');m=N('ShaderNodeMapping');m.inputs['Scale'].default_value=scale;L(g.outputs['Position'],m.inputs[0]);n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=det;L(m.outputs[0],n.inputs['Vector'])
    r=N('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=lo;e[1].position=hi;e[0].color=(*c0,1);e[1].color=(*c1,1);L(n.outputs[0],r.inputs[0]);L(r.outputs[0],b.inputs['Base Color'])
    if bump: B_=N('ShaderNodeBump');B_.inputs['Strength'].default_value=bump;B_.inputs['Distance'].default_value=bd;L(n.outputs[0],B_.inputs['Height']);L(B_.outputs[0],b.inputs['Normal'])
    M['m']=1;return M,m
def mesh(n,v,f,M,smooth=True):
    me=bpy.data.meshes.new(n);v=np.asarray(v,np.float32);f=np.asarray(f,np.int32);me.vertices.add(len(v));me.vertices.foreach_set('co',v.ravel());me.loops.add(f.size);me.loops.foreach_set('vertex_index',f.ravel());me.polygons.add(len(f));me.polygons.foreach_set('loop_start',np.arange(0,f.size,f.shape[1],dtype=np.int32))
    if smooth: me.polygons.foreach_set('use_smooth',np.ones(len(f),bool))
    me.update();me.validate();me.materials.append(M);return link(n,me)
def solnce(e,rot,c,a): L=bpy.data.lights.new('s','SUN');L.energy=e;L.color=c;L.angle=a;o=link('s',L);o.rotation_euler=rot;return o
def nebo(c,e): w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(*c,1);b.inputs[1].default_value=e;return w
PROP=lambda f:True
def zapusk(DV=lambda t:None):
    C=bpy.data.cameras.new('c');CA=link('c',C);C.sensor_width=36;C.clip_end=500;C.clip_start=.02;s.camera=CA;CA.rotation_mode='QUATERNION';R=s.render;R.resolution_x=int(1920*Q);R.resolution_y=int(1080*Q);c=s.cycles;c.samples=SP;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.use_adaptive_sampling=True;c.adaptive_threshold=.05;c.max_bounces=4;c.transparent_max_bounces=6;c.caustics_reflective=False
    s.view_settings.view_transform='Standard';s.view_settings.look='None';R.use_persistent_data=True;s.view_layers[0].use_pass_z=True;os.makedirs(OUT,exist_ok=True)
    for f in range(A,B,ST):
        if not PROP(f): continue
        p='%s/%05d'%(OUT,f)
        if os.path.exists(p+'.npz'): continue
        t=f/30;tt=time.time();a,b,fl=plan.kam(t);a=Vector(a);CA.location=a;CA.rotation_quaternion=(Vector(b)-a).to_track_quat('-Z','Y');C.lens=fl;DV(t)
        bpy.ops.render.render(write_still=False);r=bpy.data.images['Render Result'];im=R.image_settings;im.media_type='IMAGE';im.file_format='JPEG';im.quality=95;r.save_render(p+'.jpg');im.media_type='MULTI_LAYER_IMAGE';im.file_format='OPEN_EXR_MULTILAYER';im.color_depth='32';r.save_render('/tmp/_z%d.exr'%os.getpid())
        import OpenEXR;z=None
        for q in OpenEXR.File('/tmp/_z%d.exr'%os.getpid(),separate_channels=True).parts:
            for n,c_ in q.channels.items():
                if n.lower().endswith(('depth.z','depth.v')) or n.split('.')[-1]=='Z' and 'epth' in n: z=c_.pixels
        np.savez_compressed(p+'.npz',z=z.clip(0,1000).astype(np.float32).round(4));print(f,round(time.time()-tt,1),flush=True)
