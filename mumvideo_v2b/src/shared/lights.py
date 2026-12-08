"""Lighting + desk-scene helpers shared by shots 4-7."""
import bpy, math
from common import *; from blocky_characters import *; from rooms import *
def night_lights(lap_light=True):
    light_area((-1.6,-1.8,2.4),(-0.9,1.4,1.1),40,'#8aa8ff',2.5,'key')       # cool key
    light_area((1.8,-1.5,1.6),(-0.9,1.4,1.0),14,'#f4b9a0',2.5,'fill')        # warm fill
    light_point((-1.9,2.3,1.9),10,'#ffd9a0',0.2,'rim')                        # lamp rim
def desk_scene(night=True,screen='blank',dx=-0.9):
    """Dima seated at desk facing +y, laptop in front of him. returns (dima, laptop_mat, laptop_root)"""
    R=room(night=night,wx=1.9)
    for o in [o for o in bpy.data.objects if o.name.startswith(('bedframe','mattress','pillow','blanket','chairback'))]: hide(o)
    lap,lm,lp,ll=laptop((dx,1.9,0.8),rz=0.0,tex=UI.laptop_screen(screen))
    ll.data.energy=22
    d=make('dima',(dx,1.12,-0.07),rz=math.pi,seated=True)
    for i in (0,1): arm(d,i,0,-1.15,0.0)
    return d,lm,lap
def face_inset(t0,t1,dur,off,s=0.2,pos=(0.095,0.2,-1.0),cam=None):
    """Dima head parented to the camera as a picture-in-picture 'face inset' (real 3D, lit)."""
    h=make('dima',(0,0,0),rz=0); headonly(h)
    h.root.parent=cam; h.root.scale=(s,s,s); h.root.rotation_euler=(-math.pi/2,0,0)
    h.root.location=(pos[0],pos[1]-1.33*s,pos[2])
    plate=box('inplate',(0.13,0.012,0.13),(pos[0],pos[1],pos[2]-0.12*s),'#1b1b34',cam,bv=0.01)
    plate.rotation_euler=(math.pi/2,0,0)
    mouth_keys(h.mouth,'dima',off,dur)
    for o in [h.root,plate]:
        for x in [o]+[c for c in o.children_recursive if not c.hide_render]:
            x.hide_render=True; x.keyframe_insert('hide_render',frame=1)
            x.hide_render=False; x.keyframe_insert('hide_render',frame=f(t0))
            x.hide_render=True; x.keyframe_insert('hide_render',frame=f(t1))
            const(x,['hide_render'])
    return h
