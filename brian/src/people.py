# Pose-able version of the approved Brian rig; same builder makes Ms. Reyes and classmates via spec.
import bpy, bmesh, math
from mathutils import Vector
from brian_rig import mat, box, blob, cyl, _fin

BRIAN = dict(skin='#f1c9a5', top='#5fae7a', bottom='#c9b58a', hair='#6b4a2f', brow='#4a3220', style='bowl', long_pants=False,
             sock_l='#e5484d', sock_r='#3d6fd1', shoe='#f2f2f2', pack=True, pencil=True, stain=True, glasses=False, smile=True, scale=1.0)

def build_person(name='Brian', spec=None, origin=(0, 0, 0), yaw=0):
    sp = dict(BRIAN); sp.update(spec or {}); u = lambda k: name+k
    root = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(root); root.location = origin
    root.rotation_euler = (0, 0, math.radians(yaw)); root.scale = (sp['scale'],)*3
    M = lambda k, c, r=.75: mat(u(k), c, r)
    skin, skin2 = M('skin', sp['skin']), M('skin2', '#e3b48e'); top = M('top', sp['top']); bot = M('bot', sp['bottom'])
    hair, brow = M('hair', sp['hair']), M('brow', sp['brow']); dark = M('dark', '#1a1a22', .5); white = M('white', '#ffffff', .4)
    shoe, sole = M('shoe', sp['shoe']), M('sole', '#8a8f9c')
    P = root
    def piv(n, loc, parent):
        e = bpy.data.objects.new(u(n), None); bpy.context.collection.objects.link(e); e.parent = parent; e.location = loc; return e
    def adopt(objs, pivot):
        bpy.context.view_layer.update()
        for o in objs: o.parent = pivot; o.matrix_parent_inverse = (P.matrix_world.inverted() @ pivot.matrix_world).inverted()
    hips, knees, shs, arms = {}, {}, {}, {}
    for s in (-1, 1):
        x = s*0.095
        hip = piv(f'hip{s}', (x, 0, 0.82), P); knee = piv(f'knee{s}', (0, 0, -0.42), hip); hips[s] = hip; knees[s] = knee
        leg = box((x, 0, 0.60), (0.12, 0.13, 0.42), bot, parent=P)
        pants = bot if sp['long_pants'] else skin
        sockm = bot if sp['long_pants'] else M('sock%d' % s, sp['sock_l'] if s < 0 else sp['sock_r'])
        low = [box((x, 0, 0.30), (0.082, 0.085, 0.20), pants, parent=P), box((x, 0, 0.14), (0.088, 0.092, 0.14), sockm, parent=P),
               box((x, -0.035, 0.045), (0.11, 0.21, 0.09), shoe, parent=P), box((x, -0.035, 0.012), (0.115, 0.215, 0.025), sole, parent=P)]
        if sp['long_pants']: low[0].dimensions = (0.125, 0.135, 0.22)
        adopt([leg], hip); bpy.context.view_layer.update(); adopt(low, knee)
    box((0, 0, 0.83), (0.325, 0.20, 0.16), bot, parent=P)
    box((0, 0, 1.08), (0.40, 0.24, 0.40), top, parent=P, taper=(1.12, 1.0))
    box((0, 0, 0.91), (0.43, 0.27, 0.08), top, parent=P)
    if sp['stain']: blob((0.07, -0.125, 1.03), (0.07, 0.01, 0.055), M('mustard', '#d9a21b'), sub=1, parent=P)
    if sp.get('blouse'): box((0, -0.122, 1.10), (0.12, 0.012, 0.34), M('blouse', sp['blouse']), parent=P)
    for s in (-1, 1):
        sh = piv(f'sh{s}', (s*0.255, 0, 1.26), P); shs[s] = sh
        arm = [blob((s*0.235, 0, 1.25), (0.17, 0.17, 0.15), top, sub=1, parent=P), box((s*0.255, 0, 1.12), (0.115, 0.125, 0.22), top, parent=P),
               box((s*0.255, 0, 0.93), (0.07, 0.075, 0.26), skin if not sp.get('sleeves') else top, parent=P), blob((s*0.255, 0, 0.78), (0.14, 0.12, 0.14), skin, sub=1, parent=P),
               box((s*0.255, -0.075, 0.795), (0.04, 0.08, 0.04), skin, parent=P)]
        adopt(arm, sh); arms[s] = arm
    h0 = len(bpy.data.objects)
    box((0, 0, 1.31), (0.10, 0.10, 0.09), skin2, parent=P)
    blob((0, 0, 1.50), (0.30, 0.30, 0.34), skin, sub=2, parent=P)
    for s in (-1, 1): blob((s*0.152, 0.005, 1.49), (0.04, 0.05, 0.075), skin2, sub=1, parent=P)
    blob((0, -0.152, 1.47), (0.05, 0.05, 0.06), skin2, sub=1, parent=P)
    ey = sp.get('eyes', 'normal'); bs = sp.get('brow_s', 1.0)
    for s in (-1, 1):
        if ey == 'pop':   # eyes on springs
            for i in range(5): box((s*0.065, -0.14 - i*0.018, 1.53), (0.035 - i*0.003, 0.012, 0.035 - i*0.003), dark, parent=P)
            blob((s*0.065, -0.245, 1.53), (0.15, 0.13, 0.15), white, sub=2, parent=P); blob((s*0.065, -0.318, 1.53), (0.05, 0.03, 0.06), dark, sub=1, parent=P)
        else:
            sz = 1.0 if ey != 'wide' else 1.35
            blob((s*0.065, -0.135, 1.53), (0.07*sz, 0.03, 0.075*sz), white, sub=1, parent=P)
            ox, oz = ((-0.016*s, 0.014) if ey == 'roll' and s < 0 else (0.016*s*-1 if ey == 'roll' else 0, -0.014 if ey == 'roll' else 0))
            blob((s*0.065 + ox, -0.150, 1.53 + oz), (0.034, 0.02, 0.04), dark, sub=1, parent=P)
        box((s*0.068, -0.140, 1.595 + sp.get('brow_up', 0)), (0.085*bs, 0.02, 0.018*bs), brow, rot=(0, 0, s*sp.get('brow_rot', -6)), parent=P)
    mo = sp.get('mouth', 'smile')
    if mo == 'smile':
        xs = [-0.066 + i*0.022 for i in range(7)]
        for i in range(6):
            x0, x1 = xs[i], xs[i+1]; z0 = 1.372 + 7*x0*x0; z1 = 1.372 + 7*x1*x1
            box(((x0+x1)/2, -0.1475, (z0+z1)/2), (0.026, 0.015, 0.014), dark, rot=(0, -math.degrees(math.atan2(z1-z0, x1-x0)), 0), parent=P)
    elif mo in ('open', 'wide'):
        w_, h_ = (0.07, 0.07) if mo == 'open' else (0.10, 0.12)
        blob((0, -0.146, 1.385 - (0.0 if mo == 'open' else 0.02)), (w_, 0.03, h_), M('mouth', '#5a1620', .6), sub=1, parent=P)
    elif mo == 'flat':
        box((0, -0.1475, 1.382), (0.07, 0.015, 0.014), dark, parent=P)
    elif mo == 'frown':
        xs = [-0.066 + i*0.022 for i in range(7)]
        for i in range(6):
            x0, x1 = xs[i], xs[i+1]; z0 = 1.372 - 5*x0*x0; z1 = 1.372 - 5*x1*x1
            box(((x0+x1)/2, -0.1475, (z0+z1)/2), (0.026, 0.015, 0.014), dark, rot=(0, -math.degrees(math.atan2(z1-z0, x1-x0)), 0), parent=P)
    if sp.get('mustache'): box((0, -0.152, 1.425), (0.11, 0.02, 0.03), M('must', sp['mustache']), parent=P)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, location=(0, 0.012, 1.59)); h = bpy.context.object
    h.scale = (0.164, 0.168, 0.125); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    bm = bmesh.new(); bm.from_mesh(h.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < 0.0], context='VERTS'); bm.to_mesh(h.data); bm.free()
    _fin(h, hair, P)
    if sp['style'] == 'bowl':
        for i, x in enumerate((-0.105, -0.035, 0.035, 0.105)):
            box((x, -0.142, 1.645 - abs(x)*0.1), (0.072, 0.03, 0.06 + (0.012 if i % 2 else 0)), hair, rot=(10, 0, 0), parent=P)
        for s_ in (-1, 1): box((s_*0.152, 0.01, 1.585), (0.03, 0.17, 0.12), hair, parent=P)
        box((0, 0.145, 1.56), (0.29, 0.03, 0.17), hair, parent=P); box((0.04, -0.01, 1.72), (0.035, 0.05, 0.06), hair, rot=(0, 0, 28), parent=P)
    elif sp['style'] == 'bald': pass
    else:  # short / ponytail / bun: side + back blocks, small fringe
        for s_ in (-1, 1): box((s_*0.152, 0.01, 1.58), (0.03, 0.17, 0.11), hair, parent=P)
        box((0, 0.145, 1.54), (0.29, 0.03, 0.20), hair, parent=P)
        box((0, -0.15, 1.65), (0.26, 0.03, 0.045), hair, parent=P)
        if sp['style'] == 'ponytail': box((0, 0.20, 1.50), (0.07, 0.07, 0.26), hair, rot=(15, 0, 0), parent=P)
        if sp['style'] == 'bun': blob((0, 0.10, 1.74), (0.15, 0.15, 0.13), hair, sub=2, parent=P)
    if sp['glasses']:
        for s in (-1, 1):
            bpy.ops.mesh.primitive_torus_add(major_radius=0.038, minor_radius=0.006, major_segments=8, minor_segments=4, location=(s*0.065, -0.162, 1.525), rotation=(math.pi/2, 0, 0))
            _fin(bpy.context.object, dark, P)
        box((0, -0.162, 1.54), (0.03, 0.01, 0.01), dark, parent=P)
    if sp['pencil']: cyl((0.158, -0.03, 1.575), 0.009, 0.15, M('pencil', '#f2c230'), rot=(80, 0, 12), parent=P)
    headparts = [o for o in list(bpy.data.objects)[h0:] if o.type == 'MESH' and o.parent == P]
    npiv = piv('neck', (0, 0, 1.36), P); piv_v = Vector((0, 0, 1.36)); k = 1.28
    for o in headparts:
        o.location = piv_v + (o.location - piv_v) * k; o.scale = tuple(x*k for x in o.scale)
    adopt(headparts, npiv)
    if sp['pack']:
        pk = M('pack', '#2f3e6b')
        box((0, 0.20, 1.07), (0.30, 0.13, 0.36), pk, parent=P); box((0, 0.215, 1.27), (0.30, 0.13, 0.04), pk, rot=(-18, 0, 0), parent=P)
    return dict(root=root, hip=hips, knee=knees, sh=shs, neck=npiv, arm=arms)

def rot(o, x=0, y=0, z=0): o.rotation_euler = (math.radians(x), math.radians(y), math.radians(z))

def pose_sit(p, typing=True, look=-12):
    p['root'].location.z = -0.42 + p['root'].location.z
    for s in (-1, 1):
        rot(p['hip'][s], -90); rot(p['knee'][s], 90)
        if typing: rot(p['sh'][s], -68, 0, s*-6)
    rot(p['neck'], look)

def pose_stand(p, arms=((0, 0, 0), (0, 0, 0)), neck=(0, 0, 0)):
    rot(p['sh'][-1], *arms[0]); rot(p['sh'][1], *arms[1]); rot(p['neck'], *neck)
