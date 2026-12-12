from kfcommon import *
from brian_rig import _fin
def eyes_cls(x, y, z, k=1.0): pass
def vanish_fx(x, y, z): pixels(x, y, z+0.2, 40, 0.55, '#7ee8ff', 3); ring(x, y, z+0.4, 0.5, 0, '#7ee8ff', 4)
def thought(x, y, z, s=1.0):
    for i, (dx, dz, r_) in enumerate(((-0.35, -0.45, .05), (-0.2, -0.28, .08), (0, 0, .5))): blob((x+dx*s, y, z+dz*s), (r_*s*1.4, 0.05, r_*s*1.0), mat('tb', '#ffffff', .6), 2)
    blob((x, y, z), (0.62*s, 0.05, 0.42*s), mat('tb', '#ffffff', .6), 2)
def taco(x, y, z, s=1.0, rz=0):
    blob((x, y, z), (0.3*s, 0.08*s, 0.18*s), mat('shell', '#f2c14e', .6), 2); blob((x, y-0.04*s, z+0.06*s), (0.26*s, 0.05*s, 0.08*s), mat('lett', '#4caf50'), 1)
    blob((x, y-0.05*s, z+0.03*s), (0.2*s, 0.04*s, 0.05*s), mat('meat', '#8b4a2b'), 1)
def v2_01a():
    classroom(); R_ = robot(0, 1.9, 0, 1.0, None); desks(2, 3, -1.6, -0.3); K = person('K', P('K', KEVIN, eyes='wide', mouth='open')); K['root'].location = (1.0, 0.3, 1.25)
    rot(K['hip'][-1], 10); rot(K['hip'][1], -15); vanish_fx(-1.5, 0.3, 0.7); cam((0, -3.4, 1.4), (0, 0.8, 1.5), 28)
def v2_01b():
    classroom(); R_ = robot(0, 1.0, 0, 1.0); S.light('POINT', (0, -0.2, 2.35), 120, 0, color=(1, .2, .2)); cam((0, -1.3, 2.35), (0, 1.0, 2.3), 55)
def v2_02a():
    classroom(); R_ = robot(0.3, 0.6, 0, 1.0); R_['sh'][1].rotation_euler = (R(-90), 0, R(15)); p = brian(origin=(-0.4, -1.8, 0), eyes='wide', mouth='open'); sit(p, False); S.desk(-0.4, -1.3, 1.0, 0.6, 0.72)
    for i in range(3): blob((-0.55+i*0.12, -2.1, 1.7-i*0.05), (0.04, 0.03, 0.07), mat('sweat', '#7ec8ff', .2), 1)
    cam((-1.6, -3.6, 1.4), (0, 0, 1.45), 30)
def v2_02b():
    classroom(); R_ = robot(0, 0.4, 0, 1.0); S.light('POINT', (0, -0.6, 2.35), 250, 0, color=(1, .2, .2)); cam((0, -0.9, 2.4), (0, 0.4, 2.33), 42)
    box((0.12, 0.05, 2.3), (0.001, 0.001, 0.001), mat('z', '#000000'))
def v2_03a():
    classroom(); p = brian(origin=(0, -0.4, 0.02), eyes='wide', mouth='open'); sit(p, False); cyl((0, -0.4, 0.42), 0.07, 0.8, mat('pencil', '#f2c230', .5), rot=(0, 90, 0), v=6)
    box((0.42, -0.4, 0.42), (0.04, 0.07, 0.07), mat('pe', '#f2a0a0')); vanish_fx(0, 0.4, 0.5); cam((0, -3.0, 0.9), (0, -0.2, 0.7), 34)
def v2_03b():
    classroom(); desks(2, 3, -1.4, 0.4); pixels(0.0, 0.0, 0.8, 60, 0.7, '#7ee8ff', 4); pixels(0.0, 0.0, 0.5, 40, .5, '#ffffff', 5)
    p = brian(origin=(0, -0.4, 0.02), eyes='pop', mouth='wide'); sit(p, False); cyl((0, -0.4, 0.42), 0.07, 0.8, mat('pencil', '#f2c230', .5), rot=(0, 90, 0), v=6); cam((0.2, -1.6, 1.0), (0, -0.4, 0.8), 40)
def lockers(x, y, n=5):
    for i in range(n): box((x+i*0.34, y, 0.9), (0.3, 0.3, 1.8), mat('lk%d' % (i % 3), ['#3b6fd1', '#d9483b', '#2f9e8f'][i % 3], .5))
def v2_04a():
    classroom(); R_ = robot(0, 1.2, 0, 1.0, arm3=True)
    for o in wedge((0, -0.2, 2.25), 0.5, 3/8, 0.04, mat('crust', '#e0a24a', .7), (90, 0, 0)), : pass
    ring(0, -0.2, 2.25, 0.7, 90, '#ffd23f', 3); ring(0, -0.2, 2.25, 0.9, 90, '#ffffff', 2); cam((0, -3.2, 1.6), (0, 1.0, 1.7), 30)
def v2_04b():
    start(room=False); S.light('AREA', (0, -2, 3), 300, 3, (60, 0, 0)); S.plane((0, 1.2, 1.4), (10, 5), mat('hw', '#c9d6e8', .9), rot=(90, 0, 0)); lockers(-1.0, 1.0, 6)
    box((0.1, 0.84, 1.0), (0.05, 0.02, 1.9), emit('#ffd23f', 6, 'cut'))
    for o in pizza_wedge((0.1, 0.4, 1.1), 0.55, (90, 0, 0)): pass
    ring(0.1, 0.35, 1.1, 0.6, 90, '#ffd23f', 3); debris(0.1, 0.6, 1.1, 14, .5, '#d9d2c3', 7, .07); cam((0, -3.2, 1.3), (0.1, 0.8, 1.1), 28)
def v2_05a():
    hallway(); p = brian(origin=(0, 0.2, 0.1), eyes='wide', mouth='wide'); run_pose(p)
    box((0, 5, 1.4), (3.0, 0.2, 2.8), mat('wallbk', '#c9d6e8', .9)); R_ = robot(0, 4.0, 0, 1.0); debris(0, 3.2, 1.0, 24, 1.1, '#d9d2c3', 3, .25); cam((0, -3.0, 1.2), (0, 1.5, 1.2), 30)
def v2_05b():
    hallway(); p = brian(origin=(-0.4, -0.5, 0.1), eyes='wide', mouth='wide'); run_pose(p, 1); R_ = robot(0.8, 2.0, -15, 1.0); debris(0.9, 1.4, 1.2, 30, 1.0, '#d9d2c3', 5, .2)
    cam((-1.1, -3.0, 0.7), (0.2, 1.0, 1.4), 28)
def v2_06a():
    gym(); R_ = robot(0, 1.3, 0, 1.0, screen='chest_revolution.png'); p = brian(origin=(-1.1, -1.3, 0), eyes='wide', mouth='open'); cam((-0.3, -4.4, 1.6), (0, 0.6, 1.5), 30)
    S.light('POINT', (0, 0, 2.4), 200, 0)
def v2_06b():
    gym(); p = brian(origin=(0, 0, 0), eyes='roll', mouth='open'); thought(-0.2, -0.3, 2.5, 1.1)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.18, minor_radius=0.015, location=(-0.45, -0.38, 2.5), rotation=(R(90), 0, 0)); _fin(bpy.context.object, mat('wheel', '#555a66'))
    blob((-0.45, -0.4, 2.38), (0.07, 0.06, 0.05), mat('ham', '#d9a066'), 1); taco(0.1, -0.38, 2.55, 0.8); cam((0, -2.4, 1.9), (0, 0, 1.9), 36)
def v2_07a():
    classroom(); S.desk(0, 0.2, 1.3, 0.6, 0.72); S.laptop(0, 0.15, 0.745, 'slides.png', 0.8, '-y'); p = brian(origin=(0, -0.7, 0), yaw=0, eyes='wide', mouth='open'); sit(p, True); pixels(0, 0.1, 1.2, 20, .5, '#ffffff', 2)
    cam((-1.1, -2.6, 1.5), (0, 0, 1.0), 32)
def v2_07b():
    start(room=False); S.plane((0, 0, 0), (40, 40), mat('water', '#2f5f8f', .2)); S.plane((0, 6, 3), (40, 12), emit('#9ccfff', 1.2, 'sk'), rot=(90, 0, 0)); S.plane((0, 3, 0.7), (4.2, 2.8), S.emit_img('tt', 'taco_truck.png', 1.0), rot=(90, 0, 0)); S.light('AREA', (0, -3, 4), 300, 4, (60, 0, 0))
    for i in range(7): box((-1.5+i*0.5, 1.6-(i % 2)*0.4, 0.15+0.1*(i % 3)), (0.34, 0.3, 0.3), mat('crate', '#8b5a2b', .8), rot=(0, 0, i*12)); taco(-1.5+i*0.5, 1.4-(i % 2)*0.4, 0.38+0.1*(i % 3), 0.5)
    cam((0, -3.2, 1.2), (0, 2, 1.0), 30)
def v2_08a():
    classroom(); R_ = robot(0, 0.6, 0, 1.0, screen='chest_error.png', hp=(0, 0, 0))
    for sx in (-1, 1): S.plane((sx*0.12, 0.6-0.289, 2.32), (0.17, 0.17), S.emit_img('s7', 'slot7.png', 2.0), rot=(90, 0, 0)); ring(sx*0.12, 0.3, 2.32, 0.15, 90, '#ffd23f', 3)
    steam(0.4, 0.5, 2.7, 6, .3, 3); cam((0, -1.4, 2.3), (0, 0.6, 2.3), 50)
def v2_08b():
    classroom(); R_ = robot(0, 1.0, 0, 1.0, screen='chest_error.png')
    for sx in (-1, 1): S.plane((sx*0.12, 1.0-0.289, 2.32), (0.17, 0.17), S.emit_img('s7', 'slot7.png', 2.0), rot=(90, 0, 0))
    steam(-0.4, 0.9, 2.7, 8, .35, 5); steam(0.4, 0.9, 2.5, 6, .3, 6); p = brian(origin=(1.2, -1.2, 0), eyes='wide', mouth='smile'); cam((0, -3.8, 1.5), (0.2, 1.0, 1.6), 28)
def v2_09a():
    classroom(); R_ = robot(0, 1.0, 0, 1.0, head=False); hd = [box((0, 1.0, 5.0), (0.58, 0.5, 0.5), metal('chrome', '#d6dbe4', .18)), box((-0.12, 0.74, 5.02), (0.1, 0.03, 0.08), emit('#ff2a2a', 6)), box((0.12, 0.74, 5.02), (0.1, 0.03, 0.08), emit('#ff2a2a', 6))]
    cyl((0, 1.0, 3.8), 0.2, 2.4, emit('#ffb31a', 3, 'rk'), v=8); cyl((0, 1.0, 2.6), 0.14, 1.2, emit('#ff5a1a', 3, 'rk2'), v=8)
    for i in range(10): ring(random.Random(i).uniform(-1.5, 1.5), 1.4, 2.0+random.Random(i+4).uniform(0, .8), 0.25, 0, ['#ff3b30', '#ffd23f', '#14b8a6'][i % 3], 4)
    debris(0, 0.9, 2.5, 24, 1.3, '#d9d2c3', 4, .15); cam((0, -3.2, 1.0), (0, 1.0, 2.4), 28)
def v2_09b():
    classroom(); desks(2, 3, -1.4, 0.2)
    for i, (dx, dy) in enumerate(((-1, 0), (0.4, 0.5), (1.2, -0.2), (0.0, -0.4))): S.desk(dx, dy, 0.8, 0.5, 1.6+i*0.3); 
    K = person('K', P('K', KEVIN, eyes='normal', mouth='flat'), origin=(0, 0, 0)); sit(K, False); acc(K, 'sombrero'); S.desk(0, 0.55, 1.0, 0.6, 0.72); cam((0.0, -2.6, 1.5), (0, 0, 1.3), 32)
def v2_10a():
    classroom(); p = brian(origin=(-0.5, -0.2, 0), eyes='wide', mouth='smile', top='#e8d8a8'); img('grade_61.png', (0.4, -0.7, 1.3), (0.5, 0.67), (90, 0, 0)); confetti(0, 0, 1.5, 70, 1.6, 8)
    R_ = robot(1.5, 1.4, -15, 1.0, screen='chest_61.png'); cam((0, -3.4, 1.3), (0.4, 0.4, 1.2), 30)
def v2_10b():
    classroom(); p = brian(origin=(-0.2, -1.0, 0), eyes='normal', mouth='flat'); R_ = robot(0.9, 1.7, 0, 1.35, screen='chest_61.png'); box((0.3, 1.2, 1.9), (0.3, 0.02, 0.4), mat('clip', '#8b5a2b')); cam((0.4, -3.2, 1.4), (0.5, 0.5, 1.8), 30)
def tag():
    start(room=False); img('tag_barely_passing.png', (0, 0, 0), (1.575, 2.8), (90, 0, 0), 1.0); cam((0, -3.9, 0), (0, 0, 0), 50)
KF2 = {k: v for k, v in globals().items() if k.startswith('v2_')}; KF2['v2_tag'] = tag
