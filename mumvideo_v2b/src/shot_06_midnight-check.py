import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'shared'))
from common import *; from blocky_characters import *; from rooms import *; from lights import *; from props import *
a=argv(); N=180; OFF=25.0
sc=setup(N,a); world('#14143a',0.05)
sc.render.use_motion_blur=True; sc.render.motion_blur_shutter=0.25
d,lm,lap=desk_scene(True,'doc',dx=-0.9); rig_idle(d,6.0,1)
night_lights()
mouth_keys(d.mouth,'dima',OFF,6.0)
for k in range(8):
    arm(d,k%2,k*0.05,-1.15-0.1*(k%2==0),0)
look(d,[(0,0,0.1),(4.95,0,0.1),(5.1,-1.0,0.0),(6.0,-1.0,0.0)])
# door on the right wall, hall light behind
hinge=door_set(x=3.0,y=0.9,open_a=0.0)
box('hall',(0.1,1.0,2.2),(3.2,0.9,1.1),'#fbe9a8',bv=0,emit=2.0)
light_point((3.5,0.9,1.6),90,'#fbe9a8',0.3,'hall')
hinge.rotation_euler=(0,0,0); hinge.keyframe_insert('rotation_euler',frame=f(0.4)-1)
hinge.rotation_euler=(0,0,-1.55); hinge.keyframe_insert('rotation_euler',frame=f(0.4)+4)
hinge.rotation_euler=(0,0,-1.45); hinge.keyframe_insert('rotation_euler',frame=f(0.4)+9); hinge.rotation_euler=(0,0,-1.5); hinge.keyframe_insert('rotation_euler',frame=f(0.4)+13)
# Mama
m=make('mama',(3.4,0.95,0)); rig_idle(m,6.0,2); mouth_keys(m.mouth,'mama',OFF,6.0)
vis(m.root,0,False); vis(m.root,0.45,True)
for tt,x,y,rz in [(0.45,3.4,0.95,-math.pi/2),(1.3,-0.25,1.05,-math.pi/2),(1.55,-0.25,1.05,-math.pi),(3.9,-0.25,1.05,-math.pi),(4.0,-0.25,1.05,-math.pi)]:
    m.root.location=(x,y,0); m.root.keyframe_insert('location',frame=f(tt)); m.root.rotation_euler=(0,0,rz); m.root.keyframe_insert('rotation_euler',frame=f(tt))
lin(m.root,['location'])
brows(m,0,0.0,0.35)
for i in (0,1): arm(m,i,0.45,-0.2,0); arm(m,i,1.3,-0.2,0); arm(m,i,1.6,-1.5,0)
arm(m,0,4.0,-1.5,0); arm(m,0,4.4,-0.4,0)
look(m,[(0,0,0),(3.9,0,0.05),(4.2,-1.4,0.0),(6.0,-1.4,0.0)])
brows(m,4.0,0.0,0.35); brows(m,4.2,-0.25,0.5)
for g in m.glints: g.scale=(0.01,0.01,0.01); g.keyframe_insert('scale',frame=f(3.95)); g.scale=(1.4,1.4,1.4); g.keyframe_insert('scale',frame=f(4.05)); g.scale=(1,1,1); g.keyframe_insert('scale',frame=f(4.3))
# magnifier
mg=magnifier((0.0,1.55,1.45),0.0)
gl=[o for o in mg.children if o.name.startswith('magglass')][0]; gl.data.materials[0]=mat('#cfeaff',0.0,key='glassmag',alpha=0.18)
vis(mg,0,False); vis(mg,1.4,True)
for tt,x,z in [(1.4,-0.1,1.5),(1.9,-1.25,1.0),(2.3,-0.55,1.12),(2.7,-1.15,0.95),(3.6,-0.6,1.05),(4.0,-0.4,1.15),(4.4,-0.2,0.8)]:
    mg.location=(x,1.62,z); mg.keyframe_insert('location',frame=f(tt))
rings((-0.9,1.1,0.02),0.5)
# camera
cam,t=camera(38)
ks=[(0,(-2.4,-1.3,1.5),(0.2,1.0,1.1),28),(0.4,(-2.4,-1.3,1.5),(0.2,1.0,1.1),28),(1.4,(-2.1,-0.6,1.45),(-0.2,1.1,1.1),36),
 (2.0,(-1.9,0.55,1.3),(-0.85,1.9,0.98),50),(3.9,(-1.7,0.85,1.2),(-0.85,1.9,0.97),58),
 (3.97,(-1.7,0.85,1.2),(-0.85,1.9,0.97),58),(4.0,(2.2,0.2,1.5),(-0.6,1.1,1.25),42),(6.0,(1.7,0.3,1.45),(-0.55,1.1,1.25),50)]
cam_keys(cam,t,ks)
shake(cam,0.45,0.06); shake(cam,4.0,0.025); finish_shake(cam)
def cb(i):
    t=(i-1)/30.0
    if t<2.6: p=UI.laptop_screen('doc')
    elif t<3.95: p=UI.checker(pct=int(100*(t-2.6)/1.3/5)*5)
    else: p=UI.checker(result=True)
    set_tex(lm,p)
render(a,N,'shot_06',cb)
