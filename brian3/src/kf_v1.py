from kfcommon import *
from brian_rig import _fin
def gb(**kw): return brian(**kw)
def soup_blobs(cx, cy, cz, n=10, spread=0.6, seed=5):
    r = random.Random(seed)
    for i in range(n): blob((cx+r.uniform(-spread, spread), cy+r.uniform(-0.3, 0.3), cz+r.uniform(0, 0.9)), (0.12*r.uniform(.6, 1.4),)*3, emit('#ff9a3c', 1.0, 'sp'), 1)
def fish(loc, s=1.0, rz=0):
    o = [blob(loc, (0.34*s, 0.09*s, 0.16*s), mat('fish', '#7aa7d9', .4), 2), blob((loc[0]+0.22*s, loc[1], loc[2]), (0.14*s, 0.03*s, 0.16*s), mat('fish2', '#4f7fb8'), 1)]
    box((loc[0]-0.16*s, loc[1]-0.07*s, loc[2]+0.03*s), (0.04*s, 0.02*s, 0.04*s), mat('eye', '#101010')); return o
def mop(x, y, z=0, h=1.7, tilt=0):
    cyl((x, y, z+h/2), 0.03, h, mat('mopst', '#8b6b3e')); blob((x, y, z+0.1), (0.3, 0.3, 0.22), mat('mophd', '#d8d4c6', .95), 1)
def v1_01a():
    hallway(); p = gb(skin=SK['green'], eyes='wide', mouth='wide'); run_pose(p); p['root'].location = (0, 0, 0.1)
    for z, r_ in ((1.0, 0.25), (1.0, 0.4), (1.0, 0.55)): ring(0, -0.18, z, r_, 90, '#8dff6b', 2.0)
    t = person('T', TYLER); t['root'].location = (0.8, 4.5, 0); cam((0, -3.2, 1.15), (0, 0, 1.0), 32)
def v1_01b():
    hallway(); p = gb(skin=SK['green'], eyes='pop', mouth='wide'); p['root'].location = (0, 0, 0)
    for i, r_ in enumerate((0.2, 0.32, 0.46, 0.6)): ring(0, -0.2, 0.98, r_, 90, '#8dff6b', 2.5)
    cam((0, -1.9, 1.2), (0, 0, 1.15), 40)
def v1_02a():
    bathroom(); p = gb(eyes='wide', mouth='open'); rot(p['sh'][1], -80, 0, 20); toilet(0.0, 1.6)
    h = hand_at(p, 1); box((h.x, h.y-0.05, h.z+0.04), (0.12, 0.04, 0.08), mat('lock', '#c0c4cc', .3)); debris(h.x, h.y-0.1, h.z, 8, .35, '#c0c4cc', 2, .05)
    cam((0, -2.6, 1.15), (0, 0.4, 1.1), 36)
def v1_02b():
    bathroom(); p = gb(eyes='pop', mouth='wide'); rot(p['sh'][1], -95, 0, 10); h = hand_at(p, 1)
    box((h.x, h.y-0.06, h.z+0.03), (0.16, 0.05, 0.1), mat('lock', '#c0c4cc', .3)); debris(h.x, h.y-0.1, h.z, 14, .3, '#c0c4cc', 2, .04)
    cam((0.5, -1.7, 1.25), (0.1, -0.1, 1.2), 45)
def v1_03a():
    bathroom(); p = gb(eyes='wide', mouth='open', yaw=180) if False else brian(origin=(0, -0.2, 0), yaw=180, eyes='wide', mouth='open'); toilet(0, 1.0, True)
    S.light('POINT', (0, 0.9, 0.8), 400, 0, color=(.5, 1, 1)); cam((-1.3, -1.9, 1.3), (0, 0.6, 0.9), 36)
def v1_03b():
    bathroom(); toilet(0, 1.0, True); cyl((0, 1.0, 1.4), 0.25, 2.8, emit('#7ef9ff', 3, 'wcol'), v=10)
    p = brian(origin=(0, 0.9, 1.4), eyes='pop', mouth='wide'); rot(p['sh'][-1], -150); rot(p['sh'][1], -150); rot(p['hip'][-1], 30); rot(p['hip'][1], -20)
    S.light('POINT', (0, 0.5, 1.2), 300, 0, color=(.5, 1, 1)); cam((0, -3.2, 0.3), (0, 1, 1.9), 30)
def pipes_wall():
    for i in range(6): cyl((-2+i*0.8, 3, 1.0), 0.15, 5, mat('pw', '#8a8f99', .4), v=10)
def v1_04a():
    start(room=False); S.light('POINT', (0, -2, 0), 500, 0)
    for i in range(14):
        z = 6-i*0.9; bpy.ops.mesh.primitive_torus_add(major_radius=1.6, minor_radius=0.14, major_segments=18, minor_segments=6, location=(0, i*0.9, 0.6), rotation=(R(90), 0, 0)); _fin(bpy.context.object, mat('pr', ['#8a8f99', '#6f7580'][i % 2], .35))
    cyl((0, 8, 0.6), 1.6, 14, mat('ptube', '#7b818c', .4), rot=(90, 0, 0), v=14) if False else None
    p = brian(origin=(0, 2.2, 0.0), eyes='wide', mouth='wide'); rot(p['sh'][-1], -160); rot(p['sh'][1], -160); p['root'].rotation_euler = (R(75), 0, 0); p['root'].location = (0, 2.6, 0.3)
    for i in range(10): blob((random.Random(i).uniform(-1, 1), 1+i*.3, random.Random(i+9).uniform(-.5, 1.4)), (.1,)*3, emit('#7ef9ff', 2, 'wd'), 1)
    cam((0, -1.2, 0.6), (0, 4, 0.6), 30)
def v1_04b():
    start(room=False)
    for f in range(3):
        z0 = f*1.6; box((0, 2.6, z0+0.8), (8, 0.1, 1.5), mat('flr%d' % f, ['#c9d6e8', '#e8d6c9', '#d6e8c9'][f], .9)); box((0, 2.6, z0), (8, 0.3, 0.12), mat('slab', '#9aa0a8'))
        for i in range(4): box((-2.8+i*1.8, 2.5, z0+0.35), (0.6, 0.3, 0.4), mat('dk', '#b08968'))
    pz = (0.1, 1.7, 3.3)
    pts = [(-3.5, 0.2), (-1.5, 0.2), (-1.5, 1.8), (1.0, 1.8), (1.0, 0.4), (3.5, 0.4)]
    for (xa, za), (xb, zb) in zip(pts, pts[1:]):
        cx, cz = (xa+xb)/2, (za+zb)/2; L = abs(xb-xa) if za == zb else abs(zb-za)
        cyl((cx, 2.3, cz+0.3), 0.2, L+0.4, emit('#ff8a3c', 0.8, 'pipe'), rot=(0, 90, 0) if za == zb else (0, 0, 0), v=10)
    p = brian(origin=(-1.5, 2.3, 1.55), eyes='wide', mouth='wide'); p['root'].scale = (.8, .8, .8); rot(p['sh'][-1], -150); rot(p['sh'][1], -150)
    cam((-1.2, -2.0, 1.9), (-1.0, 2.4, 1.6), 30)
def v1_05a():
    cafeteria(); soup_pot(0, 1.0, 1.0); p = brian(origin=(0, 1.0, 0.72), eyes='wide', mouth='open'); rot(p['sh'][-1], -160); rot(p['sh'][1], -160)
    soup_blobs(0, 0.7, 1.1, 14, .8); L = person('L', P('L', LUNCH, eyes='normal', mouth='flat'), origin=(1.9, 0.6, 0), yaw=-20)
    cyl((1.0, 0.1, 1.0), 0.02, 0.8, mat('ladle', '#9aa3ad'), rot=(0, 70, 0)); cam((0.6, -2.8, 1.8), (0.3, 1.0, 1.1), 34)
def v1_05b():
    cafeteria(); soup_pot(-1.2, 1.4, 0.8); L = person('L', P('L', LUNCH, eyes='normal', mouth='flat', brow_s=0.9), origin=(0.4, 0.2, 0)); acc(L, 'hairnet')
    blob((-1.2, 1.4, 1.35), (0.28, 0.28, 0.28), mat('bh', '#7a4a2b'), 2); soup_blobs(-1.2, 1.2, 1.2, 8, .5, 8); cam((0.2, -1.5, 1.6), (0.1, 0.5, 1.5), 42)
def v1_06a():
    start(room=False); S.light('AREA', (0, -2, 3), 300, 3, (60, 0, 0))
    S.plane((0, 2, 1), (8, 8), mat('bg', '#cfd8e8', .9), rot=(90, 0, 0))
    box((0, 0, 1.2), (0.62, 0.06, 1.05), mat('phone', '#23262d', .3)); S.plane((0, -0.04, 1.2), (0.54, 0.96), emit('#ff9a3c', 0.9, 'psoup'), rot=(90, 0, 0))
    soup_blobs(0, -0.1, 1.0, 10, .25, 6); fish((0.05, -0.2, 0.75), 1.1)
    cam((0, -1.9, 1.1), (0, 0, 1.0), 38)
def v1_06b():
    hallway(); p = gb(eyes='pop', mouth='wide', top='#e8d8a8'); h = hand_at(p, 1); rot(p['sh'][1], -90, 0, 0); h = hand_at(p, 1)
    fish((h.x, h.y-0.1, h.z+0.1), 1.2); soup_blobs(0, -0.2, 1.0, 12, .4, 3); cam((0, -2.1, 1.3), (0, 0, 1.2), 38)
def v1_07a():
    hallway(); J = person('J', P('J', JANITOR, mouth='frown', brow_up=-1, eyes='normal'), origin=(0, 2.5, 0)); mop(0.9, 2.2, 0, 2.4)
    cam((0, -0.5, 0.35), (0, 2.5, 2.2), 28)
def v1_07b():
    hallway(); J = person('J', P('J', JANITOR, mouth='frown', eyes='normal'), origin=(0, 2.6, 0)); mop(0.9, 2.3, 0, 2.4)
    p = brian(origin=(0, -0.5, 0), eyes='wide', mouth='open'); S.light('POINT', (0, 1, 2.5), 300, 0, color=(1, .3, .3)); cam((-1.0, -2.8, 1.1), (0, 1.5, 1.4), 28)
def v1_08a():
    hallway(); box((0, 0, 0.22), (0.9, 0.9, 0.05), mat('tray', '#d4a373')); p = brian(origin=(0, 0, 0.26), eyes='wide', mouth='wide'); rot(p['hip'][-1], -25); rot(p['hip'][1], -25); rot(p['sh'][-1], -70, 0, -40); rot(p['sh'][1], -70, 0, 40)
    soup_blobs(0, 0, 0.1, 22, 0.9, 11); cam((0, -2.8, 0.9), (0, 0, 1.0), 32)
def v1_08b():
    hallway(); box((0, 0, 0.22), (0.9, 0.9, 0.05), mat('tray', '#d4a373')); p = brian(origin=(0, 0, 0.26), yaw=90, eyes='wide', mouth='wide'); rot(p['hip'][-1], -25); rot(p['hip'][1], -25)
    soup_blobs(0, 0, 0.1, 22, 0.9, 12); J = person('J', P('J', JANITOR, mouth='frown'), origin=(0, 4.5, 0)); run_pose(J)
    cam((1.2, -2.4, 0.8), (0, 0.8, 0.9), 30)
def v1_09a():
    classroom(); desks(2, 2, -1.4, 0.8); p = brian(origin=(0.3, -0.3, 0), eyes='wide', mouth='open'); sit(p, False); S.desk(0.3, 0.2, 1.1, 0.6, 0.72)
    cyl((0.3, -0.35, 0.01), 0.9, 0.02, emit('#ff9a3c', 0.8, 'pud'), v=14); R_ = person('R', P('R', REYES, eyes='normal', mouth='flat'), origin=(1.5, 0.5, 0), yaw=-40); cam((-0.8, -3.0, 1.4), (0.5, 0, 0.9), 34)
def v1_09b():
    classroom(); R_ = person('R', P('R', REYES, eyes='wide', mouth='flat', brow_up=1), origin=(0, 0.6, 0)); cyl((0, -0.6, 0.01), 0.6, 0.02, emit('#ff9a3c', 0.8, 'pud'), v=14)
    cam((0, -1.5, 1.55), (0, 0.6, 1.5), 45)
def v1_10a():
    classroom(); p = brian(origin=(-0.2, -0.2, 0), eyes='normal', mouth='smile', top='#e8d8a8'); R_ = person('R', P('R', REYES, mouth='smile'), origin=(1.2, 0.3, 0), yaw=-30); img('grade_62.png', (0.75, 0.0, 1.35), (0.5, 0.67), (90, 0, 0))
    toilet(-2.3, 1.7, True); S.light('POINT', (-2.3, 1.5, 1.0), 200, 0, color=(.5, 1, 1)); confetti(0, 0.2, 1.5, 80, 1.8, 3); cam((0.4, -3.4, 1.3), (0.4, 0.5, 1.1), 30)
def v1_10b():
    classroom(); p = brian(origin=(0, -0.1, 0), eyes='normal', mouth='flat'); toilet(1.0, 1.9, True); S.light('POINT', (1.0, 1.6, 1.0), 300, 0, color=(.5, 1, 1)); confetti(0, 0.2, 1.5, 40, 1.5, 7)
    cam((0, -1.6, 1.5), (0, 0, 1.55), 50)
def tag():
    start(room=False); img('tag_barely_passing.png', (0, 0, 0), (1.575, 2.8), (90, 0, 0), 1.0); cam((0, -3.9, 0), (0, 0, 0), 50)
KF1 = {k: v for k, v in globals().items() if k.startswith('v1_')}; KF1['v1_tag'] = tag
