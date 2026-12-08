"""Blocky toy-figure rigs for DIMA and MAMA. Same proportions in every shot. Stiff pivots (rotate blocks, no bending)."""
import bpy, math
from common import *
SKIN_D='#c68a5e'; SKIN_M='#d99a73'
class Char: pass
def make(kind, loc=(0,0,0), rz=0.0, scale=1.0, seated=False):
    c=Char(); c.kind=kind; k=kind=='mama'
    c.root=empty(kind+'_root',loc); c.root.rotation_euler=(0,0,rz); c.root.scale=(scale,)*3
    m=1.1 if k else 1.0
    LEG=0.52*m; TORSO=0.52*m; HEAD=0.44
    skin=SKIN_M if k else SKIN_D
    c.hip=empty(kind+'_hip',(0,0,LEG),c.root)
    tw=0.44 if k else 0.46
    c.torso=box(kind+'_torso',(tw,0.24,TORSO),(0,0,TORSO/2),'#e4605a' if k else '#8e94a3',c.hip,bv=0.03)
    if k:
        box('shirt',(0.18,0.02,TORSO*0.8),(0,-0.125,TORSO*0.46),'#ffffff',c.hip,bv=0.004)
        box('skirt',(0.52,0.30,0.55),(0,0,-0.05),'#2a2a3c',c.hip,bv=0.03)
        box('belt',(0.46,0.26,0.05),(0,0,0.02),'#1a1a26',c.hip,bv=0.01)
    else:
        for r in (0,math.pi/4): box('star',(0.1,0.01,0.1),(0.0,-0.125,TORSO*0.62),'#ffd23f',c.hip,bv=0.002,rot=(0,r,0),emit=0.3)
    c.neck=empty(kind+'_neck',(0,0,TORSO),c.hip)
    box('neckblk',(0.14,0.12,0.08),(0,0,0.03),skin,c.neck,bv=0.01)
    c.head=empty(kind+'_head',(0,0,0.07),c.neck)
    c.skull=box(kind+'_skull',(HEAD,HEAD*0.92,HEAD),(0,0,HEAD/2),skin,c.head,bv=0.07)
    fy=-HEAD*0.46-0.003; ez=HEAD*0.58; ex=0.1
    c.eyes=[]
    for s in (-1,1):
        eg=empty('eye',(s*ex,fy,ez),c.head)
        cyl('eyew',0.04 if k else 0.052,0.012,(0,0,0),'#ffffff' if k else '#101018',eg,rot=(math.pi/2,0,0))
        if k: cyl('pupil',0.026,0.013,(0,-0.002,0),'#101018',eg,rot=(math.pi/2,0,0))
        else: cyl('hl',0.014,0.014,(0.015,-0.008,0.016),'#ffffff',eg,rot=(math.pi/2,0,0),emit=1.0)
        c.eyes.append(eg)
    c.brows=[]
    for s in (-1,1):
        bg=empty('brow',(s*ex,fy,ez+0.085),c.head)
        box('browblk',(0.085,0.012,0.018),(0,0,0),'#3a2418' if k else '#16161e',bg,bv=0.004)
        c.brows.append(bg)
    c.mouth=box(kind+'_mouth',(0.1,0.014,0.07),(0,fy,HEAD*0.22),'#3a0f12',c.head,bv=0.004)
    c.mouth.scale=(1,1,0.12)
    box('nose',(0.04,0.04,0.05),(0,fy-0.012,HEAD*0.4),skin,c.head,bv=0.008)
    if k:
        c.bun=sphere('bun',0.1,(0,0.02,HEAD+0.1),'#4a2e1e',c.head)
        box('hairtop',(HEAD*1.04,HEAD*0.96,0.1),(0,0.0,HEAD-0.02),'#4a2e1e',c.head,bv=0.04)
        box('hairback',(HEAD*1.04,0.1,HEAD*0.7),(0,HEAD*0.42,HEAD*0.5),'#4a2e1e',c.head,bv=0.03)
        for s in (-1,1):
            cyl('pin',0.007,0.2,(0.06*s,0.02,HEAD+0.16),'#d9b25a',c.head,rot=(0,0.5*s,0))
            torus('glass',0.062,0.007,(s*ex,fy-0.01,ez),'#2b2b3a',c.head)
        box('bridge',(0.05,0.008,0.008),(0,fy-0.01,ez),'#2b2b3a',c.head,bv=0.002)
        gm=mat('#ffffff',0.2,emit=6.0,key='glint')
        c.glints=[]
        for gx in (ex+0.025,-ex+0.025):
            g=plane('glint',0.05,0.05,(gx,fy-0.02,ez+0.025),gm,c.head); g.rotation_euler=(math.pi/2,0,math.pi/4); c.glints.append(g)
        c.brows[1].rotation_euler=(0,0.35,0)
        c.brows[1].location=(c.brows[1].location[0],c.brows[1].location[1],ez+0.105)
    else:
        for i,(bx,bh) in enumerate([(-0.15,0.1),(-0.075,0.15),(0,0.12),(0.075,0.16),(0.15,0.1)]):
            box('hair',(0.09,0.14,bh),(bx,0.0,HEAD+bh/2-0.02),'#111118',c.head,bv=0.012,rot=(0,(i-2)*0.12,0))
        box('hairback',(HEAD*1.02,0.1,HEAD*0.5),(0,HEAD*0.4,HEAD*0.62),'#111118',c.head,bv=0.02)
    aw=0.12; AL=0.5*m
    c.arms=[]
    for s in (-1,1):
        sh=empty(kind+'_sh',(s*(tw/2+aw/2+0.005),0,TORSO-0.06),c.hip)
        box('arm',(aw,aw,AL),(0,0,-AL/2+0.04),'#e4605a' if k else skin,sh,bv=0.025)
        box('hand',(aw*0.95,aw*0.95,0.1),(0,0,-AL),skin,sh,bv=0.025)
        c.arms.append(sh)
    c.legs=[]
    for s in (-1,1):
        lg=empty(kind+'_lg',(s*0.11,0,0),c.hip)
        if not k: box('leg',(0.17,0.19,LEG-0.08),(0,0,-(LEG-0.08)/2),'#2b3a6b',lg,bv=0.025)
        else: box('leg',(0.13,0.15,LEG-0.12),(0,0,-(LEG-0.12)/2-0.05),SKIN_M,lg,bv=0.02)
        box('shoe',(0.19,0.3,0.1),(0,-0.04,-LEG+0.05),'#ffffff' if not k else '#2a2a3c',lg,bv=0.03)
        c.legs.append(lg)
    c.LEG=LEG; c.HEAD=HEAD; c.TORSO=TORSO
    if seated:
        for lg in c.legs: lg.rotation_euler=(-math.pi/2+0.05,0,0)
    return c
def rig_idle(c,dur,seed=0,bob=0.012,breath=0.015):
    t=0.6+seed*0.37; bl=[]
    while t<dur: bl.append(t); t+=2.2+((len(bl)+seed)%3)*0.4
    for b in bl:
        for e in c.eyes:
            for dt,v in ((0,1),(2,0.1),(4,1)):
                e.scale=(1,1,v); e.keyframe_insert('scale',frame=f(b)+dt)
    for i in range(int(dur*2)+1):
        t=i/2.0; ph=math.sin(t*math.pi*0.9+seed)
        c.torso.scale=(1,1,1+breath*ph); c.torso.keyframe_insert('scale',frame=f(t))
def look(c,keys):
    for t,y,p in keys:
        c.head.rotation_euler=(p,0,y); c.head.keyframe_insert('rotation_euler',frame=f(t))
def arm(c,i,t,rx=0,rz=0):
    c.arms[i].rotation_euler=(rx,0,rz); c.arms[i].keyframe_insert('rotation_euler',frame=f(t))
def brows(c,t,a=0.0,b=None):
    b=a if b is None else b
    for br,v in zip(c.brows,(a,b)):
        br.rotation_euler=(0,v,0); br.keyframe_insert('rotation_euler',frame=f(t))
