# Keyframe stills for "3 percent" (barelypassingbrian video 1).  Blender python:
#   python src/kf.py -- <name|all> <outdir> [scale]      e.g.  blender -b -P src/kf.py -- all out 1.0
import bpy, sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'shared'))
from brian_rig import mat, box, blob, cyl, setup_render, camera, _fin
from people import build_person, pose_sit, rot
import sets as S
from mathutils import Vector
R = math.radians
SK = dict(normal='#f1b894', green='#9acb8a', red='#e5584f', pale='#e8e3f0')
BRIAN = dict(bottom='#8fb2ea', pack=False, pencil=False, stain=False, skin=SK['normal'])          # pajama shorts
REYES = dict(top='#7a4f8f', bottom='#3a3350', hair='#2b1d19', brow='#2b1d19', style='bun', glasses=True, stain=False, pencil=False, pack=False,
             long_pants=True, scale=1.08, skin='#e0b08c', blouse='#f3e6d0', shoe='#2a2535', brow_s=2.0)
PRINCIPAL = dict(top='#3a3f55', bottom='#2d3144', hair='#bdbdc4', brow='#8e8e96', style='short', stain=False, pencil=False, pack=False, long_pants=True,
                 scale=1.06, skin='#e6b898', blouse='#ffffff', shoe='#1e1e24', mustache='#9a9aa3', sleeves=True)
JANITOR = dict(top='#4a7fb5', bottom='#38557a', hair='#6b6b73', brow='#6b6b73', style='short', stain=False, pencil=False, pack=False, long_pants=True,
               scale=0.84, skin='#d9a77f', shoe='#3b2f26', sleeves=True)
def P(name, spec, **kw): d = dict(BRIAN if name == 'Brian' else {}); d.update(spec); d.update(kw); return d

def start(night=False, wall=None): bpy.ops.wm.read_factory_settings(use_empty=True); S.room(wall=wall or '#b9c6ee', night=night); S.day_lights() if not night else S.night_lights()
def cam(loc, tgt, lens=40, roll=0):
    c = camera(loc, tgt, lens)
    if roll: c.rotation_euler.rotate_axis('Z', R(roll))
    return c
def person(name, spec, origin=(0, 0, 0), yaw=0): return build_person(name, spec, origin, yaw)
def brian(**kw): return person('Brian', P('Brian', {}, **kw), origin=kw.pop('origin', (0, 0, 0))) if False else None
def emit(color, strength=3.0, name='em'):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    e = nt.nodes.new('ShaderNodeEmission'); e.inputs['Color'].default_value = (*[(int(color[i:i+2], 16)/255)**2.2 for i in (1, 3, 5)], 1); e.inputs['Strength'].default_value = strength
    o = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0], o.inputs[0]); return m

# ---------- sets ----------
def bedroom():
    start(); S.bed(0, 0.9); S.window(x=-1.6, z=1.8); S.shelf_poster(1.2, 1.8); S.shelf_poster(-0.4, 2.0, '#a5e8c0', '#e8c8a5')
    box((1.35, 0.35, 0.28), (0.45, 0.4, 0.55), mat('nightstand', '#c99b6d')); rnd = random.Random(2)
    for i in range(6): box((rnd.uniform(-2.2, 2.2), rnd.uniform(-1.8, 0.2), 0.02), (0.3, 0.25, 0.04), mat('cloth%d' % i, ['#e5484d', '#3d6fd1', '#f2c230', '#6f8f72', '#a98be0', '#ffffff'][i]), rot=(0, 0, rnd.uniform(0, 180)))
def classroom(night=False):
    start(); S.window(x=-1.8, z=1.8); S.plane((0.9, 2.35, 1.7), (2.6, 1.2), mat('wb', '#f8f9fa', .4), rot=(90, 0, 0))
    S.plane((0, 0, 2.8), (14, 14), mat('ceil', '#e9e4da', .95), rot=(180, 0, 0))
def office():
    start(wall='#c9d3b8'); S.window(x=-2.0, z=1.9); S.plane((0, 0, 2.8), (14, 14), mat('ceil', '#e9e4da', .95), rot=(180, 0, 0))
    wood = mat('dwood', '#6f4a2f'); box((0.2, 1.1, 0.72), (1.9, 0.9, 0.08), wood); box((0.2, 1.1, 0.36), (1.8, 0.8, 0.7), mat('dwood2', '#5a3b25'))
    S.wall_img('paper_plain.png', (1.4, 2.37, 1.9), (0.5, 0.7), strength=0.8); box((1.4, 2.36, 1.9), (0.62, 0.02, 0.82), mat('frame2', '#d4af37'))
    cyl((-0.8, 1.9, 0.15), 0.15, 0.3, mat('pot', '#b5651d')); [blob((-0.8 + dx, 1.9, 0.5 + dz), (0.35, 0.35, 0.3), mat('leaf', '#4a9e5c'), 2) for dx, dz in ((0, 0.1), (0.12, 0.28), (-0.12, 0.3))]
def ceiling_hole(x=0, y=0, w=0.9):
    m = mat('ceil2', '#e9e4da', .95); z = 2.8
    for sx, sy, bx, by in ((0, 1, 14, 6.5), (0, -1, 14, 6.5), (1, 0, 6.5, w), (-1, 0, 6.5, w)):
        box((x+sx*(w/2+bx/2 if sx else 0), y+sy*(w/2+by/2 if sy else 0), z), (bx if sx == 0 else bx, by if sy == 0 else by, 0.1), m)
def desk(x=0, y=0, w=1.0): S.desk(x, y, w, 0.6, 0.72)
def pj(): return dict(bottom='#8fb2ea', pack=False, pencil=False, stain=False)
def hand_at(p, side): return p['arm'][side][3].matrix_world.translation
def flame(x, y, z, s=1.0, seed=1):
    r = random.Random(seed)
    for i in range(7):
        dx, dy = r.uniform(-0.15, 0.15)*s, r.uniform(-0.08, 0.08)*s; h = r.uniform(0.35, 0.7)*s
        bpy.ops.mesh.primitive_cone_add(vertices=5, radius1=0.1*s*r.uniform(.8, 1.3), depth=h, location=(x+dx, y+dy, z+h/2)); o = bpy.context.object
        o.rotation_euler = (R(r.uniform(-12, 12)), R(r.uniform(-12, 12)), 0); _fin(o, emit(['#ff3b1a', '#ff7a1a', '#ffb31a'][i % 3], 2.2, 'flame%d' % (i % 3)))
def ring(x, y, z, r=0.5, rotx=90): 
    bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=0.03, major_segments=24, minor_segments=6, location=(x, y, z), rotation=(R(rotx), 0, 0)); _fin(bpy.context.object, emit('#ffffff', 3.0, 'ring'))
def confetti(cx, cy, cz, n=70, spread=1.4, seed=3):
    r = random.Random(seed); cols = ['#ff3b30', '#ffd23f', '#14b8a6', '#3d6fd1', '#ff7ab6', '#6bd16b']
    for i in range(n):
        box((cx+r.uniform(-spread, spread), cy+r.uniform(-0.7, 0.5), cz+r.uniform(-0.7, 1.4)), (0.05, 0.015, 0.09), emit(cols[i % 6], 1.5, 'cf%d' % (i % 6)), rot=(r.uniform(0, 180), r.uniform(0, 180), r.uniform(0, 180)))
def flying_papers(cx, cy, cz, n=18, spread=1.4, seed=4):
    r = random.Random(seed)
    for i in range(n): box((cx+r.uniform(-spread, spread), cy+r.uniform(-0.8, 0.3), cz+r.uniform(-0.5, 1.2)), (0.22, 0.004, 0.3), mat('fp', '#ffffff', .6), rot=(r.uniform(0, 180), r.uniform(0, 180), r.uniform(0, 180)))
def sharpie(x, y, z, rot_=(0, 0, 0)):
    box((x, y, z), (0.03, 0.03, 0.2), mat('sharpie', '#16161a'), rot=rot_); box((x, y, z+0.13), (0.034, 0.034, 0.07), mat('sharpcap', '#8e8e96'), rot=rot_)
def paper_plane(fn, loc, size, rot_=(0, 0, 0), strength=0.9): return S.plane(loc, size, S.emit_img('p_'+fn, fn, strength), rot=rot_)
def blur_hands(p, side, k=3, dz=0.05):
    pass

# ---------- keyframes ----------
def k01a():  # top-down, room spinning, Brian face-down on bed, green
    bedroom(); b = person('Brian', P('Brian', {}, skin=SK['green'], mouth='flat'), origin=(0, 1.75, 0.66)); b['root'].rotation_euler = (R(90), 0, R(8))
    cam((0, 0.9, 4.2), (0, 0.9, 0.5), 40, roll=28)
def k01b():  # extreme close-up: eyes rolling, green
    bedroom(); b = person('Brian', P('Brian', {}, skin=SK['green'], eyes='roll', mouth='frown', brow_rot=14)); rot(b['neck'], 0, 0, 12); cam((0.3, -0.85, 1.58), (0, 0, 1.55), 45, roll=22)
def k02a():  # phone buzzing on nightstand, hand flopping on it
    bedroom(); S.emit_img  # noqa
    box((1.35, 0.35, 0.58), (0.09, 0.17, 0.012), mat('phoneb', '#16161a'), rot=(0, 0, 12)); paper_plane('phone_notif.png', (1.35, 0.35, 0.5875), (0.08, 0.16), rot_=(0, 0, 12), strength=1.5)
    ring(1.35, 0.35, 0.6, 0.12, rotx=0); ring(1.35, 0.35, 0.6, 0.2, rotx=0)
    box((0.85, 0.45, 0.66), (0.28, 0.1, 0.1), mat('slv', '#5fae7a'), rot=(0, 0, -12)); blob((1.18, 0.38, 0.64), (0.12, 0.12, 0.09), mat('hskin', SK['normal']), 1)
    cam((0.8, -0.5, 1.5), (1.25, 0.35, 0.58), 38, roll=-8)
def k02b():  # phone screen: huge red 3%
    bedroom(); box((0, 0, 0), (0.001, 0.001, 0.001), mat('x', '#000000'))
    bpy.ops.mesh.primitive_plane_add(size=20, location=(0, 0.2, 0), rotation=(R(90), 0, 0)); _fin(bpy.context.object, mat('bgdark', '#0d1117', .9))
    ring(0, 0.1, 0, 1.1); ring(0, 0.1, 0, 1.6)
    paper_plane('phone_3pct.png', (0, 0, 0), (0.9, 1.6), rot_=(90, 0, 0), strength=1.2); cam((0, -2.2, 0), (0, 0, 0), 50)
def k02c():  # eyes pop on springs, jaw to the floor
    bedroom(); b = person('Brian', P('Brian', {}, skin=SK['pale'], eyes='pop', mouth='wide', brow_up=0.06, brow_rot=-14)); blob((0, -0.17, 1.2), (0.12, 0.05, 0.55), mat('jaw', '#5a1620', .6), 1)
    blob((0, -0.15, 0.95), (0.09, 0.05, 0.14), mat('tongue', '#d9566b'), 1); cam((0.45, -1.5, 1.6), (0, 0, 1.4), 45, roll=-6)
def k03a():  # paper with the 3 on desk (top-down), sharpie coming
    classroom(); S.desk(0, 0, 1.4, 0.8, 0.72); paper_plane('paper_3.png', (0, 0, 0.752), (0.42, 0.58), rot_=(0, 0, 4)); sharpie(0.25, 0.1, 0.9, (-60, 0, 20))
    blob((0.38, 0.2, 1.02), (0.1, 0.1, 0.08), mat('hs', SK['normal']), 1); box((0.5, 0.28, 1.05), (0.12, 0.35, 0.1), mat('sl', '#5fae7a'), rot=(0, 0, 25)); cam((0, -0.05, 1.7), (0, 0, 0.75), 42, roll=4)
def k03b():  # sharpie turns the 3 into an 8
    classroom(); S.desk(0, 0, 1.4, 0.8, 0.72); paper_plane('paper_8.png', (0, 0, 0.752), (0.42, 0.58), rot_=(0, 0, 4)); sharpie(0.05, -0.05, 0.86, (-30, 0, 15))
    blob((0.12, 0.05, 0.96), (0.1, 0.1, 0.08), mat('hs', SK['normal']), 1); box((0.28, 0.2, 1.0), (0.12, 0.35, 0.1), mat('sl', '#5fae7a'), rot=(0, 0, 25)); cam((0.1, -0.8, 1.45), (0.02, -0.02, 0.75), 42, roll=-5)
def k03c():  # ink bleeds, page solid black
    classroom(); S.desk(0, 0, 1.4, 0.8, 0.72); paper_plane('paper_black.png', (0, 0, 0.752), (0.42, 0.58), rot_=(0, 0, 4))
    r = random.Random(8)
    for i in range(14): blob((r.uniform(-.28, .28), r.uniform(-.34, .34), 0.753), (r.uniform(.08, .2),)*2 + (0.004,), mat('ink', '#050507', .3), 1)
    cam((0.1, -0.8, 1.3), (0, 0, 0.75), 45, roll=-4)
def k04a():  # Ms. Reyes spots the black page
    classroom(); r = person('Reyes', REYES, origin=(0.3, 1.6, 0), yaw=0); r['root'].location = (0.3, 1.6, 0); rot(r['sh'][1], -75, 0, 0)
    pw = hand_at(r, 1); paper_plane('paper_black.png', (pw.x - 0.05, pw.y - 0.1, pw.z + 0.12), (0.26, 0.36), rot_=(90, 0, 0))
    r2 = person('RB', dict(REYES), origin=(5, 5, 0)); [setattr(o, 'hide_render', True) for o in bpy.data.objects if o.name.startswith('RB')]
    cam((0.45, -0.9, 1.55), (0.3, 1.6, 1.5), 34)
def k04b():  # Brian stuffs the paper into his mouth
    classroom(); S.desk(0, 0.4, 1.2, 0.6, 0.72); S.chair(0, -0.2, d=-1); b = person('Brian', P('Brian', {}, mouth='open', eyes='wide'), origin=(0, -0.2, 0), yaw=180); pose_sit(b, False)
    rot(b['sh'][1], 125, 0, 0); rot(b['neck'], 0, 0, 0)
    box((0, 0.2, 1.1), (0.05, 0.28, 0.2), mat('wad', '#ffffff', .6), rot=(10, 0, 0)); cam((0.35, 1.5, 1.4), (0, -0.2, 1.1), 42, roll=-5)
def k04c():  # see-through torso, glowing 3% in stomach
    classroom(); b = person('Brian', P('Brian', {}, skin=SK['green'], mouth='open')); mt = bpy.data.materials['Briantop']; mt.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = 0.22
    paper_plane('stomach.png', (0, -0.04, 0.98), (0.24, 0.16), rot_=(90, 0, 0), strength=3.0); cam((0.5, -2.0, 1.25), (0, 0, 1.15), 42)
def k05a():  # chugging gallon of orange juice
    classroom(); b = person('Brian', P('Brian', {}, mouth='flat')); rot(b['neck'], 28); rot(b['sh'][-1], -105, 0, 12); rot(b['sh'][1], -105, 0, -12)
    box((0, -0.3, 1.4), (0.22, 0.14, 0.32), mat('jug', '#f59f00', .4), rot=(-20, 0, 0)); box((0, -0.3, 1.62), (0.07, 0.07, 0.08), mat('cap', '#ffffff'), rot=(-20, 0, 0)); paper_plane('jug_label.png', (0, -0.375, 1.36), (0.16, 0.11), rot_=(70, 0, 0))
    for s in (-1, 1): blob((s*0.14, -0.12, 1.42), (0.14, 0.12, 0.12), mat('cheek', SK['normal']), 1)
    cam((0.7, -1.9, 1.5), (0, 0, 1.4), 42)
def k05b():  # belly inflates like a balloon
    classroom(); b = person('Brian', P('Brian', {}, mouth='wide', eyes='wide', skin=SK['red'])); blob((0, -0.28, 1.0), (0.78, 0.66, 0.78), mat('belly', '#f59f00', .35), 3)
    rot(b['sh'][-1], 0, 25, 0); rot(b['sh'][1], 0, -25, 0); cam((0.8, -2.2, 1.2), (0, 0, 1.0), 40)
def k05c():  # floating off the floor
    classroom(); b = person('Brian', P('Brian', {}, mouth='wide', eyes='wide'), origin=(0, 0, 0.7)); blob((0, -0.28, 1.7), (0.78, 0.66, 0.78), mat('belly', '#f59f00', .35), 3)
    rot(b['sh'][-1], 0, 70, 0); rot(b['sh'][1], 0, -70, 0); rot(b['hip'][-1], 0, 10, 0); rot(b['hip'][1], 0, -10, 0)
    for i in range(10): blob((random.Random(i).uniform(-.8, .8), -0.8, 0.3 + i*0.18), (0.08,)*3, mat('bub', '#ffd27a', .3), 1)
    cam((0.9, -2.6, 0.5), (0, 0, 1.5), 36)
def k06a():  # rising through the classroom ceiling
    classroom(); ceiling_hole(0, 0, 0.9)
    b = person('Brian', P('Brian', {}, mouth='wide', eyes='wide'), origin=(0, 0, 1.3)); rot(b['sh'][-1], 0, 160, 0); rot(b['sh'][1], 0, -160, 0); blob((0, -0.26, 2.0), (0.7, 0.6, 0.7), mat('belly', '#f59f00', .35), 3)
    r = random.Random(11)
    for i in range(10): box((r.uniform(-0.7, 0.7), r.uniform(-0.6, 0.2), r.uniform(1.8, 2.6)), (0.14, 0.14, 0.03), mat('tile', '#e9e4da', .95), rot=(r.uniform(0, 90), r.uniform(0, 90), r.uniform(0, 90)))
    cam((1.0, -3.0, 1.0), (0, 0, 2.5), 36)
def k06b():  # bursting through the principal's floor, bouncing off the ceiling
    office(); [box((x, y, 0.05), (0.2, 0.2, 0.03), mat('ft', '#8a6b4a'), rot=(random.Random(i).uniform(0, 90), 0, random.Random(i + 5).uniform(0, 90))) for i, (x, y) in enumerate([(0.3, -0.3), (-0.4, -0.2), (0.5, 0.2), (-0.2, 0.3), (0.1, -0.5)])]
    b = person('Brian', P('Brian', {}, mouth='wide', eyes='wide'), origin=(0, -0.3, 1.15)); rot(b['sh'][-1], 0, 150, 0); rot(b['sh'][1], 0, -150, 0); blob((0, -0.56, 1.85), (0.66, 0.56, 0.66), mat('belly', '#f59f00', .35), 3)
    ring(0, -0.3, 2.78, 0.55, rotx=0); p = person('Principal', PRINCIPAL, origin=(1.3, 0.9, 0), yaw=200); cam((2.2, -3.2, 1.6), (0.3, 0, 1.6), 34)
def k06c():  # principal drops the mug, coffee splash
    office(); p = person('Principal', P('Principal', PRINCIPAL, eyes='wide', mouth='open', brow_up=0.05, brow_s=1.6, skin=SK['pale']), origin=(0, 0.2, 0), yaw=0); rot(p['sh'][1], -50, 0, 0)
    cyl((0.28, -0.35, 0.95), 0.06, 0.1, mat('mug', '#e8e8ea'), rot=(25, 0, 10)); r = random.Random(7)
    for i in range(14): blob((0.28 + r.uniform(-0.3, 0.3), -0.35 + r.uniform(-0.15, 0.1), 0.95 + r.uniform(-0.3, 0.45)), (r.uniform(.04, .1),)*3, mat('coffee', '#4a2c17', .3), 1)
    cam((0.5, -1.7, 1.45), (0.1, 0.2, 1.3), 40)
def k07a():  # principal points at the door
    office(); p = person('Principal', P('Principal', PRINCIPAL, mouth='flat', brow_rot=10, brow_s=1.5), origin=(-0.2, 0.7, 0), yaw=0); rot(p['sh'][1], 0, -88, 0); rot(p['sh'][-1], -50, 0, 0)
    box((2.6, 2.37, 1.1), (0.9, 0.06, 2.1), mat('door', '#9b6b43')); blob((2.4, 2.3, 1.05), (0.07,)*3, mat('knob', '#d4af37'), 1)
    b = person('Brian', P('Brian', {}, mouth='flat', eyes='wide'), origin=(0.9, -0.1, 0), yaw=180); rot(b['neck'], 0, 0, -8); cam((1.0, -3.6, 1.5), (0.4, 0.7, 1.2), 32)
def k07b():  # Brian opens a laptop, Carnile question
    office(); S.desk(0.2, 0.6, 1.8, 0.8, 0.72); S.chair(0.1, -0.35, d=-1); b = person('Brian', P('Brian', {}, mouth='flat'), origin=(0.1, -0.3, 0), yaw=180); pose_sit(b, True)
    S.laptop(x=0.1, y=1.0, z=0.76, screen=os.path.join(S.TEX, 'carnile_q.png'), facing='-y')
    cam((-0.9, -1.6, 1.5), (0.1, 0.8, 1.0), 40)
def k07c():  # screen close-up: question + "Sandwiches."
    office(); S.desk(0.2, 0.6, 1.8, 0.8, 0.72); S.laptop(x=0.1, y=1.0, z=0.76, screen=os.path.join(S.TEX, 'carnile_page.png'), glow=1.0, facing='-y')
    cam((0.1, 0.3, 1.0), (0.1, 0.9, 0.93), 36)
def k08a():  # hands blur on keyboard
    classroom(); S.desk(0, 0.4, 1.2, 0.6, 0.72); S.chair(0, -0.2, d=-1); b = person('Brian', P('Brian', {}, mouth='open', eyes='wide'), origin=(0, -0.2, 0), yaw=180); pose_sit(b, True)
    box((0, 0.2, 0.745), (0.42, 0.14, 0.02), mat('kb', '#2b2f3a')); r = random.Random(1)
    for i in range(7): blob((r.uniform(-0.16, 0.16), 0.12 + r.uniform(0, 0.05), 0.79 + r.uniform(0, 0.04)), (0.09, 0.07, 0.05), mat('ghost', '#f1b894', .5), 1)
    cam((0.5, 1.2, 1.3), (0, -0.1, 1.0), 40, roll=-4)
def k08b():  # keyboard on fire, flames reach the ceiling
    classroom(); S.desk(0, 0.4, 1.2, 0.6, 0.72); S.chair(0, -0.2, d=-1); b = person('Brian', P('Brian', {}, mouth='wide', eyes='wide'), origin=(0, -0.2, 0), yaw=180); pose_sit(b, True)
    box((0, 0.2, 0.745), (0.42, 0.14, 0.02), mat('kb', '#2b2f3a')); flame(0, 0.2, 0.76, 1.5, 3); flame(0.15, 0.25, 0.76, 1.1, 4); cam((1.9, 1.1, 1.45), (0, 0.1, 1.3), 34)
def k08c():  # five pages shoot out of a printer
    classroom(); box((0, 0.3, 0.9), (0.55, 0.45, 0.4), mat('printer', '#d9dde3')); box((0, 0.3, 0.72), (0.58, 0.48, 0.05), mat('printer2', '#aab0b9')); S.desk(0, 0.3, 1.0, 0.6, 0.72)
    for i in range(5): box((-0.1 + i*0.12, -0.45 - i*0.12, 1.0 + i*0.08), (0.22, 0.004, 0.3), mat('pg', '#ffffff', .6), rot=(-20 + i*8, 0, -15 + i*9))
    cam((1.2, -1.8, 1.3), (0, -0.2, 1.0), 38, roll=3)
def k09a():  # slides the essay across the desk, shockwave
    classroom(); S.desk(0, 0, 2.0, 0.9, 0.72); b = person('Brian', P('Brian', {}, mouth='open'), origin=(-1.3, -0.1, 0), yaw=90); rot(b['sh'][1], -80, 0, 0)
    paper_plane('paper_plain.png', (0.3, 0, 0.75), (0.3, 0.42), rot_=(0, 0, 90)); ring(0.5, 0, 0.8, 0.45, rotx=0); ring(0.55, 0, 0.8, 0.7, rotx=0)
    for i in range(5): box((-0.3 - i*0.15, -0.1 + i*0.05, 0.76), (0.4, 0.01, 0.005), mat('streak', '#ffffff'), rot=(0, 0, 0))
    r = person('Reyes', REYES, origin=(1.5, 0, 0), yaw=-90); cam((0.1, -3.8, 1.5), (0.1, 0, 0.95), 30)
def k09b():  # hair blows straight back, papers fly
    classroom(); r = person('Reyes', P('Reyes', REYES, eyes='wide', mouth='open', skin=SK['pale'], brow_up=0.06), origin=(0.2, 1.4, 0)); 
    for i in range(5): box((0.2 + (i-2)*0.04, 1.58 + i*0.0, 1.78 - i*0.03), (0.06, 0.6, 0.05), mat('hairb', '#2b1d19'), rot=(-8 + i*4, 0, 0))
    flying_papers(0.2, 0.9, 1.4, 22, 1.2); cam((0.4, -0.2, 1.65), (0.2, 1.4, 1.65), 38, roll=3)
def k10a():  # eyes flicking left/right while reading
    classroom(); r = person('Reyes', P('Reyes', REYES, eyes='roll', mouth='flat'), origin=(0.1, 1.2, 0)); rot(r['sh'][1], -90, 0, -15); rot(r['sh'][-1], -90, 0, 15); paper_plane('paper_plain.png', (0.1, 0.95, 1.38), (0.26, 0.36), rot_=(90, 0, 0)); cam((0.1, -0.1, 1.7), (0.1, 1.2, 1.65), 42)
def k10b():  # one huge tear shoots sideways
    classroom(); r = person('Reyes', P('Reyes', REYES, mouth='frown', eyes='wide', brow_rot=-14), origin=(0.1, 1.2, 0)); 
    blob((-0.3, 0.9, 1.58), (0.1, 0.1, 0.18), mat('tear', '#8fd0ff', .1), 2, rot=(0, 0, 70)); [blob((-0.15 - i*0.1, 0.92, 1.6 + i*0.02), (0.05, 0.03, 0.03), mat('tear2', '#8fd0ff', .1), 1) for i in range(4)]; cam((0.2, -0.1, 1.68), (0.1, 1.2, 1.62), 45)
def k10c():  # slams hands on desk and stands up
    classroom(); S.desk(0.1, 0.5, 1.4, 0.7, 0.72); r = person('Reyes', P('Reyes', REYES, mouth='wide', brow_rot=14, brow_up=0.03), origin=(0.1, 1.3, 0)); rot(r['sh'][1], -50, 0, 0); rot(r['sh'][-1], -50, 0, 0); flying_papers(0.1, 0.4, 0.9, 8, 0.7)
    ring(0.1, 0.4, 0.8, 0.5, rotx=0); cam((0.6, -0.9, 1.45), (0.1, 0.9, 1.15), 36)
def k11a():  # 61 slams onto the paper
    classroom(); S.desk(0, 0, 1.6, 0.9, 0.72); paper_plane('grade_61.png', (0, 0, 0.752), (0.46, 0.6), rot_=(0, 0, 3)); ring(0, 0, 0.78, 0.4, rotx=0); ring(0, 0, 0.78, 0.65, rotx=0); cam((0.2, -0.7, 1.5), (0, 0, 0.75), 42)
def k11b():  # joy, confetti, principal claps, janitor sobs
    classroom(); b = person('Brian', P('Brian', {}, mouth='wide', eyes='wide'), origin=(0, 0, 0.12)); rot(b['sh'][-1], 0, 160, 0); rot(b['sh'][1], 0, -160, 0); rot(b['hip'][-1], 0, -20, 0); rot(b['hip'][1], 0, 20, 0)
    p = person('Principal', P('Principal', PRINCIPAL, mouth='smile'), origin=(1.0, 0.5, 0), yaw=-30); rot(p['sh'][-1], -90, 0, 30); rot(p['sh'][1], -90, 0, -30)
    j = person('Janitor', P('Janitor', JANITOR, mouth='frown', brow_rot=-16), origin=(-1.0, 0.5, 0), yaw=30); rot(j['sh'][-1], -150, 0, -10); rot(j['sh'][1], -150, 0, 10)
    cyl((-1.35, 0.3, 0.7), 0.02, 1.4, mat('mopstick', '#b08b5a')); blob((-1.35, 0.3, 0.1), (0.3, 0.3, 0.2), mat('mopyarn', '#d9d9d9'), 1); confetti(0, 0.2, 1.5, 90, 1.8); cam((0.1, -4.4, 1.4), (0, 0.4, 1.2), 30)
KF = dict(k01a=k01a, k01b=k01b, k02a=k02a, k02b=k02b, k02c=k02c, k03a=k03a, k03b=k03b, k03c=k03c, k04a=k04a, k04b=k04b, k04c=k04c, k05a=k05a, k05b=k05b, k05c=k05c,
          k06a=k06a, k06b=k06b, k06c=k06c, k07a=k07a, k07b=k07b, k07c=k07c, k08a=k08a, k08b=k08b, k08c=k08c, k09a=k09a, k09b=k09b, k10a=k10a, k10b=k10b, k10c=k10c, k11a=k11a, k11b=k11b)
if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--')+1:]; names = list(KF) if a[0] == 'all' else a[0].split(','); out = a[1]; scale = float(a[2]) if len(a) > 2 else 1.0; os.makedirs(out, exist_ok=True)
    for n in names:
        KF[n](); setup_render(int(1080*scale), int(1920*scale), 32 if scale >= 0.7 else 16)
        bpy.context.scene.render.filepath = f'{out}/{n}.png'; bpy.ops.render.render(write_still=True)
