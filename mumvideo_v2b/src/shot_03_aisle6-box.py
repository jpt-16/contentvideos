import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'shared'))
from common import *; from blocky_characters import *; from rooms import *; from props import *
a=argv(); N=180; OFF=8.0
sc=setup(N,a); world('#3a3566',0.25)
sc.render.use_motion_blur=True; sc.render.motion_blur_shutter=0.3
R=room(night=False,wx=-1.9)
for o in [o for o in bpy.data.objects if o.name.startswith(('bedframe','mattress','pillow','blanket'))]: hide(o)
box('doorhole',(0.95,0.12,2.15),(1.9,2.47,1.07),'#fbe9a8',bv=0,emit=2.2)
light_point((1.9,1.9,1.4),120,'#fbe9a8',0.3,'hall')
light_area((0,-2.5,2.4),(0,0.8,0.6),120,'#ffe9d0',3,'key')
light_point((0,-1.2,0.9),40,'#8ab4ff',0.3,'tvglow')
# ---- Dima on the floor with controller; becomes a box
d=make('dima',(0,0.8,-0.42),seated=True); rig_idle(d,6.0,1)
for i in (0,1): arm(d,i,0,-1.15,0.0)
ctl=controller((0,-0.05,0.58),d.hip) if False else controller((0,0.38,0.12))
look(d,[(0,0,0),(1.4,0,0),(1.5,0.0,-0.1),(1.9,0,0)])
mouth_keys(d.mouth,'dima',OFF,6.0)
vis(d.root,0,True); vis(d.root,3.55,False)
vis(ctl,0,True); vis(ctl,3.55,False)
bx=cardboard_box((0,0.8,0),(0.8,0.8,0.8),name='cbox')
vis(bx,0,False); vis(bx,3.55,True)
bx.scale=(1.3,1.3,0.6); bx.keyframe_insert('scale',frame=f(3.55)); bx.scale=(0.95,0.95,1.1); bx.keyframe_insert('scale',frame=f(3.65)); bx.scale=(1,1,1); bx.keyframe_insert('scale',frame=f(3.8))
tt=3.8
while tt<6.0:
    bx.scale=(1,1,1); bx.keyframe_insert('scale',frame=f(tt)); bx.scale=(1.02,1.02,1.06); bx.keyframe_insert('scale',frame=f(tt+0.55)); tt+=1.1
# ---- supermarket zone S at x=+10
SX=10
box('sfloor',(9,9,0.1),(SX,0.5,-0.05),'#cfd3dc',bv=0,rough=0.5)
box('sback',(9,0.1,3.4),(SX,2.6,1.7),'#f2e9c9',bv=0,rough=0.9)
shelf((SX-1.6,1.9,1.9),w=1.6,rz=0); shelf((SX+1.6,1.9,1.9),w=1.6,rz=0)
signm=tex_mat(UI.aisle_sign(),emit=1.0,key='sign6')
plane('sign6',0.9,0.58,(SX,1.2,2.55),signm)
light_area((SX,-2,3.2),(SX,1.5,1),220,'#ffffff',3,'storekey')
mm=make('mama',(SX,1.5,0),scale=1.0); rig_idle(mm,6.0,2); mouth_keys(mm.mouth,'mama',OFF,6.0)
arm(mm,1,0,-2.6,0.25)
ph=phone_obj((SX+0.30,1.35,mm.LEG+mm.TORSO+0.2),UI.phone()); ph.rotation_euler=(0,0,0.3)
look(mm,[(0,0,0),(2.0,0,0),(2.3,0,0.0)])
# ---- Mama at the doorway (zone D) from 4.6 s
md=make('mama',(2.6,2.3,0)); rig_idle(md,6.0,3); mouth_keys(md.mouth,'mama',OFF,6.0)
vis(md.root,0,False); vis(md.root,4.5,True)
md.root.location=(2.6,2.3,0); md.root.keyframe_insert('location',frame=f(4.5)); md.root.location=(1.9,2.1,0); md.root.keyframe_insert('location',frame=f(5.0)); md.root.location=(1.0,1.5,0); md.root.keyframe_insert('location',frame=f(6.0))
look(md,[(4.5,0,0),(5.0,-0.4,0.2),(6.0,-0.6,0.35)])
brows(md,0,0.0,0.35)
rings((0,0.8,0.02),0.55); rings((0,0.8,0.02),2.15)
cam,t=camera(40)
D=((0,-2.8,1.0),(0,0.8,0.62)); S=((SX,-2.4,1.15),(SX,1.5,1.05))
def whip(t0,A,B): return [(t0,A[0],A[1],40),(t0+0.16,B[0],B[1],40)]
ks=[(0,D[0],D[1],48),(0.4,D[0],D[1],40)]
ks+=whip(0.4,D,S)+[(1.3,S[0],S[1],40)]+whip(1.3,S,D)+[(2.0,D[0],D[1],40)]+whip(2.0,D,S)+[(3.5,S[0],S[1],42)]+whip(3.5,S,D)
ks=[k for i,k in enumerate(ks)]
ks+=[(5.0,(0.4,-2.5,1.0),(0.4,0.9,0.7),46),(6.0,(0.7,-1.9,0.95),(0.6,1.0,0.8),58)]
# dedupe times keeping last for equal frames
cam_keys(cam,t,ks)
shake(cam,3.55,0.03); finish_shake(cam)
render(a,N,'shot_03')
