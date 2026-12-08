"""Small reusable props: radar rings, supermarket shelves, controller, etc."""
import bpy, math
from common import *
def rings(loc,t0,color='#e5484d',n=3,frames=12,gap=3,r1=1.3):
    """Mama radar: 3 red rings expanding on the floor, 12 frames each."""
    for k in range(n):
        o=torus('ring%d'%k,1.0,0.025,loc,color,rot=(0,0,0)); o.data.materials[0]=mat(color,0.5,emit=4.0,key=('ring',color))
        s=f(t0)+k*gap
        o.hide_render=True; o.keyframe_insert('hide_render',frame=1)
        o.hide_render=False; o.keyframe_insert('hide_render',frame=s)
        o.hide_render=True; o.keyframe_insert('hide_render',frame=s+frames)
        o.scale=(0.15,0.15,0.15); o.keyframe_insert('scale',frame=s)
        o.scale=(r1,r1,r1); o.keyframe_insert('scale',frame=s+frames-1)
        lin(o,['scale']); const(o,['hide_render'])
def shelf(loc,w=1.2,h=1.8,rz=0.0,cols=('#e5484d','#ffd23f','#6c8de0','#7bd88f','#f2b8c6')):
    r=empty('shelf',loc); r.rotation_euler=(0,0,rz)
    box('shelfbody',(w,0.4,h),(0,0,h/2),'#d9d2f0',r,bv=0.02)
    for lv in range(5):
        z=0.25+lv*0.34
        box('plank',(w,0.42,0.04),(0,-0.01,z),'#b9aedc',r,bv=0.005)
        for i in range(6):
            c=cols[(i+lv*2)%len(cols)]
            box('prod',(w/7,0.22,0.22),(-w/2+0.12+i*(w-0.15)/5,-0.1,z+0.13),c,r,bv=0.015)
    return r
def controller(loc,parent=None):
    r=empty('ctrl',loc,parent)
    box('cbody',(0.2,0.1,0.07),(0,0,0),'#2b2b3a',r,bv=0.02)
    box('cbtn',(0.025,0.02,0.02),(0.06,-0.055,0.01),'#e5484d',r,bv=0.004,emit=1.0)
    box('cbtn2',(0.025,0.02,0.02),(0.03,-0.055,-0.005),'#7bd88f',r,bv=0.004,emit=1.0)
    return r
def dog(loc):
    """Blocky dog (Biscuit). Faces +y. returns (root, legs[4], tail)"""
    r=empty('dog',loc)
    box('dbody',(0.24,0.55,0.24),(0,0,0.34),'#d9a95e',r,bv=0.03)
    h=box('dhead',(0.22,0.24,0.22),(0,0.36,0.46),'#d9a95e',r,bv=0.035)
    box('dsnout',(0.12,0.12,0.1),(0,0.5,0.42),'#f0cf94',r,bv=0.02)
    box('dnose',(0.05,0.03,0.04),(0,0.57,0.44),'#1b1b26',r,bv=0.01)
    for s in (-1,1): box('dear',(0.07,0.08,0.16),(s*0.13,0.33,0.52),'#8a5a2b',r,bv=0.02)
    legs=[]
    for sx in (-1,1):
        for sy in (-0.2,0.2):
            lg=empty('dleg',(sx*0.08,sy,0.24),r); box('dlegb',(0.07,0.07,0.24),(0,0,-0.12),'#c4914a',lg,bv=0.015); legs.append(lg)
    tail=empty('dtail',(0,-0.3,0.42),r); box('dtailb',(0.05,0.05,0.2),(0,-0.02,0.08),'#8a5a2b',tail,bv=0.01,rot=(-0.5,0,0))
    return r,legs,tail
def street(cx):
    """night street zone centred on x=cx (flashback)"""
    box('fground',(14,24,0.1),(cx,6,-0.05),'#2b2f4d',bv=0,rough=0.9)
    box('fwalk',(3.0,24,0.12),(cx-2.3,6,0.0),'#4a4f78',bv=0,rough=0.9)
    box('fcurb',(0.1,24,0.16),(cx-0.8,6,0.02),'#6d73a0',bv=0)
    for i,(hx,hy,hw,hh) in enumerate([(-5.5,3,2.4,2.6),(-5.5,7,2.4,3.4),(-5.5,11,2.4,2.2),(4.5,5,2.6,3.0),(4.5,10,2.6,2.4)]):
        box('house',(hw,2.4,hh),(cx+hx,hy,hh/2),['#6a5fa8','#8a6fb0','#5b6aa8'][i%3],bv=0.03)
        for wz in (0.9,1.8):
            if wz<hh-0.4: box('hwin',(0.5,0.05,0.5),(cx+hx+(1.21 if hx<0 else -1.31),hy-0.3,wz),'#ffd987',bv=0.01,emit=2.0,rot=(0,0,math.pi/2))
    box('lpole',(0.08,0.08,2.8),(cx-0.2,2.6,1.4),'#2b2b3a',bv=0.01)
    sphere('lbulb',0.17,(cx-0.2,2.6,2.85),'#ffe3a0',emit=8)
    light_point((cx-0.2,2.4,2.7),180,'#ffd9a0',0.2,'lamp')
    sphere('fmoon',0.5,(cx+1.5,14,5.2),'#f3e3a0',emit=2.5)
    light_area((cx+1,-1,6),(cx-1,4,0),30,'#8aa0ff',6,'moonlight')
