import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'shared'))
from common import *; from blocky_characters import *; from rooms import *
a=argv(); N=90; OFF=0.0
sc=setup(N,a); world('#1b1a3a',0.04)
R=room(night=True,wx=0.85)
lap,lm,lp,ll=laptop((0.35,1.95,0.8),rz=0.0,tex=UI.laptop_screen('blank'))
ll.data.energy=30; ll.location=(0.0,-0.5,0.3)
d=make('dima',(-0.2,1.2,0.02),seated=True); rig_idle(d,3.0,0)
box('chairseat2',(0.5,0.5,0.07),(-0.2,1.2,0.42),'#4b5563',bv=0.02)
# whisper glances L-R-L : t 0.5-1.8 (6 frames each)
look(d,[(0,0,0),(0.5,0,0),(0.7,0.5,0),(0.9,0.5,0),(1.1,-0.5,0),(1.3,-0.5,0),(1.5,0.5,0),(1.8,0,0)])
mouth_keys(d.mouth,'dima',OFF,3.0)   # no dima line here -> stays closed; whisper loop added below
# whisper mouth loop t 0.6-1.6 (6 Hz) with no voice line (whisper SFX only)
for i in range(int(1.0*30)):
    ph=i%5; d.mouth.scale=(1,1,1) if ph<3 else (1,1,0.12); d.mouth.keyframe_insert('scale',frame=f(0.6)+i)
d.mouth.scale=(1,1,0.12); d.mouth.keyframe_insert('scale',frame=f(1.6)+1); const(d.mouth,['scale'])
# Mama in the dark window (glints only + bun)
m=make('mama',(0.85,2.15,0.28),scale=1.0); headonly(m); m.root.rotation_euler=(0,0,0)
for g in m.glints: g.scale=(0.01,0.01,0.01); g.keyframe_insert('scale',frame=f(1.7)); g.scale=(1,1,1); g.keyframe_insert('scale',frame=f(2.4))
m.head.scale=(0.01,0.01,0.01); m.head.keyframe_insert('scale',frame=f(1.7)); m.head.scale=(1,1,1); m.head.keyframe_insert('scale',frame=f(1.9))
light_point((0.85,1.6,1.7),8,'#6b7bd6',0.3,'rimmama')
light_area((-0.4,-1.5,2.2),(-0.2,1.2,1.2),22,'#8aa8ff',2)
cam,t=camera(40)
# zoom 1.4x -> 1.0x snap by 0.5 ; then push-in on window reflection last 8 frames
cam_keys(cam,t,[(0,(0.3,-1.9,1.45),(0.3,1.5,1.3),56),(0.5,(0.3,-1.9,1.45),(0.3,1.5,1.3),40),(2.72,(0.3,-1.9,1.45),(0.3,1.5,1.3),40),(3.0,(0.6,-1.4,1.55),(0.85,2.1,1.62),66)])
shake(cam,2.72,0.04); finish_shake(cam)
render(a,N,'shot_01')
