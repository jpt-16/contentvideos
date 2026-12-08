import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'shared'))
from common import *; from blocky_characters import *; from rooms import *; from lights import *; from props import *
a=argv(); N=150; OFF=20.0
sc=setup(N,a); world('#14143a',0.05)
REQ='Write my essay'; REPLY='My dog, Biscuit. He ran away.'
d,lm,lap=desk_scene(True,'blank',dx=-0.9); rig_idle(d,5.0,1)
night_lights()
# draft card (UI plane standing on the desk)
dm=tex_mat(UI.laptop_screen('draft',words=0,lines=0),emit=0.8,key='draftcard')
box('dstand',(0.3,0.04,0.03),(-0.28,1.78,0.775),'#9aa0ae',bv=0.005)
dc=plane('draftcard',0.34,0.232,(-0.28,1.8,0.9),dm,rot=(math.pi/2,0,0.18))
vis(dc,0,False); vis(dc,3.5,True)
# Dima types in bursts 3.95-5.0
for k in range(int(1.1*10)):
    t=3.95+k*0.1; arm(d,k%2,t,-1.15-0.12*(k%2==0),0)
look(d,[(0,0,0),(0.8,0,0.12),(3.9,0,0.12),(4.5,0,0.05)])
# flashback zone
FX=-14; street(FX)
dg,legs,tail=dog((FX-0.3,0.6,0)); 
df=make('dima',(FX-0.9,-0.2,0),rz=0,scale=0.8)  # faces -y by default; turn to +y
df.root.rotation_euler=(0,0,math.pi)
for i in (0,1): arm(df,i,2.5,-1.4,0)
vis(df.root,0,False); vis(df.root,2.4,True); vis(df.root,3.55,False)
for o in [dg]: vis(o,0,False); vis(o,2.4,True); vis(o,3.55,False)
dg.location=(FX-0.3,0.6,0); dg.keyframe_insert('location',frame=f(2.5)); dg.location=(FX-0.1,7.0,0); dg.keyframe_insert('location',frame=f(3.5)); lin(dg,['location'])
for k in range(0,int(1.0*30),4):
    s=1 if (k//4)%2==0 else -1
    for j,lg in enumerate(legs):
        lg.rotation_euler=(0.7*s*(1 if j%2==0 else -1),0,0); lg.keyframe_insert('rotation_euler',frame=f(2.5)+k)
tail.rotation_euler=(0.3,0,0.4); tail.keyframe_insert('rotation_euler',frame=f(2.5)); tail.rotation_euler=(0.3,0,-0.4); tail.keyframe_insert('rotation_euler',frame=f(3.0)); tail.rotation_euler=(0.3,0,0.4); tail.keyframe_insert('rotation_euler',frame=f(3.5))
# camera
cam,t=camera(40)
A=((-0.1,0.8,1.15),(-0.75,1.9,0.95),56)
ks=[(0,A[0],A[1],A[2]),(2.3,(-0.15,0.8,1.15),(-0.75,1.9,0.95),52),
 (2.40,(-0.15,0.8,1.15),(-0.75,1.9,0.95),52),(2.43,(FX+0.4,-5.0,1.1),(FX-0.4,2.0,0.7),36),(3.5,(FX+0.2,-3.8,1.1),(FX-0.3,3.5,0.7),36),
 (3.53,(0.35,0.2,1.45),(-0.6,1.9,0.95),36),(5.0,(0.2,0.55,1.3),(-0.6,1.9,0.95),50)]
cam_keys(cam,t,ks)
shake(cam,2.1,0.02); finish_shake(cam)
face_inset(0.0,1.0,5.0,OFF,cam=cam)
# iris wipe plane on camera
from PIL import Image, ImageDraw
W,H=512,910; im=Image.new('RGBA',(W,H),(0,0,0,255)); dr=ImageDraw.Draw(im); dr.ellipse((W/2-120,H/2-120,W/2+120,H/2+120),fill=(0,0,0,0))
ip=os.path.join(ROOT,'src','ui','iris.png'); im.save(ip)
iris=plane('iris',0.5,0.888,(0,0,-0.3),tex_mat(ip,emit=1.0,key='iris',alpha=True),cam,rot=(0,0,0))
OP,CL=3.2,0.002
for tt,s in [(0,OP),(2.2,OP),(2.4,CL),(2.5,CL),(2.7,OP),(3.3,OP),(3.5,CL),(3.55,CL),(3.75,OP),(5.0,OP)]:
    iris.scale=(s,s,s); iris.keyframe_insert('scale',frame=f(tt))
lin(iris,['scale'])
def st(i):
    t=(i-1)/30.0
    if t<0.8: return UI.carnile(req=REQ,q=1)
    if t<2.15:
        n=min(len(REPLY),int((t-0.8)*22)); return UI.carnile(req=REQ,q=1,inp=REPLY[:n])
    if t<3.55: return UI.carnile(req=REQ,q=1,reply=REPLY)
    if t<3.95: return UI.carnile(req=REQ,typing=t-3.5)
    return UI.carnile(req=REQ,q=1,q2=True,qpop=min(1,(t-3.95)/0.3))
def cb(i):
    t=(i-1)/30.0; set_tex(lm,st(i))
    p=max(0.0,min(1.0,(t-3.95)/1.0)); set_tex(dm,UI.laptop_screen('draft',words=650*p,lines=int(26*p)))
render(a,N,'shot_05',cb)
