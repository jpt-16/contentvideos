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
    """Aluminium unibody laptop (no logo). screen faces -Y. open_deg = lid tilt back from vertical; None => closed."""
    import bmesh, bpy
    g = C.empty('Laptop', loc, rot=(0, 0, yaw))
    al = C.mat('laptop_al', '#c7ccd6', .28); al.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value = 0.85
    dk = M('laptop_dark', '#15171d', .35); keyc = M('keycap', '#22252d', .45); gl = M('trackglass', '#a9afbc', .15)
    C.box('base', (0.6, 0.4, 0.016), (0, 0, 0.008), al, .007, g, seg=3)
    C.box('deck', (0.585, 0.385, 0.004), (0, 0, 0.018), al, .002, g)
    # keyboard well + individual keys merged into one mesh
    C.box('well', (0.5, 0.19, 0.003), (0, 0.04, 0.0205), dk, .001, g)
    bm = bmesh.new(); rows = [(14, 0.026), (14, 0.035), (13, 0.035), (12, 0.035), (11, 0.035)]
    y = 0.115
    for n, kh in rows:
        kw = 0.48 / n - 0.004
        for i in range(n):
            x = -0.24 + (i + 0.5) * (0.48 / n)
            bmesh.ops.create_cube(bm, size=1.0, matrix=__import__('mathutils').Matrix.Translation((x, y, 0.0245)) @ __import__('mathutils').Matrix.Diagonal((kw, kh - 0.004, 0.006, 1)))
        y -= kh
    kmesh = bpy.data.meshes.new('keys'); bm.to_mesh(kmesh); bm.free()
    ko = bpy.data.objects.new('keys', kmesh); ko.data.materials.append(keyc)
    bv = ko.modifiers.new('b', 'BEVEL'); bv.width = 0.0012; bv.segments = 2
    C._link(ko, g)
    C.box('space', (0.19, 0.03, 0.006), (0, -0.045, 0.0245), keyc, .0012, g)
    C.box('pad', (0.17, 0.11, 0.002), (0, -0.135, 0.0205), gl, .003, g)
    C.box('padedge', (0.176, 0.116, 0.0015), (0, -0.135, 0.02), dk, .003, g)
    for sx in (-1, 1):
        C.box('foot', (0.04, 0.03, 0.006), (sx * 0.24, -0.15, -0.002), dk, .002, g)
    lid = C.empty('lid', (0, 0.198, 0.016), g)
    C.cylinder('hinge', 0.009, 0.5, (0, 0, 0.002), dk, lid, rot=(0, 90, 0), verts=16)
    C.box('lid', (0.6, 0.012, 0.4), (0, 0, 0.206), al, .006, lid, seg=3)
    C.box('bezel', (0.588, 0.003, 0.388), (0, -0.0075, 0.206), dk, .004, lid)
    C.cylinder('cam', 0.0035, 0.002, (0, -0.0092, 0.392), M('cam', '#3a3f4f', .2), lid, rot=(90, 0, 0), verts=12)
    scr = None
    if screen is not None:
        scr = C.plane('screen', 0.564, 0.352, (0, -0.0098, 0.2), screen, parent=lid)
    lid.rotation_euler = (math.radians(90), 0, 0) if open_deg is None else (math.radians(-open_deg), 0, 0)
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
