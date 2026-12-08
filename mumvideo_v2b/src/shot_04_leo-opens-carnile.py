import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'shared'))
from common import *; from blocky_characters import *; from rooms import *; from lights import *
a=argv(); N=180; OFF=14.0
sc=setup(N,a); world('#1b1a3a',0.05)
d,lm,lap=desk_scene(True,'blank'); rig_idle(d,6.0,1)
night_lights()
look(d,[(0,0,0),(2.6,0,0),(3.0,0.0,0.1),(4.7,0,0.1),(5.2,0,0)])
cam,t=camera(40)
cam_keys(cam,t,[(0,(0.5,-0.5,1.5),(-0.8,1.9,1.0),34),(1.0,(0.4,-0.2,1.4),(-0.85,1.9,0.98),38),(2.4,(0.1,0.55,1.25),(-0.8,1.9,0.95),50),(6.0,(-0.1,0.8,1.15),(-0.75,1.9,0.95),56)])
shake(cam,0.8,0.02); shake(cam,3.0,0.03); finish_shake(cam)
face_inset(3.0,5.4,6.0,OFF,cam=cam)
REQ='Write my essay'
def st(i):
    t=(i-1)/30.0
    if t<0.8: return UI.laptop_screen('blank')
    if t<1.2: return UI.carnile()
    if t<2.0:
        n=int((t-1.2)*18); return UI.carnile(inp=REQ[:n])
    if t<2.2: return UI.carnile(req=REQ,reqpop=min(1,(t-2.0)/0.15))
    if t<3.0: return UI.carnile(req=REQ,typing=t-2.2)
    return UI.carnile(req=REQ,q=1,qpop=min(1,(t-3.0)/0.3))
def cb(i): set_tex(lm,st(i))
render(a,N,'shot_04',cb)
