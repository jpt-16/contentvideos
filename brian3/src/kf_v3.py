from kfcommon import *
from brian_rig import _fin
from kf_v2 import taco
def head_in_window(x, y, z, skin, shades=True, sgn=1):
    blob((x, y, z), (0.2, 0.2, 0.22), mat('hd'+skin, skin, .7), 2)
    if shades: box((x+sgn*0.0, y, z+0.03), (0.24, 0.24, 0.06), mat('shd', '#0b0b10', .2))
def airplane(x=0, y=0, z=1.2, yaw=0, faces=True, roll=0):
    root = bpy.data.objects.new('Plane', None); bpy.context.collection.objects.link(root); root.location = (x, y, z); root.rotation_euler = (R(roll), 0, R(yaw))
    wh = mat('fus', '#f4f6f8', .35); parts = []
    parts.append(cyl((0, 0, 0), 0.95, 8.0, wh, rot=(90, 0, 0), v=14)); parts.append(blob((0, -4.2, 0), (0.95, 1.5, 0.95), wh, 2)); parts.append(blob((0, 4.3, 0.1), (0.9, 1.3, 0.9), wh, 2))
    parts.append(cyl((0, 0, -0.0), 0.96, 0.4, mat('stripe', '#3b6fd1', .5), rot=(90, 0, 0), v=14))
    for sx in (-1, 1): parts.append(box((sx*2.4, 0.3, -0.25), (3.6, 1.4, 0.12), mat('wing', '#dfe4ea', .4), rot=(0, 0, -sx*18)))
    parts.append(box((0, 4.0, 1.25), (0.1, 1.1, 1.3), mat('tail', '#3b6fd1', .5), rot=(18, 0, 0))); parts.append(box((0, 3.9, 0.0), (3.0, 0.9, 0.08), mat('wing', '#dfe4ea', .4)))
    parts.append(box((0, -4.9, 0.25), (0.9, 0.9, 0.35), mat('cockpit', '#10131a', .15)))
    skins = ['#e0a97c', '#f1c9a5', '#a8774f', '#c58b62']
    for i in range(4):
        yy = -2.0+i*1.1
        for sx in (-1, 1):
            parts.append(box((sx*0.94, yy, 0.25), (0.05, 0.38, 0.3), mat('win', '#8fb7d9', .1)))
            if faces: parts.append(blob((sx*0.97, yy, 0.22), (0.24, 0.24, 0.26), mat('hd%d' % i, skins[i], .7), 2)); parts.append(box((sx*1.04, yy, 0.27), (0.04, 0.38, 0.09), mat('shd', '#0b0b10', .2)))
    for o in parts: o.parent = root
    return root
def outdoor(ground='#6b7280', sky=(.55, .75, 1)):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    w = bpy.data.worlds.new('W'); bpy.context.scene.world = w; w.use_nodes = True; bg = w.node_tree.nodes['Background']; bg.inputs['Color'].default_value = (*sky, 1); bg.inputs['Strength'].default_value = 1.1
    S.plane((0, 0, 0), (120, 120), mat('tarmac', ground, .9)); S.light('AREA', (-4, -5, 8), 700, 6, (50, 0, -30)); S.light('AREA', (4, -3, 3), 120, 4, (70, 0, 40))
    for i in range(14): box((0, -8+i*3.0, 0.005), (0.25, 1.2, 0.01), mat('rw', '#f2f2f2'))
def interior(rows=4):
    start(room=False); S.light('AREA', (0, 0, 2.3), 400, 3, (0, 0, 0)); S.light('AREA', (0, -3, 1.5), 200, 4, (90, 0, 0))
    S.plane((0, 2, 0), (3.2, 10), mat('afl', '#4a5568', .9)); S.plane((0, 2, 2.4), (3.2, 10), mat('act', '#e8ecf1', .9), rot=(180, 0, 0)); S.plane((0, 5, 1.2), (3.2, 2.4), mat('abk', '#cfd6df', .9), rot=(90, 0, 0))
    for sx in (-1, 1):
        S.plane((sx*1.6, 2, 1.2), (10, 2.4), mat('aw', '#dfe6ee', .9), rot=(90, 0, 90*sx)); box((sx*1.45, 2, 2.05), (0.3, 8, 0.5), mat('bin', '#c3cbd6', .6))
        for r_ in range(rows): box((sx*1.55, r_*1.2-0.5, 1.15), (0.02, 0.4, 0.28), mat('win', '#8fb7d9', .1))
    cols = ['#3b6fd1', '#d9483b']
    for r_ in range(rows):
        for sx in (-1, 1):
            for dx in (0.55, 1.0): seat(sx*dx*1.0, r_*1.2-0.5)
def seat(x, y):
    m = mat('seat', '#3b6fd1', .7); box((x, y, 0.3), (0.42, 0.45, 0.14), m); box((x, y+0.24, 0.62), (0.42, 0.08, 0.6), m)
def pax(spec, x, y, **kw):
    p = person('p', P('p', spec, **kw), origin=(x, y, 0.02), yaw=0); sit(p, False); return p
def v3_01a():
    outdoor(); airplane(0, 0, 1.15, 0); cam((-8.5, -1.0, 1.3), (0, -0.5, 1.2), 30)
def v3_01b():
    outdoor(); airplane(0, 0, 1.15, 0); cam((-3.4, -1.0, 1.4), (-1.0, 0.0, 1.3), 40)
def v3_02a():
    start(room=False); S.light('AREA', (0, -2, 3), 400, 3, (60, 0, 0)); S.plane((0, 2, 1), (8, 8), mat('bg', '#cfd8e8', .9), rot=(90, 0, 0))
    box((0, 0, 1.2), (0.62, 0.06, 1.05), mat('phone', '#23262d', .3)); img('chat_lol.png', (0, -0.04, 1.2), (0.56, 0.99), (90, 0, 0), 1.0)
    C = person('C', P('C', CHAD, eyes='normal', mouth='smile'), origin=(0.9, 1.0, 0), yaw=-10); acc(C, 'shades'); cam((0, -1.8, 1.2), (0.1, 0, 1.2), 38)
def v3_02b():
    interior(); 
    for i, (sp, x) in enumerate(((CHAD, -1.0), (MADISON, -0.55), (TYLER, 0.55), (PRIYA, 1.0))):
        p = pax(sp, x, 0.7+0, eyes='normal', mouth='smile'); acc(p, 'shades'); rot(p['sh'][1 if x > 0 else -1], -110, 0, 0); h = hand_at(p, 1 if x > 0 else -1); cyl((h.x, h.y-0.05, h.z+0.07), 0.05, 0.13, mat('cup%d' % i, '#ff7ab6', .4), v=8)
    cam((0, -3.0, 1.3), (0, 1.0, 1.0), 34)
def v3_03a():
    outdoor(); airplane(2.6, 3, 1.15, 0); p = brian(origin=(-0.4, -0.5, 0.05), yaw=0, eyes='wide', mouth='open'); run_pose(p)
    rot(p['sh'][-1], -80, 0, 0); rot(p['sh'][1], -80, 0, 0); h = hand_at(p, 1); S.laptop(-0.4, -0.85, 1.0, 'slides.png', 0.8, '-y'); steam(-0.4, -0.85, 1.2, 5, .18, 8); cam((-2.4, -3.5, 1.0), (0.4, 0.5, 1.2), 28)
def v3_03b():
    outdoor(); airplane(1.6, 2, 1.15, 0); p = brian(origin=(-0.3, -0.5, 0.05), eyes='wide', mouth='wide'); run_pose(p, 1); rot(p['sh'][-1], -80, 0, 0); rot(p['sh'][1], -80, 0, 0)
    S.laptop(-0.3, -0.8, 1.0, 'slides.png', 0.8, '-y'); cam((0, -2.0, 0.5), (0, 0, 1.1), 30)
def v3_04a():
    outdoor(); airplane(0, 0, 1.15, 0); p = brian(origin=(1.5, -2.4, 0.6+0.12), eyes='wide', mouth='wide'); rot(p['sh'][-1], -150); rot(p['sh'][1], -150); rot(p['hip'][-1], -30); rot(p['hip'][1], 20)
    cam((4.5, -6.0, 2.5), (0.5, -2.8, 1.5), 32)
def v3_04b():
    start(room=False); S.light('AREA', (0, -1, 2.5), 400, 3, (90, 0, 0)); S.plane((0, 0, 0), (4, 6), mat('cf', '#3a4150', .8)); S.plane((0, 2, 1.2), (4, 6), mat('cw', '#5a6275', .8), rot=(90, 0, 0))
    box((0, 1.3, 0.9), (2.4, 0.4, 0.5), mat('panel', '#222833', .5)); [box((-0.8+i*0.2, 1.1, 1.17), (0.07, 0.02, 0.07), emit(['#ff3b30', '#6bd16b', '#ffd23f'][i % 3], 3)) for i in range(9)]
    pl = person('pl', P('pl', PILOT, eyes='normal', mouth='flat'), origin=(0.6, 0.3, 0.02), yaw=0); acc(pl, 'cap'); acc(pl, 'hawaii'); rot(pl['sh'][-1], -80); rot(pl['sh'][1], -80)
    b = brian(origin=(-0.7, 0.2, 0), eyes='wide', mouth='open'); h = hand_at(pl, 1); box((h.x, h.y-0.1, h.z), (0.3, 0.02, 0.35), mat('hs', '#12b5a8'), rot=(0, 0, 10)); cam((0, -2.4, 1.3), (0, 0.4, 1.2), 32)
def v3_05a():
    interior(); b = pax(BRIAN, 0.55, 0.7, eyes='wide', mouth='wide'); rot(b['sh'][-1], -75); rot(b['sh'][1], -75); S.laptop(0.55, 0.38, 0.62, 'slides.png', .8, '-y')
    for i, (sp, x, y) in enumerate(((CHAD, -0.55, 0.7), (MADISON, 1.0, 1.9))): q = pax(sp, x, y, eyes='wide', mouth='open')
    box((-0.2, 1.4, 1.5), (0.5, 0.9, 0.5), mat('cart', '#b8c0cc', .4)); [cyl((-0.2+i*0.1, 1.4, 1.85), 0.05, 0.12, mat('can%d' % i, '#ff7ab6'), v=8) for i in range(3)]
    cam((0, -1.8, 1.3), (0, 1.0, 1.0), 34, roll=180)
def v3_05b():
    start(room=False); w = bpy.context.scene.world; w.use_nodes = True; w.node_tree.nodes['Background'].inputs['Color'].default_value = (.55, .75, 1, 1); w.node_tree.nodes['Background'].inputs['Strength'].default_value = 1.1
    S.light('AREA', (-4, -5, 8), 900, 6, (50, 0, -30)); airplane(0, 0, 1.15, 15, True, 180)
    for i in range(8): blob((random.Random(i).uniform(-6, 6), random.Random(i+3).uniform(0, 5), random.Random(i+7).uniform(-3, 1)), (1.3, 0.8, 0.5), mat('cl', '#ffffff', .95), 2)
    cam((-5, -7, 1.7), (0, 0, 1.0), 30)
def v3_06a():
    interior(); m = person('m', P('m', MADISON, eyes='normal', mouth='smile'), origin=(0.0, 0.8, 1.2), yaw=0); sit(m, False); m['root'].location.z = 0.6; cyl((0.28, 0.65, 1.2), 0.05, 0.14, mat('smo', '#ff7ab6'), v=8)
    for sp, x in ((CHAD, -1.0), (TYLER, 1.0)): q = pax(sp, x, 0.7, eyes='normal', mouth='open')
    cam((0, -1.8, 1.5), (0, 0.8, 1.2), 34)
def v3_06b():
    start(room=False); S.light('AREA', (0, -2, 3), 400, 3, (60, 0, 0)); S.plane((0, 2, 1), (8, 8), mat('bg', '#cfd8e8', .9), rot=(90, 0, 0))
    p = brian(origin=(0, 0, 0), eyes='pop', mouth='flat', brow_rot=18); cam((0.05, -1.5, 1.56), (0.0, 0, 1.58), 55)
def v3_07a():
    classroom(); p = brian(origin=(0, -0.2, 0), eyes='wide', mouth='wide'); sit(p, True); S.desk(0, 0.3, 1.1, .6, .72); S.laptop(0, 0.25, 0.745, 'slides.png', 1.0, '-y')
    for i in range(14): S.plane(((1 if i % 2 else -1)*(0.55+random.Random(i).uniform(0, .7)), 0.0-i*0.12, 0.9+random.Random(i+2).uniform(-.2, .9)), (0.5, 0.32), S.emit_img('sl%d' % i, 'slides.png', 1.2), rot=(80, 0, random.Random(i).uniform(-35, 35)))
    cam((0, -3.0, 1.3), (0, 0, 1.2), 34)
def v3_07b():
    interior()
    for sp, x in ((CHAD, -1.0), (MADISON, -0.55), (TYLER, 0.55), (PRIYA, 1.0)): p = pax(sp, x, 0.7, eyes='pop', mouth='wide', skin='#f4b79a')
    for i in range(16): box((random.Random(i).uniform(-1.3, 1.3), random.Random(i+1).uniform(-1.5, 1.0), random.Random(i+2).uniform(0.4, 2.0)), (0.02, 1.4, 0.02), emit('#ffffff', 3, 'st'))
    cam((0, -2.8, 1.2), (0, 0.8, 1.1), 34)
def v3_08a():
    gym(); box((0, 2.35, 1.4), (5.5, 0.12, 2.8), mat('bk', '#b5523b', .9)); debris(0, 1.6, 1.3, 30, 1.8, '#b5523b', 6, .22)
    airplane(0, 4.8, 1.3, 0, True); cam((0, -3.6, 1.3), (0, 2, 1.3), 28)
def v3_08b():
    classroom(); desks(2, 3, -1.4, -0.4); airplane(0, 5.6, 1.4, 0, True); debris(0, 2.0, 1.3, 30, 1.8, '#d9d2c3', 6, .22)
    for x in (-1.2, 1.2): p = person('s', P('s', KEVIN, eyes='wide', mouth='open'), origin=(x, -0.9, 0)); 
    cam((0, -3.2, 1.4), (0, 2, 1.3), 28)
def v3_09a():
    classroom(); desks(1, 3, -1.4, -1.6)
    for i, (sp, x) in enumerate(((CHAD, -1.2), (MADISON, -0.4), (TYLER, 0.4), (PRIYA, 1.2))): p = person('g', P('g', sp, eyes='normal', mouth='smile'), origin=(x, 0.9-(i % 2)*0.3, 0)); acc(p, 'lei')
    R_ = person('R', P('R', REYES, mouth='smile'), origin=(0, 2.0, 0)); rot(R_['sh'][-1], -80, 0, 20); rot(R_['sh'][1], -80, 0, -20); cam((0, -3.0, 1.3), (0, 1.0, 1.2), 32)
def v3_09b():
    classroom(); b = brian(origin=(0, 0, 0), eyes='wide', mouth='flat', top='#e8d8a8'); rot(b['sh'][-1], -75); rot(b['sh'][1], -75); S.laptop(0, -0.55, 1.0, 'slides.png', .8, '-y')
    from kf_v1 import fish
    from kfcommon import emit as em
    import random as rr
    for i in range(7):
        dx = rr.Random(i).uniform(-.2, .2); h = rr.Random(i+3).uniform(.35, .7)
        bpy.ops.mesh.primitive_cone_add(vertices=5, radius1=0.1, depth=h, location=(dx, -0.6, 1.05+h/2)); _fin(bpy.context.object, em(['#ff3b1a', '#ff7a1a', '#ffb31a'][i % 3], 2.2, 'fl%d' % (i % 3)))
    R_ = person('R', P('R', REYES, mouth='flat'), origin=(1.4, 1.2, 0), yaw=-20); cam((0, -2.8, 1.3), (0.2, 0, 1.2), 32)
def v3_10a():
    classroom(); S.plane((0.0, 2.34, 1.5), (1.8, 1.0), S.emit_img('gbd', 'gradeboard.png', 1.1), rot=(90, 0, 0)); b = brian(origin=(-0.3, -0.5, 0), eyes='wide', mouth='flat'); confetti(0.5, 1.2, 1.5, 60, 1.6, 12)
    for i, (sp, x) in enumerate(((CHAD, 0.7), (MADISON, 1.2))): p = person('g', P('g', sp, mouth='smile'), origin=(x, 0.2, 0)); acc(p, 'lei')
    cam((0, -3.0, 1.4), (0, 1.0, 1.4), 30)
def v3_10b():
    classroom(); b = brian(origin=(0, 0, 0), eyes='normal', mouth='flat'); rot(b['sh'][1], -100, 0, 0); h = hand_at(b, 1); S.plane((0.3, -0.45, 1.12), (0.5, 0.28), S.emit_img('det', 'detention.png', 1.1), rot=(90, 0, 0)); cam((0.3, -1.5, 1.4), (0.2, 0, 1.4), 40)
def tag():
    start(room=False); img('tag_barely_passing.png', (0, 0, 0), (1.575, 2.8), (90, 0, 0), 1.0); cam((0, -3.9, 0), (0, 0, 0), 50)
KF3 = {k: v for k, v in globals().items() if k.startswith('v3_')}; KF3['v3_tag'] = tag
