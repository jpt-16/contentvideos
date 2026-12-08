import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'shared'))
from common import *; from blocky_characters import *; from rooms import *; from lights import *; from props import *
a=argv(); N=120; OFF=31.0
if not a['only']: a['only']=','.join(str(i) for i in range(1,109))     # frames 109-120 = freeze of frame 108 (copied in encode step)
sc=setup(N,a); world('#14143a',0.05)
R=room(night=True,wx=1.9)
for o in [o for o in bpy.data.objects if o.name.startswith(('bedframe','mattress','pillow','blanket','chairback'))]: hide(o)
night_lights()
light_area((0,-2.2,2.6),(0,0.8,1.0),40,'#ffe2c0',3,'face')
box('chair2',(0.5,0.5,0.07),(0.55,0.75,0.42),'#4b5563',bv=0.02); box('chair2leg',(0.07,0.07,0.4),(0.55,0.75,0.2),'#2d3340',bv=0.01)
d=make('dima',(0.55,0.7,-0.07),rz=-0.35,seated=True); rig_idle(d,5.0,1)
mouth_keys(d.mouth,'dima',OFF,5.0)
look(d,[(0,0,0),(1.0,0.25,0.0),(1.3,0.25,0.0)])
brows(d,0,0.0,0.0)
m=make('mama',(-0.6,0.8,0),rz=0.35); rig_idle(m,5.0,2); mouth_keys(m.mouth,'mama',OFF,5.0)
for i in (0,1): arm(m,i,0,-0.15,0)
brows(m,0,0.0,0.35); brows(m,0.2,-0.2,0.5)
look(m,[(0,0,0),(0.2,0.0,0.05),(1.2,0.1,0.0),(1.9,-0.15,0.0),(2.2,-0.3,0)])
# slipped bun: slides sideways/down with a wobble, pin falls
m.bun.location=(0,0.02,m.HEAD+0.1); m.bun.keyframe_insert('location',frame=f(0))
m.bun.location=(0,0.02,m.HEAD+0.1); m.bun.keyframe_insert('location',frame=f(0.25))
m.bun.location=(0.16,0.02,m.HEAD+0.0); m.bun.keyframe_insert('location',frame=f(0.4))
m.bun.location=(0.27,0.02,m.HEAD-0.12); m.bun.keyframe_insert('location',frame=f(0.55))
# phone call at 1.96
for i in (0,1): arm(m,i,1.8,-0.15,0)
arm(m,1,2.1,-2.55,0.2)
ph=phone_obj((0,0,0),UI.phone()); ph.rotation_euler=(0,0,0)
vis(ph,0,False); vis(ph,1.96,True)
hz=m.LEG+m.TORSO+0.2
ph.location=(-0.6-0.27,0.8-0.05,hz); ph.keyframe_insert('location',frame=f(1.96)); ph.location=(-0.6-0.27,0.8-0.04,hz+0.02); ph.keyframe_insert('location',frame=f(2.2))
ph.parent=None
rings((0.55,0.7,0.02),0.0,r1=1.0)
# vignette
from PIL import Image, ImageDraw, ImageFilter
cam,t=camera(40)
vps=[]
for k,(r0,al) in enumerate([(0.95,120),(0.8,190),(0.6,235)]):
    W,H=540,960; im=Image.new('L',(W,H),0); px=im.load()
    cx,cy=W/2,H/2
    for y in range(H):
        for x in range(W):
            dd=(((x-cx)/cx)**2+((y-cy)/cy)**2)**0.5/1.41
            v=max(0.0,(dd-(r0*0.5))/(1.0-r0*0.5)); px[x,y]=int(min(1,v**1.4)*al)
    rgba=Image.merge('RGBA',(Image.new('L',(W,H),0),)*3+(im,)); p=os.path.join(ROOT,'src','ui','vig%d.png'%k); rgba.save(p); vps.append(p)
vm=tex_mat(vps[0],emit=1.0,key='vig',alpha=True)
vp=plane('vig',0.5,0.888,(0,0,-0.3),vm,cam,rot=(0,0,0))
vis(vp,0,False); vis(vp,2.8,True)
cam_keys(cam,t,[(0,(0.0,-3.4,1.25),(0.0,0.8,1.0),34),(1.9,(0.1,-2.8,1.25),(0.0,0.8,1.05),42),(1.96,(-1.4,-1.6,1.55),(-0.6,0.8,1.5),46),(3.6,(-1.2,-1.35,1.55),(-0.62,0.8,1.5),54)])
shake(cam,0.25,0.03); finish_shake(cam)
def cb(i):
    t=(i-1)/30.0
    set_tex(vm,vps[0] if t<3.1 else (vps[1] if t<3.4 else vps[2]))
render(a,N,'shot_07',cb)
