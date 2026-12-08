import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'shared'))
from common import *; from blocky_characters import *; from rooms import *
a=argv(); N=150; OFF=3.0
sc=setup(N,a); world('#2a2650',0.15)
R=room(night=False,wx=1.9)
# raised bed in the middle (Dima hides under it)
for o in [o for o in bpy.data.objects if o.name.startswith(('bedframe','mattress','pillow','blanket'))]: hide(o)
BX=0.2
for lx in (-0.6,0.6):
    for ly in (0.2,1.6): box('bleg',(0.08,0.08,0.7),(BX+lx,ly,0.35),'#6b4a2e',bv=0.01)
box('bframe2',(1.4,1.8,0.12),(BX,0.9,0.76),'#8b5e3c',bv=0.02)
box('matt2',(1.3,1.7,0.2),(BX,0.9,0.92),'#6c8de0',bv=0.05)
box('pillow2',(0.6,0.35,0.12),(BX,1.55,1.06),'#f4f1ff',bv=0.05)
box('blanket2',(1.32,0.9,0.08),(BX,0.55,1.04),'#e4605a',bv=0.05)
box('rug',(2.6,2.2,0.01),(0.2,0.4,0.005),'#f2b8c6',bv=0)
# dark under the bed: black box inside back so only eyes visible
box('shadowbox',(1.7,0.05,0.7),(BX,1.9,0.35),'#08060f',bv=0)
# Dima head-only peeking out from under the bed
d=make('dima',(BX+0.15,1.0,-0.85)); headonly(d)
rig_idle(d,5.0,1,bob=0.0)
look(d,[(0,0,0),(1.0,0.0,0),(1.2,0.12,0.0),(2.2,0.12,0)])
mouth_keys(d.mouth,'dima',OFF,5.0)
# cardboard cutout (flat) in front of the bed edge : blank face, NO mouth
CX=-0.45; CY=-0.25
cut=empty('cutout',(CX,CY,0)); 
box('cbody',(0.5,0.03,0.55),(0,0,0.55),'#c9a56e',cut,bv=0.004)
box('cstar',(0.1,0.035,0.1),(0,-0.003,0.62),'#ffd23f',cut,bv=0.001,rot=(0,0.78,0))
box('cleg1',(0.18,0.03,0.4),(-0.12,0,0.2),'#a8884f',cut,bv=0.004); box('cleg2',(0.18,0.03,0.4),(0.12,0,0.2),'#a8884f',cut,bv=0.004)
box('carmL',(0.12,0.03,0.4),(-0.31,0,0.62),'#b8935c',cut,bv=0.004)
box('carmR',(0.12,0.03,0.3),(0.28,-0.003,0.78),'#b8935c',cut,bv=0.004,rot=(0,0.5,0))
fm=tex_mat(UI.cutout_face(),emit=0.25,key='cutface',alpha=True)
plane('cface',0.46,0.46,(0,-0.02,1.05),fm,cut,rot=(math.pi/2,0,0))
box('chairhair',(0.46,0.03,0.12),(0,0.0,1.3),'#111118',cut,bv=0.004)
box('brace',(0.05,0.5,0.03),(0,0.2,0.5),'#8b5e3c',cut,bv=0.003,rot=(0.7,0,0))
# slide into place t 0..0.6 (scrape)
cut.location=(CX-1.4,CY,0); cut.keyframe_insert('location',frame=f(0)); cut.location=(CX,CY,0); cut.keyframe_insert('location',frame=f(0.6))
# doorway at back right with warm hall light + Mama
box('doorhole',(0.95,0.12,2.15),(1.9,2.47,1.07),'#fbe9a8',bv=0,emit=2.2)
hl=light_point((1.9,1.9,1.2),180,'#fbe9a8',0.3,'hall')
m=make('mama',(1.9,2.25,0.0),rz=0); rig_idle(m,5.0,2); mouth_keys(m.mouth,'mama',OFF,5.0)
vis(m.root,0,False); vis(m.root,0.2,True)
m.root.location=(2.6,2.3,0); m.root.keyframe_insert('location',frame=f(0.2)); m.root.location=(1.9,2.0,0); m.root.keyframe_insert('location',frame=f(1.2))
m.root.location=(1.9,2.0,0); m.root.keyframe_insert('location',frame=f(2.2))
vis(m.root,2.3,False)    # she crouches: swap to the upside-down Mama
m2=make('mama',(0.0,0.05,0),rz=0); m2.root.location=(BX-0.4,-0.25,1.88); m2.root.rotation_euler=(0,math.pi,0)
mouth_keys(m2.mouth,'mama',OFF,5.0)
vis(m2.root,0,False); vis(m2.root,2.3,True)
for g in m2.glints: g.scale=(1,1,1)
light_area((-1.5,-2.5,2.4),(0,1,0.6),110,'#ffe2b8',3,'key'); light_area((2.5,-2,1.5),(0,1,0.5),50,'#9ab4ff',3,'fill')
light_point((BX,-0.3,0.45),4,'#8090c0',0.2,'underbed')
cam,t=camera(36)
cam_keys(cam,t,[(0,(0.5,-2.6,0.38),(0.3,1.2,0.5),36),(0.6,(0.3,-2.4,0.36),(0.25,1.2,0.5),34),
 (2.28,(0.2,-2.2,0.34),(0.2,1.2,0.45),32),
 (2.30,(0.3,-1.6,0.40),(BX-0.1,0.2,0.62),38),(3.8,(0.2,-1.5,0.42),(BX-0.2,0.2,0.62),42),
 (3.82,(-0.3,-3.0,0.5),(-0.45,-0.25,0.85),34),(5.0,(-0.38,-2.3,0.5),(-0.45,-0.25,1.0),44)])
shake(cam,2.3,0.02); finish_shake(cam)
# interpolation: cuts at 2.28->2.30 and 3.8->3.82 are 1 frame apart already
render(a,N,'shot_02')
