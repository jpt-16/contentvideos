"""Danny: original blocky toy figure. Same proportions/colours in every shot. Rig = hierarchy of blocks with pivot empties.
Rotation convention (Blender X rotation, character faces -Y toward camera):
  arm/leg hanging down: +x swings it BACK (+Y), -x swings it FORWARD (-Y, towards camera)
  torso/head top: +x leans FORWARD (towards camera), -x leans BACK."""
import math, random, bpy, bmesh
from . import core as C, easing as E

SKIN, HAIR, HOODIE, DRAW = '#d9b3a0', '#3a3736', '#8f8c8e', '#bdbab8'
JEANS, SHOE, DARK, BAGS, MOUTH = '#4b5667', '#e9e7e3', '#2b2a2e', '#c39b8a', '#8a4f48'
PHONE = '#4a4750'

def facet(name, radii, loc, material, parent, keep=None, sub=2, rot=(0, 0, 0)):
    """flat-shaded low-poly ellipsoid (icosphere); keep(x,y,z) -> bool filters verts (open shell)."""
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1.0)
    for v in bm.verts:
        v.co.x *= radii[0]; v.co.y *= radii[1]; v.co.z *= radii[2]
    if keep:
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if not keep(*v.co)], context='VERTS')
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for pl in me.polygons: pl.use_smooth = False
    o = bpy.data.objects.new(name, me); o.location = loc
    o.rotation_euler = tuple(math.radians(a) for a in rot); o.data.materials.append(material)
    return C._link(o, parent)

PRESETS = {   # joint rotations in degrees (x,y,z); all joints listed so every key is complete
    'stand': dict(torso=(0,0,0), neck=(0,0,0), shL=(0,0,4), elL=(0,0,0), shR=(0,0,-4), elR=(0,0,0), hipL=(0,0,0), knL=(0,0,0), hipR=(0,0,0), knR=(0,0,0)),
    'sit':   dict(torso=(0,0,0), neck=(0,0,0), shL=(-8,0,4), elL=(-20,0,0), shR=(-8,0,-4), elR=(-20,0,0), hipL=(-90,0,0), knL=(90,0,0), hipR=(-90,0,0), knR=(90,0,0)),
    'sprawl':dict(torso=(-50,0,0), neck=(22,0,0), shL=(-10,0,6), elL=(-35,0,0), shR=(-165,0,-6), elR=(-8,0,0), hipL=(-78,0,3), knL=(70,0,0), hipR=(-70,0,-3), knR=(60,0,0)),
}

class Danny:
    def __init__(self, loc=(0, 0, 0), yaw=0):
        m = lambda n, h, r=0.6: C.mat(n, h, r)
        skin, hair, hood, draw = m('skin', SKIN, .7), m('hair', HAIR, .8), m('hoodie', HOODIE, .75), m('drawstring', DRAW, .6)
        jeans, shoe, dark = m('jeans', JEANS, .7), m('shoe', SHOE, .5), m('dark', DARK, .4)
        bags, mouthm = m('bags', BAGS, .8), m('mouth', MOUTH, .6)
        self.root = C.empty('Danny', loc, rot=(0, 0, yaw))
        self.p = {}
        r = self.root
        C.box('pelvis', (0.5, 0.3, 0.2), (0, 0, -0.02), jeans, 0.04, r)
        self.p['torso'] = t = C.empty('torso', (0, 0, 0), r)
        self.torso_mesh = C.box('chest', (0.56, 0.32, 0.62), (0, 0, 0.31), hood, 0.06, t, seg=3)
        C.box('hoodie_band', (0.58, 0.34, 0.08), (0, 0, 0.02), hood, 0.03, t)
        C.box('hood', (0.42, 0.2, 0.14), (0, 0.19, 0.64), hood, 0.05, t, seg=3)
        for sx in (-1, 1):                                     # drawstrings
            C.box('string', (0.025, 0.02, 0.2), (sx * 0.07, -0.168, 0.5), draw, 0.008, t)
            C.box('stringtip', (0.04, 0.03, 0.04), (sx * 0.07, -0.17, 0.39), draw, 0.01, t)
        C.box('pocket', (0.34, 0.02, 0.16), (0, -0.165, 0.16), hood, 0.01, t)
        self.p['neck'] = n = C.empty('neck', (0, 0, 0.62), t)
        facet('head', (0.255, 0.235, 0.27), (0, 0, 0.27), skin, n)
        facet('jaw', (0.2, 0.2, 0.17), (0, -0.01, 0.16), skin, n)
        # hair: faceted cap, open at the face; fringe sweeps over the forehead
        facet('hair', (0.285, 0.265, 0.285), (0, 0.015, 0.31), hair, n,
              keep=lambda x, y, z: (y > 0.0 and z > -0.2) or (y <= 0.0 and z > 0.19 + 0.04 * (x < 0)) or (abs(x) > 0.2 and z > -0.02))
        facet('fringe', (0.1, 0.05, 0.05), (-0.07, -0.225, 0.47), hair, n, sub=1, rot=(0, 0, -14))
        facet('tuft', (0.07, 0.06, 0.06), (0.12, -0.06, 0.585), hair, n, sub=1, rot=(0, 20, 20))
        for sx in (-1, 1):
            facet('ear', (0.035, 0.05, 0.065), (sx * 0.255, 0.01, 0.255), skin, n, sub=1)
        mk_eye = lambda sx: facet('eye', (0.03, 0.012, 0.04), (sx * 0.105, -0.232, 0.30), dark, n, sub=1)
        self.eyes = [mk_eye(sx) for sx in (-1, 1)]
        self.lids = []
        for sx in (-1, 1):
            C.box('bag', (0.09, 0.006, 0.02), (sx * 0.105, -0.228, 0.245), bags, 0.004, n)
        self.brow_objs = [C.box('brow', (0.1, 0.02, 0.014), (sx * 0.12, -0.235, 0.385), hair, 0.008, n, rot=(0, sx * 6, 0)) for sx in (-1, 1)]
        facet('nose', (0.035, 0.05, 0.06), (0, -0.235, 0.235), C.mat('nose', '#c9998a', .7), n, sub=1, rot=(-18, 0, 0))
        self.mouth = C.box('mouth', (0.12, 0.012, 0.03), (0, -0.228, 0.15), mouthm, 0.006, n)
        # headphones resting round the neck
        ph = C.mat('phones', PHONE, .5)
        bpy.ops.mesh.primitive_torus_add(major_radius=0.2, minor_radius=0.028, major_segments=10, minor_segments=5, location=(0, 0, 0.6))
        tor = bpy.context.object
        for c in tor.users_collection: c.objects.unlink(c) if False else None
        for c in list(tor.users_collection): c.objects.unlink(tor)
        tor.name = 'phones_band'; tor.scale = (1.0, 0.85, 1.0); tor.data.materials.append(ph)
        for pl in tor.data.polygons: pl.use_smooth = False
        C._link(tor, t)
        for sx in (-1, 1):
            facet('cup', (0.05, 0.07, 0.08), (sx * 0.185, -0.12, 0.54), ph, t, sub=1)
        for sx, name in ((-1, 'L'), (1, 'R')):
            sh = C.empty('sh' + name, (sx * 0.36, 0, 0.52), t)
            self.p['sh' + name] = sh
            C.box('uarm', (0.16, 0.16, 0.3), (0, 0, -0.13), hood, 0.04, sh, seg=3)
            el = C.empty('el' + name, (0, 0, -0.28), sh)
            self.p['el' + name] = el
            C.box('farm', (0.14, 0.14, 0.26), (0, 0, -0.12), hood, 0.04, el, seg=3)
            C.box('hand', (0.11, 0.11, 0.11), (0, 0, -0.29), skin, 0.03, el, seg=3)
            C.box('thumb', (0.04, 0.05, 0.075), (0, -0.075, -0.27), skin, 0.015, el, seg=2)
            hp = C.empty('hip' + name, (sx * 0.14, 0, -0.04), r)
            self.p['hip' + name] = hp
            C.box('thigh', (0.21, 0.23, 0.28), (0, 0, -0.13), jeans, 0.04, hp, seg=3)
            kn = C.empty('kn' + name, (0, 0, -0.27), hp)
            self.p['kn' + name] = kn
            C.box('shin', (0.19, 0.19, 0.25), (0, 0, -0.12), jeans, 0.04, kn, seg=3)
            C.box('shoe', (0.21, 0.3, 0.1), (0, -0.05, -0.28), shoe, 0.04, kn, seg=3)
        self.hand_R = self.p['elR']
        self.p['root'] = self.root

    # ---- posing: every key sets ALL joints (preset + overrides) so nothing is left stale
    def pose(self, frame, preset='stand', **over):
        d = dict(PRESETS[preset]); d.update(over)
        for j, rot in d.items():
            E.key_rot(self.p[j], frame, rot)

    def move(self, frame, loc=None, yaw=None):
        if loc is not None:
            E.key(self.root, 'location', frame, loc)
        if yaw is not None:
            E.key_rot(self.root, frame, (0, 0, yaw))

    # ---- idle: seeded blink every 2-3 s + 1.5% breathing bob
    def idle(self, f0, f1, seed=3, blink=True, eye_open=1.0):
        rnd = random.Random(seed)
        f = f0 + rnd.randint(30, 60)
        while blink and f + 4 < f1:
            for ff, s in ((f, eye_open), (f + 2, 0.1), (f + 4, eye_open)):
                for e in self.eyes:
                    E.key(e, 'scale', ff, (1, 1, s))
            f += rnd.randint(60, 90)
        for e in self.eyes:                       # make sure the eyes are open at the start
            E.key(e, 'scale', f0, (1, 1, eye_open))
        b = f0
        up = False
        while b <= f1:
            E.key(self.torso_mesh, 'scale', b, (1, 1, 1.015 if up else 1.0))
            up = not up
            b += 24

    # ---- talk: mouth only moves while one of Danny's lines plays. intervals = [(frame_start, frame_end)]
    def talk(self, intervals, lo=0.18, hi=1.0):
        E.key(self.mouth, 'scale', 1, (1, 1, lo))
        for a, b in intervals:
            E.key(self.mouth, 'scale', max(1, a - 1), (1, 1, lo))
            f, openm = a, True
            while f < b:                          # 6 Hz open/close cycle = 5 frames
                E.key(self.mouth, 'scale', f, (1, 1.0, hi * (0.55 if int((f - a) / 5) % 3 == 2 else 1.0)))
                E.key(self.mouth, 'scale', f + 3, (1, 1, lo))
                f += 5
            E.key(self.mouth, 'scale', b, (1, 1, lo))
            E.key(self.mouth, 'scale', b + 2, (1, 1, lo))

    def brow_pose(self, frame, raise_z=0.0, tilt=0):
        for b, sx in zip(self.brow_objs, (-1, 1)):
            E.key(b, 'location', frame, (sx * 0.12, -0.235, 0.385 + raise_z))
            E.key_rot(b, frame, (0, sx * 6 + sx * tilt, 0))
