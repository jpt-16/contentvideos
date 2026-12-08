"""Rooms and props (blocky world, chunky bevels). Dima's bedroom + generic helpers."""
import bpy, math
from common import *
import ui_textures as UI
def lavender(): return '#d9d2f0'
def chair(loc,rz=0.0,name='chair'):
    """Proper blocky desk chair: seat, 4 legs, backrest on the local +y side (rz=pi -> sitter faces +y)."""
    r=empty(name,loc); r.rotation_euler=(0,0,rz)
    box(name+'_seat',(0.54,0.52,0.07),(0,0,0.42),'#4b5563',r,bv=0.025)
    box(name+'_back',(0.52,0.06,0.5),(0,0.27,0.72),'#4b5563',r,bv=0.025)
    for lx in (-0.22,0.22):
        for ly in (-0.2,0.2): box(name+'_leg',(0.05,0.05,0.4),(lx,ly,0.2),'#2d3340',r,bv=0.01)
    return r
def room(night=True, door=True, window=True, wx=1.1):
    R={}
    box('floor',(9,9,0.1),(0,0.5,-0.05),'#e9dcc3',bv=0,rough=0.7)
    box('back',(9,0.1,3.2),(0,2.55,1.6),lavender(),bv=0,rough=0.9)
    box('left',(0.1,9,3.2),(-3.0,0.5,1.6),'#cfc6ea',bv=0,rough=0.9)
    box('right',(0.1,9,3.2),(3.0,0.5,1.6),'#cfc6ea',bv=0,rough=0.9)
    box('base',(9,0.06,0.12),(0,2.49,0.06),'#b9aedc',bv=0)
    if window:
        box('wframe',(1.5,0.1,1.3),(wx,2.47,1.7),'#f4f1ff',bv=0.02)
        gm=mat('#15154a',0.2,emit=0.6 if night else 0.2,key='night' if night else 'dayglass')
        g=plane('glass',1.3,1.1,(wx,2.41,1.7),gm); R['glass']=g
        sphere('moon',0.16,(wx-0.3,2.40,2.0),'#f3e3a0',emit=1.3)
        for sx,sy in ((wx,2.0),(wx+0.4,1.5),(wx+0.2,1.9)): sphere('star',0.012,(sx,2.40,sy),'#ffffff',emit=6)
    # desk
    R['desk']=box('desktop',(1.7,0.75,0.07),(-0.6,2.05,0.76),'#c98b5a',bv=0.02)
    for lx in (-1.35,0.15):
        for ly in (1.75,2.35): box('dleg',(0.08,0.08,0.76),(lx,ly,0.38),'#b07745',bv=0.01)
    box('drawer',(0.5,0.6,0.5),(-1.1,2.05,0.5),'#b07745',bv=0.02)
    R['chair']=chair((-0.9,1.2,0),math.pi,'rchair')
    # bed (right)
    R['bedframe']=box('bedframe',(1.2,2.0,0.3),(2.3,1.3,0.25),'#8b5e3c',bv=0.03)
    box('mattress',(1.1,1.9,0.25),(2.3,1.3,0.52),'#6c8de0',bv=0.05)
    box('pillow',(0.7,0.4,0.14),(2.3,2.05,0.72),'#f4f1ff',bv=0.06)
    box('blanket',(1.12,1.1,0.1),(2.3,0.85,0.7),'#e4605a',bv=0.05)
    # wall clock
    box('clock',(0.36,0.04,0.36),(-1.6,2.47,2.4),'#ffffff',bv=0.1)
    # posters
    box('poster',(0.5,0.02,0.7),(-2.2,2.48,1.7),'#ffd23f',bv=0.01)
    box('poster2',(0.45,0.02,0.6),(-2.2,2.47,1.7),'#e5484d',bv=0.01,rot=(0,0.08,0))
    return R
def laptop(loc,rz=0.0,tex=None,scale=1.0):
    root=empty('laptop',loc); root.rotation_euler=(0,0,rz); root.scale=(scale,)*3
    box('lbase',(0.62,0.42,0.03),(0,0,0.015),'#9aa0ae',root,bv=0.01)
    scr=empty('lscr',(0,0.2,0.03),root); scr.rotation_euler=(-0.28,0,0)   # tilt back slightly
    box('lscrback',(0.62,0.025,0.42),(0,0.0,0.21),'#9aa0ae',scr,bv=0.01)
    m=tex_mat(tex or UI.laptop_screen('blank'),emit=0.8,key=('screen',id(root)))
    pl=plane('screenpl',0.56,0.37,(0,-0.016,0.21),m,scr,rot=(math.pi/2,0,0))
    # glow light
    lt=light_point((0,-0.45,0.35),12,'#bfe4ff',0.08,'laptoplight'); lt.parent=root
    return root,m,pl,lt
def door_set(x=-3.0,y=0.2,open_a=0.0):
    hinge=empty('doorhinge',(x,y+0.45,0))
    box('door',(0.06,0.9,2.1),(0,-0.45,1.05),'#a4764e',hinge,bv=0.02)
    box('knob',(0.05,0.06,0.06),(0.05,-0.8,1.0),'#e5c26a',hinge,bv=0.01)
    hinge.rotation_euler=(0,0,open_a)
    box('doorframe',(0.1,1.0,2.2),(x-0.02,y,1.1),'#f4f1ff',bv=0.01)
    return hinge
EYES={}
def cardboard_box(loc,size=(0.8,0.8,0.8),eyes=True,name='cbox',rz=0):
    root=empty(name,loc); root.rotation_euler=(0,0,rz)
    w,d,h=size
    box('boxbody',(w,d,h),(0,0,h/2),'#c8955a',root,bv=0.012,rough=0.8)
    for s in (-1,1):
        fl=empty('flap',(0,s*d/2,h),root); 
        box('flapblk',(w,d*0.5,0.02),(0,-s*d*0.25+0,0.01),'#b4814b',fl,bv=0.005)
        fl.rotation_euler=(s*0.5*0.0+ s*0.25,0,0)
    box('tape',(0.12,d+0.02,0.01),(0,0,h+0.012),'#e2d7a8',root,bv=0)
    eg=[]
    if eyes:
        fy=-d/2-0.003
        for ex in (-0.17,0.17):
            box('hole',(0.2,0.01,0.12),(ex,fy,h*0.62),'#0c0805',root,bv=0.003)
            e1=sphere('beye',0.045,(ex,fy-0.008,h*0.62),'#ffffff',root,scale=(1,0.35,1.2),emit=0.5)
            p=sphere('bpupil',0.022,(ex,fy-0.02,h*0.62),'#101018',root,scale=(1,0.3,1))
            eg+=[e1,p]
    EYES[name]=eg
    return root
def magnifier(loc,rz=0.0):
    root=empty('mag',loc); root.rotation_euler=(0,0,rz)
    torus('magring',0.15,0.02,(0,0,0.0),'#3a2a1a',root,rot=(math.pi/2,0,0))
    gm=mat('#cfeaff',0.0,key='glass'); 
    cyl('magglass',0.15,0.006,(0,0,0),'#cfeaff',root,rot=(math.pi/2,0,0))
    box('maghandle',(0.04,0.04,0.22),(0.0,0,-0.27),'#3a2a1a',root,bv=0.01)
    return root
def phone_obj(loc,tex=None,rz=0.0):
    root=empty('phone',loc); root.rotation_euler=(0,0,rz)
    box('pbody',(0.09,0.012,0.18),(0,0,0),'#15151f',root,bv=0.012)
    m=tex_mat(tex or UI.phone(),emit=1.0,key=('phonescr',id(root)))
    plane('pscr',0.08,0.165,(0,-0.008,0),m,root)
    return root
