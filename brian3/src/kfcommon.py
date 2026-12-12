# Shared helpers + sets + cast for videos 01-03.
import bpy, sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'shared'))
from brian_rig import mat, box, blob, cyl, setup_render, camera, _fin
from people import build_person, pose_sit, rot
import sets as S
from mathutils import Vector
R = math.radians
SK = dict(normal='#f1b894', green='#9acb8a', red='#e5584f', pale='#e8e3f0')
BRIAN = dict(bottom='#8fb2ea', pack=False, pencil=False, stain=False, skin=SK['normal'])
def cs(top, bottom, hair, skin, style='short', **kw):
    d = dict(top=top, bottom=bottom, hair=hair, brow=hair, skin=skin, style=style, stain=False, pencil=False, pack=False, long_pants=True, shoe='#2a2535'); d.update(kw); return d
REYES = cs('#7a4f8f', '#3a3350', '#2b1d19', '#e0b08c', 'bun', glasses=True, scale=1.08, blouse='#f3e6d0', brow_s=2.0)
JANITOR = cs('#4a7fb5', '#38557a', '#6b6b73', '#d9a77f', 'short', sleeves=True, scale=2.05, mustache='#6b6b73', brow_s=1.6)
LUNCH = cs('#f4f4f6', '#6b7280', '#8b5a2b', '#e6b898', 'bun', scale=1.05, sleeves=True, blouse='#f4f4f6', brow_s=1.6)
KEVIN = cs('#f2c230', '#3d4f7a', '#2b1d19', '#c68e5f', 'short', scale=0.97)
CHAD = cs('#ff7a59', '#2f6fb5', '#3b2a1c', '#e0a97c', 'short', scale=1.04)
MADISON = cs('#ff7ab6', '#2f7a6b', '#c9923a', '#f1c9a5', 'ponytail', scale=0.98)
TYLER = cs('#14b8a6', '#3a3a52', '#2b1d19', '#a8774f', 'short', scale=1.02)
PRIYA = cs('#a98be0', '#2d2d44', '#1c1412', '#c58b62', 'bun', scale=0.97)
PILOT = cs('#ffffff', '#1d2a4a', '#6b4a2f', '#e6b898', 'short', scale=1.06, sleeves=True)
def P(name, spec, **kw): d = dict(BRIAN if name == 'Brian' else {}); d.update(spec); d.update(kw); return d
def person(name, spec, origin=(0, 0, 0), yaw=0): return build_person(name, spec, origin, yaw)
def brian(origin=(0, 0, 0), yaw=0, **kw): return build_person('Brian', P('Brian', {}, **kw), origin, yaw)
def adopt(o, piv, root):
    bpy.context.view_layer.update(); o.parent = piv; o.matrix_parent_inverse = (root.matrix_world.inverted() @ piv.matrix_world).inverted()
def acc(p, kind, col=None):
    r, n = p['root'], p['neck']; objs = []
    if kind == 'shades':
        objs = [box((0, -0.205, 1.585), (0.27, 0.03, 0.07), mat('shade', '#0b0b10', .2), parent=r), box((0, -0.19, 1.62), (0.29, 0.03, 0.012), mat('shade2', '#0b0b10'), parent=r)]
    elif kind == 'sombrero':
        objs = [cyl((0, 0.01, 1.80), 0.40, 0.02, mat('somb', '#e8c45a', .8), parent=r, v=12), cyl((0, 0.01, 1.93), 0.16, 0.27, mat('somb2', '#e8c45a', .8), parent=r, v=8),
                cyl((0, 0.01, 1.84), 0.165, 0.04, mat('sombband', '#d6402b'), parent=r, v=8)]
    elif kind == 'cap':
        objs = [cyl((0, 0.0, 1.84), 0.2, 0.09, mat('capm', '#1d2a4a'), parent=r, v=8), box((0, -0.2, 1.80), (0.22, 0.14, 0.025), mat('capm', '#1d2a4a'), parent=r)]
    elif kind == 'lei':
        for i in range(12):
            a = i/12*2*math.pi; objs.append(blob((0.2*math.cos(a), -0.08+0.13*math.sin(a)-0.1, 1.27), (0.075,)*3, mat('lei%d' % (i % 3), ['#ff4d6d', '#ffd23f', '#ff9f1c'][i % 3]), 1, parent=r))
    elif kind == 'hawaii':
        objs = [box((0, -0.125, 1.08), (0.405, 0.012, 0.36), mat('hawaii', '#12b5a8'), parent=r)] + [blob((-0.12+0.08*i, -0.135, 1.0+0.07*(i % 2)), (0.05,)*3, mat('hf%d' % (i % 2), ['#ff4d6d', '#ffd23f'][i % 2]), 1, parent=r) for i in range(4)]
    elif kind == 'hairnet':
        objs = [blob((0, 0.02, 1.86), (0.40, 0.40, 0.2), mat('hnet', '#ffffff', .6), 2, parent=r)]
    for o in objs:
        if kind in ('shades', 'sombrero', 'cap', 'hairnet'): adopt(o, n, r)
    return objs
def emit(color, strength=3.0, name='em'):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    e = nt.nodes.new('ShaderNodeEmission'); e.inputs['Color'].default_value = (*[(int(color[i:i+2], 16)/255)**2.2 for i in (1, 3, 5)], 1); e.inputs['Strength'].default_value = strength
    o = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0], o.inputs[0]); return m
def metal(name, hexc, rough=0.25):
    m = mat(name, hexc, rough); m.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value = 0.9; return m
def glass(name, hexc, alpha=0.35):
    m = mat(name, hexc, .1); m.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = alpha; return m
def start(night=False, wall=None, room=True):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    if room: S.room(wall=wall or '#b9c6ee', night=night)
    else:
        w = bpy.data.worlds.new('W'); bpy.context.scene.world = w; w.use_nodes = True; bg = w.node_tree.nodes['Background']; bg.inputs['Color'].default_value = (.75, .8, .95, 1); bg.inputs['Strength'].default_value = .45
    S.day_lights()
def cam(loc, tgt, lens=40, roll=0):
    c = camera(loc, tgt, lens)
    if roll: c.rotation_euler.rotate_axis('Z', R(roll))
    return c
def ring(x, y, z, r=0.5, rotx=90, col='#ffffff', st=3.0):
    bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=0.03, major_segments=24, minor_segments=6, location=(x, y, z), rotation=(R(rotx), 0, 0)); _fin(bpy.context.object, emit(col, st, 'ring'))
def confetti(cx, cy, cz, n=70, spread=1.4, seed=3):
    r = random.Random(seed); cols = ['#ff3b30', '#ffd23f', '#14b8a6', '#3d6fd1', '#ff7ab6', '#6bd16b']
    for i in range(n): box((cx+r.uniform(-spread, spread), cy+r.uniform(-0.7, 0.5), cz+r.uniform(-0.7, 1.4)), (0.05, 0.015, 0.09), emit(cols[i % 6], 1.5, 'cf%d' % (i % 6)), rot=(r.uniform(0, 180), r.uniform(0, 180), r.uniform(0, 180)))
def debris(cx, cy, cz, n=18, spread=1.2, col='#d9d2c3', seed=4, size=0.18):
    r = random.Random(seed)
    for i in range(n): box((cx+r.uniform(-spread, spread), cy+r.uniform(-0.6, 0.4), cz+r.uniform(-0.6, 1.0)), (size*r.uniform(.5, 1.3), size*r.uniform(.5, 1.3), size*r.uniform(.3, .8)), mat('deb', col, .9), rot=(r.uniform(0, 180), r.uniform(0, 180), r.uniform(0, 180)))
def img(fn, loc, size, rot_=(90, 0, 0), st=1.0): return S.plane(loc, size, S.emit_img('i_'+fn, fn, st), rot=rot_)
def hand_at(p, side): return p['arm'][side][3].matrix_world.translation
def run_pose(p, ph=0):
    a, b = (-55, 25) if ph == 0 else (25, -55)
    rot(p['hip'][-1], a); rot(p['knee'][-1], 70 if ph == 0 else 15); rot(p['hip'][1], b); rot(p['knee'][1], 15 if ph == 0 else 70)
    rot(p['sh'][-1], b*1.2); rot(p['sh'][1], a*1.2)
def sit(p, typing=True): pose_sit(p, typing)
def pixels(cx, cy, cz, n=40, spread=0.5, col='#7ee8ff', seed=9):
    r = random.Random(seed)
    for i in range(n): box((cx+r.uniform(-spread, spread), cy+r.uniform(-spread*0.6, spread*0.6), cz+r.uniform(-spread, spread)), (0.06, 0.06, 0.06), emit(col, 3.0, 'px'), rot=(r.uniform(0, 90), r.uniform(0, 90), 0))
def steam(cx, cy, cz, n=8, spread=0.3, seed=2):
    r = random.Random(seed)
    for i in range(n): blob((cx+r.uniform(-spread, spread), cy+r.uniform(-spread, spread), cz+i*0.12), (0.2+0.03*i,)*3, mat('stm', '#f2f2f5', .9), 1)
def wedge(loc, r, frac, depth, m, rot_=(0, 0, 0)):
    import bmesh
    n = max(2, int(frac*16)); verts = [(0, 0, 0)] + [(r*math.cos(i/n*frac*2*math.pi), r*math.sin(i/n*frac*2*math.pi), 0) for i in range(n+1)]
    me = bpy.data.meshes.new('wd'); bm = bmesh.new(); vs = [bm.verts.new(v) for v in verts]; bm.faces.new(vs); bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
    res = bmesh.ops.extrude_face_region(bm, geom=bm.faces[:]); vv = [g for g in res['geom'] if isinstance(g, bmesh.types.BMVert)]
    bmesh.ops.translate(bm, vec=(0, 0, depth), verts=vv); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new('wedge', me); bpy.context.collection.objects.link(o); o.location = loc; o.rotation_euler = [R(a) for a in rot_]; return _fin(o, m)

# ---------------- sets ----------------
def ceil(): S.plane((0, 0, 2.8), (14, 14), mat('ceil', '#e9e4da', .95), rot=(180, 0, 0))
def classroom():
    start(); S.window(x=-1.8, z=1.8); S.plane((0.9, 2.35, 1.7), (2.6, 1.2), mat('wb', '#f8f9fa', .4), rot=(90, 0, 0)); ceil()
def hallway(length=16, hw=1.5, fl='#d9d3c3'):
    start(room=False); S.light('AREA', (0, 2, 2.6), 380, 3, (0, 0, 0)); S.light('AREA', (0, -1, 2.6), 200, 3, (0, 0, 0))
    S.plane((0, length/2-3, 0), (hw*2, length), mat('hfl', fl, .5)); S.plane((0, length/2-3, 2.8), (hw*2, length), mat('hceil', '#eceae3', .95), rot=(180, 0, 0))
    for s in (-1, 1): S.plane((s*hw, length/2-3, 1.4), (length, 2.8), mat('hwall', '#c9d6e8', .9), rot=(90, 0, 90*s))
    S.plane((0, length-3, 1.4), (hw*2, 2.8), mat('hend', '#c9d6e8', .9), rot=(90, 0, 0))
    for i in range(int(length/0.5)):
        y = -3 + i*0.5
        for s in (-1, 1): box((s*(hw-0.12), y, 1.0), (0.24, 0.46, 1.8), mat('lk%d' % (i % 3), ['#3b6fd1', '#d9483b', '#2f9e8f'][i % 3], .5)); box((s*(hw-0.235), y+0.13, 1.1), (0.02, 0.05, 0.14), mat('lkh', '#d8d8dc'))
def bathroom():
    start(room=False); S.light('AREA', (0, -2, 3), 260, 4, (50, 0, 0)); S.light('POINT', (0, 0.4, 2.5), 90, 0)
    S.plane((0, 0, 0), (6, 6), mat('bfl', '#9fb7b0', .4)); S.plane((0, 1.6, 1.5), (6, 3), mat('bw', '#cfe6e0', .5), rot=(90, 0, 0)); S.plane((-1.5, 0, 1.5), (6, 3), mat('bw', '#cfe6e0', .5), rot=(90, 0, 90)); S.plane((1.5, 0, 1.5), (6, 3), mat('bw', '#cfe6e0', .5), rot=(90, 0, -90)); S.plane((0, 0, 3), (6, 6), mat('bc', '#e9eeee', .9), rot=(180, 0, 0))
    for sx in (-0.85, 0.85): box((sx, 0.5, 0.95), (0.04, 1.8, 1.7), mat('stall', '#7aa6c9', .5))
    box((0, 1.45, 0.95), (1.7, 0.04, 1.7), mat('stall', '#7aa6c9', .5))
def toilet(x=0, y=1.0, glow=False):
    w = emit('#7ef9ff', 5, 'tglow') if glow else mat('toilet', '#f2f4f6', .3)
    box((x, y+0.3, 0.45), (0.4, 0.2, 0.55), mat('tank', '#f2f4f6', .3)); cyl((x, y, 0.28), 0.22, 0.4, mat('tbase', '#f2f4f6', .3), v=8)
    cyl((x, y-0.02, 0.5), 0.26, 0.06, mat('tseat', '#f2f4f6', .3), v=10); cyl((x, y-0.02, 0.535), 0.19, 0.03, w, v=10)
def cafeteria():
    start(wall='#f1dfb8'); ceil(); 
    for i in range(3): box((-2.2+i*2.2, 2.3, 1.7), (1.0, 0.05, 0.6), mat('menu', '#f8f9fa', .4))
def soup_pot(x=0, y=0.8, r=0.95):
    cyl((x, y, 0.55), r, 1.1, mat('pot', '#9aa3ad', .35), v=14); cyl((x, y, 1.12), r*0.93, 0.03, emit('#ff9a3c', 1.2, 'soup'), v=14)
    for s in (-1, 1): box((x+s*(r+0.06), y, 0.9), (0.14, 0.1, 0.1), mat('pot2', '#6b7480'))
def gym():
    start(wall='#e8d8b8'); S.plane((0, 0, 0.001), (14, 14), mat('gymfl', '#d9a066', .4)); box((0, 1.3, 0.3), (5, 2.2, 0.6), mat('gstage', '#9a6a3a', .6)); ceil()
    box((0, 2.3, 2.0), (4.5, 0.05, 0.5), mat('banner', '#d6402b'))
def robot(x=0, y=0, yaw=0, s=1.0, screen=None, arm3=False, eyes='#ff2a2a', head=True, hp=None, point=None):
    ch = metal('chrome', '#d6dbe4', .18); dk = metal('rdark', '#6b7280', .35); eyem = emit(eyes, 6, 'reye')
    root = bpy.data.objects.new('Robot', None); bpy.context.collection.objects.link(root); root.location = (x, y, 0); root.rotation_euler = (0, 0, R(yaw)); root.scale = (s, s, s)
    pcs = []
    for sx in (-1, 1): pcs += [box((sx*0.28, 0, 0.55), (0.28, 0.3, 1.1), dk), box((sx*0.28, -0.05, 0.06), (0.36, 0.5, 0.12), ch)]
    pcs += [box((0, 0, 1.55), (1.0, 0.55, 0.9), ch), box((0, 0, 1.0), (0.7, 0.4, 0.2), dk)]
    sh = {}
    for sx in (-1, 1):
        pv = bpy.data.objects.new('rsh%d' % sx, None); bpy.context.collection.objects.link(pv); pv.parent = root; pv.location = (sx*0.66, 0, 1.85); sh[sx] = pv
        a = [box((sx*0.66, 0, 1.55), (0.22, 0.24, 0.8), ch), box((sx*0.66, 0, 1.0), (0.2, 0.22, 0.5), dk), box((sx*0.66, 0, 0.68), (0.3, 0.3, 0.2), ch)]
        for o in a: adopt(o, pv, root)
        pcs.append(blob((sx*0.66, 0, 1.9), (0.3, 0.3, 0.3), dk, 1))
    if head:
        hd = [box((0, 0, 2.3), (0.58, 0.5, 0.5), ch), box((0, -0.26, 2.32), (0.46, 0.04, 0.16), mat('visor', '#10131a', .2)), box((-0.12, -0.285, 2.32), (0.1, 0.03, 0.08), eyem), box((0.12, -0.285, 2.32), (0.1, 0.03, 0.08), eyem),
              cyl((0, 0, 2.65), 0.02, 0.2, dk), blob((0, 0, 2.76), (0.1,)*3, emit('#ff2a2a', 4, 'ant'), 1)]
        if hp: [setattr(o, 'location', o.location + Vector(hp)) for o in hd]
        pcs += hd
    if screen: pcs.append(img(screen, (0, -0.285, 1.6), (0.8, 0.5), rot_=(90, 0, 0), st=1.4))
    for o in pcs:
        if o.parent is None: adopt(o, root, root) if False else setattr(o, 'parent', root)
    if arm3:
        pv = bpy.data.objects.new('rsh3', None); bpy.context.collection.objects.link(pv); pv.parent = root; pv.location = (0, -0.3, 1.85); sh[0] = pv
        a = [box((0, -0.45, 1.9), (0.2, 0.7, 0.2), ch)]; [adopt(o, pv, root) for o in a]
    return dict(root=root, sh=sh)
def desks(rows=3, cols=3, x0=-1.6, y0=0.2):
    for r_ in range(rows):
        for c in range(cols): S.desk(x0+c*1.1, y0+r_*1.0, 0.7, 0.45, 0.7)
def pizza_wedge(loc, r=0.35, rot_=(0, 0, 0)):
    return [wedge(loc, r, 3/8, 0.035, mat('crust', '#e0a24a', .7), rot_), wedge((loc[0], loc[1], loc[2]+0.036), r*0.93, 3/8, 0.015, mat('cheese', '#ffc83d', .5), rot_)]
