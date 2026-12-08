"""Shared Blender helpers: scene setup, keyframes, camera, materials, mouth timing. Deterministic (no random)."""
import bpy, math, json, os, sys, mathutils
from mathutils import Vector
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
FPS=30
def argv():
    a=sys.argv; a=a[a.index('--')+1:] if '--' in a else []
    d={'out':'build/test/','frames':None,'only':None,'scale':50,'samples':10}
    i=0
    while i<len(a):
        k=a[i].lstrip('-'); d[k]=a[i+1]; i+=2
    return d
def hexc(h,a=1.0):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    c=[(x/12.92 if x<=0.04045 else ((x+0.055)/1.055)**2.4) for x in c]
    return (c[0],c[1],c[2],a)
_mats={}
def mat(color,rough=0.45,emit=0.0,key=None,alpha=1.0,metal=0.0):
    k=key or (color,rough,emit,alpha)
    if k in _mats: return _mats[k]
    m=bpy.data.materials.new('m'+str(len(_mats))); m.use_nodes=True
    b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=hexc(color)
    b.inputs['Roughness'].default_value=rough
    if 'Metallic' in b.inputs: b.inputs['Metallic'].default_value=metal
    if emit>0:
        b.inputs['Emission Color'].default_value=hexc(color); b.inputs['Emission Strength'].default_value=emit
    if alpha<1: b.inputs['Alpha'].default_value=alpha; m.blend_method='BLEND' if hasattr(m,'blend_method') else None
    _mats[k]=m; return m
def tex_mat(path,emit=1.2,key=None,alpha=False):
    k=key or ('tex',path)
    if k in _mats: return _mats[k]
    m=bpy.data.materials.new('t'+str(len(_mats))); m.use_nodes=True
    nt=m.node_tree; nt.nodes.clear()
    t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(path); t.image.colorspace_settings.name='sRGB'
    t.interpolation='Linear'
    e=nt.nodes.new('ShaderNodeEmission'); e.inputs['Strength'].default_value=emit
    o=nt.nodes.new('ShaderNodeOutputMaterial')
    nt.links.new(t.outputs['Color'],e.inputs['Color'])
    if alpha:
        tr=nt.nodes.new('ShaderNodeBsdfTransparent'); mx=nt.nodes.new('ShaderNodeMixShader')
        nt.links.new(t.outputs['Alpha'],mx.inputs['Fac']); nt.links.new(tr.outputs[0],mx.inputs[1]); nt.links.new(e.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],o.inputs['Surface'])
    else: nt.links.new(e.outputs[0],o.inputs['Surface'])
    _mats[k]=m; return m
def swap_tex(m,path):
    n=[x for x in m.node_tree.nodes if x.type=='TEX_IMAGE'][0]
    n.image=_img(path)
_imgs={}
def _img(p):
    if p not in _imgs:
        _imgs[p]=bpy.data.images.load(p)
    return _imgs[p]
def setup(frames, a):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    _mats.clear(); _imgs.clear()
    sc=bpy.context.scene
    sc.frame_start=1; sc.frame_end=frames; sc.render.fps=FPS
    sc.render.resolution_x=1080; sc.render.resolution_y=1920
    sc.render.resolution_percentage=int(a['scale'])
    sc.render.engine='CYCLES'
    cy=sc.cycles; cy.samples=int(a['samples']); cy.use_denoising=True; cy.device='CPU'
    cy.seed=7; cy.use_animated_seed=False
    try: cy.denoiser='OPENIMAGEDENOISE'
    except Exception: pass
    cy.use_adaptive_sampling=True; cy.adaptive_threshold=0.05; cy.max_bounces=3; cy.diffuse_bounces=2; cy.glossy_bounces=2; cy.transmission_bounces=2
    sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGB'
    sc.view_settings.view_transform='Standard'; sc.view_settings.look='None'
    sc.render.film_transparent=False
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True
    return sc
def world(color,strength=0.6):
    w=bpy.context.scene.world; b=w.node_tree.nodes['Background']
    b.inputs['Color'].default_value=hexc(color); b.inputs['Strength'].default_value=strength
def f(t): return int(round(t*FPS))+1
def K(o,path,keys,interp=None,idx=None):
    """keys=[(t,value),...] value scalar or tuple; sets keyframes at f(t)."""
    for t,v in keys:
        setattr(o,path,v) if idx is None else None
        if idx is None: o.keyframe_insert(path,frame=f(t))
        else:
            getattr(o,path)[idx]=v; o.keyframe_insert(path,index=idx,frame=f(t))
    if interp:
        ad=o.animation_data
        if ad and ad.action:
            for fc in _fcurves(ad.action):
                if fc.data_path==path:
                    for kp in fc.keyframe_points: kp.interpolation=interp
def _fcurves(action):
    try: return list(action.fcurves)
    except Exception:
        out=[]
        for l in action.layers:
            for s in l.strips:
                for cb in s.channelbags: out+=list(cb.fcurves)
        return out
def lin(o,paths=None):
    ad=o.animation_data
    if not(ad and ad.action): return
    for fc in _fcurves(ad.action):
        if paths is None or fc.data_path in paths:
            for kp in fc.keyframe_points: kp.interpolation='LINEAR'
def const(o,paths=None):
    ad=o.animation_data
    if not(ad and ad.action): return
    for fc in _fcurves(ad.action):
        if paths is None or fc.data_path in paths:
            for kp in fc.keyframe_points: kp.interpolation='CONSTANT'
def empty(name='e',loc=(0,0,0),parent=None):
    e=bpy.data.objects.new(name,None); bpy.context.scene.collection.objects.link(e); e.location=loc
    if parent: e.parent=parent
    return e
def bevel(o,w=0.012,seg=2):
    m=o.modifiers.new('bv','BEVEL'); m.width=w; m.segments=seg; m.limit_method='ANGLE'
def box(name,size,loc=(0,0,0),color='#999999',parent=None,bv=0.012,rough=0.45,emit=0.0,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.name=name
    o.scale=size; o.location=loc; o.rotation_euler=rot
    bpy.ops.object.transform_apply(scale=True)
    if bv: bevel(o,min(bv,min(size)*0.4))
    o.data.materials.append(mat(color,rough,emit))
    if parent: o.parent=parent
    return o
def sphere(name,r,loc=(0,0,0),color='#999999',parent=None,scale=(1,1,1),rough=0.4,emit=0.0,seg=24):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,segments=seg,ring_count=seg//2); o=bpy.context.object; o.name=name
    o.location=loc; o.scale=scale; bpy.ops.object.shade_smooth()
    o.data.materials.append(mat(color,rough,emit))
    if parent: o.parent=parent
    return o
def cyl(name,r,h,loc=(0,0,0),color='#999999',parent=None,rot=(0,0,0),rough=0.45,emit=0.0,seg=24):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,vertices=seg); o=bpy.context.object; o.name=name
    o.location=loc; o.rotation_euler=rot
    o.data.materials.append(mat(color,rough,emit))
    if parent: o.parent=parent
    return o
def torus(name,R,r,loc=(0,0,0),color='#222',parent=None,rot=(math.pi/2,0,0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=28,minor_segments=8); o=bpy.context.object; o.name=name
    o.location=loc; o.rotation_euler=rot; bpy.ops.object.shade_smooth()
    o.data.materials.append(mat(color,0.3))
    if parent: o.parent=parent
    return o
def plane(name,w,h,loc=(0,0,0),material=None,parent=None,rot=(math.pi/2,0,0)):
    bpy.ops.mesh.primitive_plane_add(size=1); o=bpy.context.object; o.name=name
    o.scale=(w,h,1); o.location=loc; o.rotation_euler=rot
    bpy.ops.object.transform_apply(scale=True)
    if material: o.data.materials.append(material)
    if parent: o.parent=parent
    return o
def light_area(loc,target,energy,color='#ffffff',size=2.0,name='L'):
    d=bpy.data.lights.new(name,'AREA'); d.energy=energy; d.color=hexc(color)[:3]; d.size=size
    o=bpy.data.objects.new(name,d); bpy.context.scene.collection.objects.link(o); o.location=loc
    aim(o,target); return o
def light_point(loc,energy,color='#ffffff',r=0.1,name='P'):
    d=bpy.data.lights.new(name,'POINT'); d.energy=energy; d.color=hexc(color)[:3]; d.shadow_soft_size=r
    o=bpy.data.objects.new(name,d); bpy.context.scene.collection.objects.link(o); o.location=loc; return o
def aim(o,target):
    d=Vector(target)-Vector(o.location); o.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
def camera(lens=40):
    c=bpy.data.cameras.new('cam'); c.lens=lens; c.sensor_fit='VERTICAL'; c.sensor_height=36
    c.dof.use_dof=False
    o=bpy.data.objects.new('cam',c); bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera=o
    tgt=empty('camtgt'); tc=o.constraints.new('TRACK_TO'); tc.target=tgt; tc.track_axis='TRACK_NEGATIVE_Z'; tc.up_axis='UP_Y'
    return o,tgt
def cam_keys(cam,tgt,keys,lens=None):
    """keys=[(t,(camloc),(tgtloc),lens)]"""
    for k in keys:
        t=k[0]; cam.location=k[1]; cam.keyframe_insert('location',frame=f(t))
        tgt.location=k[2]; tgt.keyframe_insert('location',frame=f(t))
        if len(k)>3 and k[3]: cam.data.lens=k[3]; cam.data.keyframe_insert('lens',frame=f(t))
SH=[1.0,-0.55,0.4,-0.22,0.1,-0.04,0.0]
def shake(cam,t0,amp=0.03,keys=None):
    """damped shake over 8 frames applied as extra location offset on a parent-less empty: we add to camera's own keys via delta_location."""
    for i,s in enumerate(SH):
        cam.delta_location=(amp*s*(1 if i%2==0 else -1)*0.8,amp*0.3*s,amp*s*(-1 if i%2==0 else 1)*0.7)
        cam.keyframe_insert('delta_location',frame=f(t0)+i)
def shake_reset(cam):
    pass
def finish_shake(cam):
    ad=cam.animation_data
    if ad and ad.action:
        for fc in _fcurves(ad.action):
            if fc.data_path=='delta_location':
                for kp in fc.keyframe_points: kp.interpolation='LINEAR'
def render(a,frames,name,cb=None):
    sc=bpy.context.scene; out=os.path.join(ROOT,a['out']); os.makedirs(out,exist_ok=True)
    lst=[int(x) for x in a['only'].split(',')] if a['only'] else list(range(1,frames+1))
    import time
    for i in lst:
        sc.frame_set(i)
        if cb: cb(i)
        sc.render.filepath=os.path.join(out,'frame_%04d.png'%i)
        t=time.time(); bpy.ops.render.render(write_still=True); print('frame',i,round(time.time()-t,1),flush=True)
# ---- voice timings ----
_VT=None
def voice():
    global _VT
    if _VT is None: _VT=json.load(open(os.path.join(ROOT,'audio','voice_timings.json')))['lines']
    return _VT
def speaking(spk,t_final):
    for l in voice():
        if l['speaker']==spk and l['words'][0]['start']-0.02<=t_final<=l['words'][-1]['end']+0.05: return True
    return False
def mouth_keys(mouth,spk,off,dur,open_s=(1,1,1),shut_s=(1,1,0.12),axis=None):
    """mouth: object scaled to open/close at 6 Hz only while spk speaks. off = shot start in final video."""
    n=int(dur*FPS)
    prev=None
    for i in range(n):
        tt=off+i/FPS
        if speaking(spk,tt):
            ph=int((tt-off)*FPS)%5
            s=open_s if ph<3 else shut_s
        else: s=shut_s
        if s!=prev:
            mouth.scale=s; mouth.keyframe_insert('scale',frame=i+1); prev=s
    const(mouth,['scale'])

def headonly(c):
    for o in list(c.hip.children):
        if o.type=='MESH': o.hide_render=True
    for a in c.arms+c.legs:
        for o in a.children_recursive: o.hide_render=True
def hide(o,on=True):
    for x in [o]+list(o.children_recursive): x.hide_render=on; x.hide_viewport=on
def vis(o,t,on):
    """keyframe visibility of o (and children) at time t"""
    for x in [o]+list(o.children_recursive):
        x.hide_render=not on; x.keyframe_insert('hide_render',frame=f(t))
def set_tex(m,path):
    n=[x for x in m.node_tree.nodes if x.type=='TEX_IMAGE'][0]; n.image=_img(path)
def lock(cam):
    pass
