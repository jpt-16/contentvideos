"""Boxy props shared by every shot (couch, tables, laptop, lamp, window, calendar, clock, tennis ball, posters, bed...)."""
import math, bpy
from . import core as C, easing as E, lights as L

def M(n, h, r=0.65, **kw): return C.mat(n, h, r, **kw)

def couch(loc=(0, 2.3, 0)):
    g = C.empty('Couch', loc); gm = M('couch', '#6f8f72', .8); gd = M('couch_dark', '#5d7c61', .8)
    C.box('base', (2.3, 0.95, 0.34), (0, 0, 0.17), gd, .05, g, seg=3)
    C.box('seat', (1.75, 0.8, 0.14), (0, -0.04, 0.4), gm, .06, g, seg=3)
    C.box('back', (2.3, 0.26, 0.75), (0, 0.38, 0.62), gm, .07, g, seg=3)
    for sx in (-1, 1): C.box('arm', (0.28, 0.95, 0.56), (sx * 1.15, 0, 0.36), gm, .07, g, seg=3)
    C.box('pillow', (0.4, 0.14, 0.38), (-0.75, 0.2, 0.62), M('pillow', '#e9dcc3', .9), .06, g, rot=(-10, 0, 14), seg=3)
    return g

def coffee_table(loc=(0, 0.7, 0)):
    g = C.empty('CoffeeTable', loc); w = M('wood', '#c99b6d', .55)
    C.box('top', (1.3, 0.7, 0.07), (0, 0, 0.4), w, .02, g)
    for sx in (-1, 1):
        for sy in (-1, 1): C.box('leg', (0.07, 0.07, 0.38), (sx * 0.58, sy * 0.28, 0.19), w, .015, g)
    return g

def desk(loc=(0, 1.5, 0), width=1.8):
    g = C.empty('Desk', loc); w = M('wood', '#c99b6d', .55)
    C.box('top', (width, 0.8, 0.07), (0, 0, 0.74), w, .02, g)
    for sx in (-1, 1): C.box('side', (0.07, 0.75, 0.72), (sx * (width / 2 - 0.05), 0, 0.37), w, .015, g)
    C.box('back', (width - 0.1, 0.04, 0.4), (0, 0.34, 0.5), M('wood2', '#b88858', .6), .01, g)
    return g

def chair(loc=(0, 0.7, 0), yaw=0):
    g = C.empty('Chair', loc, rot=(0, 0, yaw)); m = M('chair', '#3c4a7a', .7)
    C.box('seat', (0.6, 0.56, 0.1), (0, 0, 0.42), m, .04, g, seg=3)
    C.box('back', (0.6, 0.1, 0.62), (0, 0.3, 0.78), m, .04, g, seg=3)
    C.box('stem', (0.08, 0.08, 0.36), (0, 0, 0.2), M('metal', '#8b90a0', .4), .01, g)
    C.box('foot', (0.56, 0.56, 0.05), (0, 0, 0.03), M('metal', '#8b90a0', .4), .02, g)
    return g

def laptop(loc, open_deg=15, screen=None, yaw=0, glow=True):
    """screen faces -Y. open_deg = how far the lid is tilted back from vertical (+15 ~ 105 deg open). 'closed' => lid flat"""
    g = C.empty('Laptop', loc, rot=(0, 0, yaw)); sil = M('laptop', '#aab0c0', .35); dk = M('laptop_dark', '#2b2f3a', .5)
    C.box('base', (0.6, 0.4, 0.03), (0, 0, 0.015), sil, .012, g)
    C.box('keys', (0.5, 0.2, 0.004), (0, -0.04, 0.032), dk, .002, g)
    C.box('pad', (0.16, 0.1, 0.003), (0, -0.14, 0.031), M('pad', '#9aa0b2', .4), .002, g)
    lid = C.empty('lid', (0, 0.2, 0.03), g)
    C.box('lid', (0.6, 0.022, 0.4), (0, 0, 0.2), sil, .012, lid)
    C.box('bezel', (0.57, 0.004, 0.37), (0, -0.0115, 0.2), dk, .004, lid)
    scr = None
    if screen is not None:
        scr = C.plane('screen', 0.54, 0.338, (0, -0.0145, 0.2), screen, parent=lid)
    if open_deg is None:                                   # closed
        lid.rotation_euler = (math.radians(90), 0, 0)
    else:
        lid.rotation_euler = (math.radians(-open_deg), 0, 0)
    return dict(root=g, lid=lid, screen=scr)

def lamp(loc, on=True, color='#f6c667', strength=60):
    g = C.empty('Lamp', loc)
    C.cylinder('base', 0.1, 0.04, (0, 0, 0.02), M('metal', '#8b90a0', .4), g)
    C.box('arm', (0.03, 0.03, 0.4), (0, 0, 0.22), M('metal', '#8b90a0', .4), .01, g)
    C.cylinder('shade', 0.13, 0.16, (0, 0, 0.46), M('lampshade', color, .5, emit=color, emit_strength=3.0), g)
    if on:
        L.point('LampLight', (loc[0], loc[1] - 0.15, loc[2] + 0.5), strength, color, 0.12)
    return g

def window(loc, w=1.2, h=1.4, day=True):
    g = C.empty('Window', loc)
    sky = '#cfe0ff' if day else '#2a3566'
    C.plane('glass', w, h, (0, -0.02, 0), M('sky', '#000000', 1, emit=sky, emit_strength=0.85 if day else 0.9), g)
    f = M('frame', '#f4f1ea', .6)
    for sx in (-1, 1): C.box('f', (0.07, 0.07, h + .1), (sx * (w / 2), -0.02, 0), f, .015, g)
    for sz in (-1, 1): C.box('f', (w + .1, 0.07, 0.07), (0, -0.02, sz * (h / 2)), f, .015, g)
    C.box('mullion', (0.04, 0.05, h), (0, -0.03, 0), f, .01, g); C.box('mullion', (w, 0.05, 0.04), (0, -0.03, 0), f, .01, g)
    return g

def poster(loc, size, colors, yaw=0):
    g = C.empty('Poster', loc, rot=(0, 0, yaw))
    C.box('p', (size[0], 0.02, size[1]), (0, 0, 0), M('pcard', colors[0], .8), .005, g)
    C.box('p2', (size[0] * .7, 0.025, size[1] * .35), (0, -0.003, size[1] * .12), M('p2', colors[1], .8), .005, g)
    C.box('p3', (size[0] * .35, 0.025, size[1] * .2), (size[0] * .1, -0.003, -size[1] * .25), M('p3', colors[2], .8), .005, g)
    return g

def decal(name, png, w, h, loc, strength=1.0, parent=None, alpha=False):
    m = C.alpha_mat(name, png, strength) if alpha else C.screen_mat(name, png, 1, strength, static=True)
    return C.plane(name, w, h, loc, m, parent)

def wall_clock(loc, png, seconds_hand_frames=None, hour_deg=60, minute_deg=0):
    g = C.empty('WallClock', loc)
    face = C.screen_mat('clockface', png, 1, 1.0, static=True)
    C.plane('face', 0.5, 0.5, (0, 0, 0), face, g)
    hm = M('hand', '#2b2f3a', .4)
    hp = C.empty('hour', (0, -0.012, 0), g); C.box('h', (0.02, 0.008, 0.12), (0, 0, 0.055), hm, .003, hp); hp.rotation_euler = (0, math.radians(hour_deg), 0)
    mp = C.empty('minute', (0, -0.016, 0), g); C.box('m', (0.014, 0.008, 0.18), (0, 0, 0.085), hm, .003, mp); mp.rotation_euler = (0, math.radians(minute_deg), 0)
    sp = C.empty('second', (0, -0.02, 0), g); C.box('s', (0.006, 0.006, 0.2), (0, 0, 0.09), M('sechand', '#e5484d', .4), .002, sp)
    if seconds_hand_frames:
        with E.linear():
            E.key(sp, 'rotation_euler', 1, (0, 0, 0))
            E.key(sp, 'rotation_euler', seconds_hand_frames, (0, math.radians(360 * (seconds_hand_frames - 1) / 30 / 60), 0))
    return g

def tennis_ball(loc, r=0.1):
    b = C.sphere('TennisBall', r, loc, M('ball', '#d4e157', .8))
    C.box('seam', (r * 1.9, 0.004, 0.012), (0, -r * 0.96, 0), M('seam', '#f4f4ea', .8), .002, b, rot=(0, 0, 12))
    return b

def bed(loc, w=1.5, l=2.0):
    g = C.empty('Bed', loc)
    C.box('frame', (w, l, 0.3), (0, 0, 0.15), M('bedframe', '#a98156', .6), .03, g)
    C.box('mattress', (w - .06, l - .06, 0.2), (0, 0, 0.4), M('sheet', '#6d84c8', .9), .06, g, seg=3)
    C.box('pillow', (w * .6, 0.4, 0.14), (0, l / 2 - 0.3, 0.55), M('whitepillow', '#f2efe8', .9), .06, g, seg=3)
    return g

def rug(loc, w, d, color='#e9dcc3'):
    return C.box('rug', (w, d, 0.02), (loc[0], loc[1], 0.01), M('rug', color, .95), .008)

def shelf(loc, w=1.0):
    g = C.empty('Shelf', loc)
    C.box('plank', (w, 0.25, 0.04), (0, 0, 0), M('wood', '#c99b6d', .55), .01, g)
    cols = ['#e5484d', '#f4b942', '#14b8a6', '#8b7bd8', '#e9dcc3']
    for i in range(5): C.box('book', (0.06, 0.16, 0.18 + 0.04 * (i % 3)), (-w / 2 + .12 + i * .09, 0, .11 + .02 * (i % 3)), M('bk%d' % i, cols[i], .8), .008, g)
    return g
