"""[AI-assisted] Shared Blender code for senior.core01 Video 2 keyframe stills.
Works with `blender -b -P src/shot_XX.py -- --out out/clean/` AND with the pip `bpy` module (`python src/shot_XX.py --out ...`).
Z is up. Room: desk on the LEFT wall (x=-2), character sits at x~-1.0 facing -X. Deterministic: fixed seeds, no physics."""
import bpy, bmesh, math, os, sys, random
from mathutils import Vector, Matrix, Euler, Quaternion

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TEX = os.path.join(ROOT, "textures")
V = Vector

# ------------------------------------------------------------------ args / scene
def args():
    a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    o = {"out": os.path.join(ROOT, "out", "clean"), "quick": os.environ.get("QUICK") == "1", "samples": None}
    i = 0
    while i < len(a):
        if a[i] == "--out": o["out"] = a[i + 1]; i += 1
        elif a[i] == "--quick": o["quick"] = True
        elif a[i] == "--samples": o["samples"] = int(a[i + 1]); i += 1
        i += 1
    return o

def hexc(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = lambda v: v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    return (lin(c[0]), lin(c[1]), lin(c[2]), 1)

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    random.seed(11)
    _mats.clear()

_mats = {}
def mat(color, rough=0.82, name=None):
    key = (color, rough)
    if key in _mats: return _mats[key]
    m = bpy.data.materials.new(name or "m_" + color.lstrip("#")); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = hexc(color); b.inputs["Roughness"].default_value = rough
    for k in ("Specular IOR Level", "Specular"):
        if k in b.inputs: b.inputs[k].default_value = 0.15
    _mats[key] = m; return m

def emit_image(path, strength=1.2, name="screen"):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    for n in list(nt.nodes): nt.nodes.remove(n)
    out = nt.nodes.new("ShaderNodeOutputMaterial"); em = nt.nodes.new("ShaderNodeEmission"); tx = nt.nodes.new("ShaderNodeTexImage")
    img = bpy.data.images.load(path); img.colorspace_settings.name = "sRGB"; tx.image = img; tx.interpolation = "Cubic"
    em.inputs["Strength"].default_value = strength
    nt.links.new(tx.outputs["Color"], em.inputs["Color"]); nt.links.new(em.outputs["Emission"], out.inputs["Surface"]); return m

def emit_color(color, strength=1.0):
    m = bpy.data.materials.new("em"); m.use_nodes = True; nt = m.node_tree
    for n in list(nt.nodes): nt.nodes.remove(n)
    out = nt.nodes.new("ShaderNodeOutputMaterial"); em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = hexc(color); em.inputs["Strength"].default_value = strength
    nt.links.new(em.outputs["Emission"], out.inputs["Surface"]); return m

# ------------------------------------------------------------------ primitives (bmesh, no ops)
def _obj(name, bm, m, loc, rot, parent=None, bevel=0.0, smooth=False):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = smooth
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.rotation_mode = "QUATERNION"
    o.rotation_quaternion = rot if isinstance(rot, Quaternion) else Euler(rot).to_quaternion()
    if m: o.data.materials.append(m)
    if parent is not None: o.parent = parent
    if bevel > 0:
        md = o.modifiers.new("bev", "BEVEL"); md.width = bevel; md.segments = 2; md.limit_method = "ANGLE"; md.angle_limit = math.radians(30)
    return o

def box(name, loc, size, m, rot=(0, 0, 0), bevel=0.01, parent=None, jitter=0.0, seed=0):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    rng = random.Random(seed)
    for v in bm.verts:
        v.co.x *= size[0]; v.co.y *= size[1]; v.co.z *= size[2]
        if jitter: v.co += V((rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(-1, 1))) * jitter
    return _obj(name, bm, m, loc, rot, parent, bevel)

def rbox(name, loc, size, m, rot=(0, 0, 0), parent=None, rnd=0.55, cuts=2, jitter=0.0, seed=0):
    """Low-poly rounded block (cube subdivided, pushed toward a sphere, FLAT shaded) = the faceted student.core look."""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=cuts, use_grid_fill=True)
    rng = random.Random(seed)
    for v in bm.verts:
        c = v.co.copy(); sp = c.normalized() * 0.5 * (1.0 if c.length > 0 else 0)
        v.co = c.lerp(sp, rnd)
        v.co.x *= size[0]; v.co.y *= size[1]; v.co.z *= size[2]
        if jitter: v.co += V((rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(-1, 1))) * jitter
    return _obj(name, bm, m, loc, rot, parent, 0.0, smooth=False)

def cyl(name, loc, r, h, m, rot=(0, 0, 0), seg=16, bevel=0.005, parent=None):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r, depth=h)
    return _obj(name, bm, m, loc, rot, parent, bevel, smooth=seg >= 16)

def sphere(name, loc, r, m, parent=None, scale=(1, 1, 1)):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=10, radius=r)
    for v in bm.verts: v.co.x *= scale[0]; v.co.y *= scale[1]; v.co.z *= scale[2]
    return _obj(name, bm, m, loc, (0, 0, 0), parent, 0, smooth=True)

def plane(name, loc, w, h, m, rot=(0, 0, 0), parent=None):
    """Plane in local XZ facing -Y with rot=(0,0,0)... we build it facing +Z and rotate by the caller (see facing())."""
    bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=0.5)
    for v in bm.verts: v.co.x *= w; v.co.y *= h
    bm.faces.ensure_lookup_table()
    uv = bm.loops.layers.uv.new("UVMap")
    for f in bm.faces:
        for l in f.loops: l[uv].uv = (l.vert.co.x / w + 0.5, l.vert.co.y / h + 0.5)
    return _obj(name, bm, m, loc, rot, parent, 0)

def look_quat(normal, up=V((0, 0, 1))):
    """Quaternion that turns a +Z-facing plane so its normal = `normal`, with plane +Y as close to `up` as possible."""
    n = V(normal).normalized()
    return n.to_track_quat("Z", "Y") if abs(n.dot(up)) > 0.99 else _tq(n, up)

def _tq(n, up):
    z = n; x = up.cross(z).normalized(); y = z.cross(x).normalized()
    return Matrix(((x.x, y.x, z.x), (x.y, y.y, z.y), (x.z, y.z, z.z))).to_quaternion()

def limb(name, p0, p1, thick, m, parent=None, bevel=0.012, depth=None):
    d = V(p1) - V(p0); L = d.length
    q = look_quat(d, V((0, 0, 1)) if abs(d.normalized().z) < 0.95 else V((0, 1, 0)))
    return rbox(name, (V(p0) + V(p1)) / 2, (thick, depth or thick, L), m, q, parent, 0.5, 1)

def curve_tube(name, pts, r, m, parent=None, loc=(0, 0, 0)):
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = r; cu.bevel_resolution = 1; cu.resolution_u = 6
    sp = cu.splines.new("POLY"); sp.points.add(len(pts) - 1)
    for i, p in enumerate(pts): sp.points[i].co = (p[0], p[1], p[2], 1)
    o = bpy.data.objects.new(name, cu); bpy.context.scene.collection.objects.link(o); o.location = loc
    o.data.materials.append(m)
    if parent is not None: o.parent = parent
    return o

# ------------------------------------------------------------------ person
SKIN = "#d8a07c"; GRAY = "#8d919b"; MUSTARD = "#e0a73a"

def ik2(S, H, l1, l2, pole):
    S, H = V(S), V(H); d = (H - S); dist = min(d.length, l1 + l2 - 1e-4); u = d.normalized(); H = S + u * dist
    a = (l1 * l1 - l2 * l2 + dist * dist) / (2 * dist); h = math.sqrt(max(l1 * l1 - a * a, 0))
    pp = V(pole) - u * V(pole).dot(u); pp = pp.normalized() if pp.length > 1e-6 else V((0, 0, 1))
    return S + u * a + pp * h, H

def person(name, loc=(0, 0, 0), yaw=0.0, hoodie=GRAY, hair="#34241d", hair_style="messy", headphones="neck",
           head=(0, 0, 0), brows=(0, 0), brow_raise=0.0, mouth="neutral", eyes="dot", lean=0.0,
           lhand=None, rhand=None, lpole=(-0.5, -0.4, -0.7), rpole=(0.5, -0.4, -0.7), seated=True, sweat=False, hair_seed=3):
    """Local frame: pelvis at origin, +Y = forward (face direction), +X = person's right... (root yaw rotates the whole body).
    head = (turn_z, pitch_x, roll_y) radians. Hand targets are in local coords."""
    root = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(root)
    root.location = loc; root.rotation_euler = (0, 0, yaw)
    sk, hd, hv, dk = mat(SKIN, 0.7), mat(hoodie, 0.9), mat(hoodie, 0.9), mat("#1d1b22", 0.5)
    hoodie_dark = mat(_shade(hoodie, 0.82), 0.9)
    lr = Matrix.Rotation(lean, 3, "X"); lq = lr.to_quaternion()
    U = lambda p: lr @ V(p)  # upper-body transform
    P = root
    seat = 0.52
    # legs (seated) --------------------------------------------------------
    jeans = mat("#3b4766", 0.9); shoe = mat("#f0efe9", 0.6)
    for s in (-1, 1):
        hip = V((s * 0.09, 0.0, -0.02)); knee = V((s * 0.10, 0.34, -0.01)); foot = V((s * 0.10, 0.37, -seat + 0.05))
        limb(f"{name}_thigh{s}", hip, knee, 0.13, jeans, P); limb(f"{name}_shin{s}", knee, foot, 0.115, jeans, P)
        box(f"{name}_shoe{s}", foot + V((0, 0.05, -0.02)), (0.12, 0.23, 0.08), shoe, (0, 0, 0), 0.02, P)
    # torso (hoodie) : soft faceted blocks, slouchy shoulders
    rbox(f"{name}_torso", U((0, 0, 0.19)), (0.40, 0.25, 0.42), hd, lq, P, 0.55, 2, 0.004, 3)
    rbox(f"{name}_hem", U((0, 0.0, 0.0)), (0.41, 0.26, 0.10), hoodie_dark, lq, P, 0.5, 1)
    rbox(f"{name}_pocket", U((0, 0.125, 0.10)), (0.24, 0.05, 0.11), hoodie_dark, lq, P, 0.4, 1)
    rbox(f"{name}_hood_back", U((0, -0.10, 0.43)), (0.34, 0.17, 0.17), hv, lq, P, 0.6, 2, 0.006, 5)
    for s in (-1, 1):
        rbox(f"{name}_hood_side{s}", U((s * 0.13, 0.035, 0.405)), (0.12, 0.22, 0.14), hv, lq, P, 0.6, 2, 0.006, 6 + s)
    rbox(f"{name}_hood_front", U((0, 0.11, 0.38)), (0.18, 0.06, 0.06), hoodie_dark, lq, P, 0.5, 1)
    for s in (-1, 1): limb(f"{name}_string{s}", U((s * 0.05, 0.14, 0.355)), U((s * 0.055, 0.15, 0.23)), 0.016, mat("#f2f0ea", 0.8), P)
    # arms
    for s, tgt, pole in ((-1, lhand, lpole), (1, rhand, rpole)):
        S = U((s * 0.24, 0.0, 0.33))
        if tgt is None: tgt = S + V((s * 0.03, 0.05, -0.36))
        E, H = ik2(S, tgt, 0.25, 0.25, pole)
        rbox(f"{name}_shoulder{s}", S, (0.14, 0.15, 0.14), hd, (0, 0, 0), P, 0.65, 1)
        limb(f"{name}_uarm{s}", S, E, 0.115, hd, P); limb(f"{name}_farm{s}", E, H, 0.105, hd, P)
        rbox(f"{name}_cuff{s}", H + (E - H).normalized() * 0.012, (0.11, 0.11, 0.04), hoodie_dark, look_quat(E - H), P, 0.4, 1)
        rbox(f"{name}_hand{s}", H + (H - E).normalized() * 0.055, (0.095, 0.095, 0.10), sk, look_quat(H - E), P, 0.6, 1)
    # head: ONE faceted rounded block (wide jaw), like the reference
    hc = U((0, 0.0, 0.575))
    hroot = bpy.data.objects.new(name + "_head", None); bpy.context.scene.collection.objects.link(hroot); hroot.parent = P
    hroot.location = hc; hroot.rotation_mode = "XYZ"; hroot.rotation_euler = (head[1] + lean, head[2], head[0])
    H_ = hroot
    rbox(f"{name}_skull", (0, 0, 0), (0.31, 0.29, 0.30), sk, (0, 0, 0), H_, 0.55, 3, 0.004, 1)
    for s in (-1, 1): rbox(f"{name}_ear{s}", (s * 0.153, 0.0, -0.01), (0.04, 0.06, 0.075), sk, (0, 0, 0), H_, 0.5, 1)
    # hair: swept-up faceted chunks
    hm = mat(hair, 0.85); rng = random.Random(hair_seed)
    rbox(f"{name}_hair_top", (0, -0.01, 0.115), (0.335, 0.32, 0.12), hm, (0, 0, 0), H_, 0.6, 2, 0.006, 7)
    rbox(f"{name}_hair_back", (0, -0.075, 0.0), (0.33, 0.14, 0.27), hm, (0, 0, 0), H_, 0.6, 2, 0.006, 8)
    for s in (-1, 1): rbox(f"{name}_hair_side{s}", (s * 0.15, -0.03, 0.075), (0.05, 0.21, 0.13), hm, (0, 0, 0), H_, 0.5, 1)
    n = 6 if hair_style == "messy" else 5
    for i in range(n):
        x = -0.125 + 0.25 * i / (n - 1)
        h_ = rng.uniform(0.07, 0.11) if hair_style == "messy" else 0.06
        rbox(f"{name}_fringe{i}", (x, 0.115, 0.125), (0.075, 0.06, h_), hm, (rng.uniform(-0.4, 0.05), 0, rng.uniform(-0.3, 0.3) if hair_style == "messy" else 0), H_, 0.5, 1)
    if hair_style == "messy":
        for i in range(4):
            rbox(f"{name}_spike{i}", (-0.09 + i * 0.06, rng.uniform(-0.03, 0.05), 0.2), (0.085, 0.085, 0.10), hm, (rng.uniform(-.5, .5), rng.uniform(-.4, .4), rng.uniform(-.6, .6)), H_, 0.5, 1)
    # face (front = +Y)
    fy = 0.148
    eye_m = dk
    for s in (-1, 1):
        ex, ez = s * 0.06, 0.012
        if eyes == "dot": sphere(f"{name}_eye{s}", (ex, fy, ez), 0.019, eye_m, H_, (1, 0.5, 1.15))
        elif eyes == "wide":
            sphere(f"{name}_eyew{s}", (ex, fy - 0.002, ez), 0.03, mat("#ffffff", 0.5), H_, (1, 0.4, 1.2)); sphere(f"{name}_eyep{s}", (ex, fy + 0.007, ez), 0.015, eye_m, H_, (1, 0.5, 1.2))
        elif eyes == "closed": curve_tube(f"{name}_eyec{s}", [(ex - 0.025, fy, ez), (ex, fy, ez - 0.012), (ex + 0.025, fy, ez)], 0.005, eye_m, H_)
        elif eyes == "tired": curve_tube(f"{name}_eyet{s}", [(ex - 0.024, fy, ez - 0.004), (ex + 0.024, fy, ez + 0.004 * s)], 0.006, eye_m, H_); sphere(f"{name}_eyet2{s}", (ex, fy, ez - 0.012), 0.012, eye_m, H_, (1, 0.4, 0.7))
        a = brows[0 if s < 0 else 1]  # inner-corner tilt: + = worried (inner end up)
        box(f"{name}_brow{s}", (ex, fy - 0.002, ez + 0.05 + brow_raise), (0.058, 0.012, 0.014), mat(hair, 0.8), (0, 0, -s * a), 0.004, H_)
    mw = {"neutral": (0.035, 0.0), "smile": (0.045, -0.02), "big": (0.06, -0.035), "worry": (0.04, 0.014), "o": (0.016, 0.0), "flat": (0.03, 0.0), "smirk": (0.04, -0.012)}[mouth]
    mz = -0.058
    if mouth == "o": sphere(f"{name}_mouth", (0, fy, mz), 0.019, dk, H_, (1, 0.4, 1.2))
    elif mouth == "big":
        sphere(f"{name}_mouthbig", (0, fy - 0.004, mz + 0.006), 0.05, mat("#5a2630", 0.6), H_, (1, 0.3, 0.55)); box(f"{name}_teeth", (0, fy + 0.003, mz + 0.026), (0.07, 0.006, 0.014), mat("#ffffff", 0.5), (0, 0, 0), 0.002, H_)
    else: curve_tube(f"{name}_mouth", [(-mw[0], fy, mz + mw[1] * -0.2 + (0.004 if mouth == "worry" else 0)), (0, fy, mz + mw[1]), (mw[0], fy, mz + mw[1] * -0.2 + (0.004 if mouth == "worry" else 0))], 0.0055, dk, H_)
    if sweat: sphere(f"{name}_sweat", (0.15, 0.06, 0.07), 0.018, mat("#9fd4f5", 0.3), H_, (0.6, 1, 1.4))
    # headphones --------------------------------------------------------------------------------------
    hp = mat("#4a4656", 0.5); pad = mat("#2c2a35", 0.8)
    if headphones == "on":
        pts = [(0.153 * math.cos(a), 0.0, 0.0 + 0.185 * math.sin(a) * 1.0) for a in [math.pi * i / 14 for i in range(15)]]
        curve_tube(f"{name}_band", [(x, 0.0, z + 0.0) for x, _, z in pts], 0.014, hp, H_)
        for s in (-1, 1): cyl(f"{name}_cup{s}", (s * 0.165, 0.0, -0.005), 0.062, 0.05, hp, (0, math.pi / 2, 0), 20, 0.008, H_)
    elif headphones == "neck":
        for s in (-1, 1): cyl(f"{name}_cupn{s}", U((s * 0.15, 0.09, 0.38)), 0.052, 0.045, hp, (0, math.pi / 2, 0.15 * s), 20, 0.008, P)
        pts = [U((0.15 * math.cos(a), 0.0 - 0.06 * math.sin(a), 0.40 - 0.05 * math.sin(a))) for a in [math.pi * i / 12 for i in range(13)]]
        pts = [U((x, y, z)) for x, y, z in [(-0.15, 0.09, 0.38), (-0.14, 0.13, 0.36), (-0.07, 0.145, 0.34), (0.0, 0.148, 0.335), (0.07, 0.145, 0.34), (0.14, 0.13, 0.36), (0.15, 0.09, 0.38)]]
        curve_tube(f"{name}_neckband", pts, 0.013, hp, P)
    return {"root": root, "head": H_, "S": {1: U((0.235, 0, 0.34)), -1: U((-0.235, 0, 0.34))}, "U": U}

def _shade(h, f):
    h = h.lstrip("#"); c = [int(int(h[i:i + 2], 16) * f) for i in (0, 2, 4)]
    return "#%02x%02x%02x" % tuple(c)

# ------------------------------------------------------------------ props
def laptop(loc, yaw, tex, scale=1.25, lid_deg=104, name="laptop", glow=True):
    """Laptop whose keyboard side faces local +Y... we orient with yaw so that local +Y (user side) points to yaw direction."""
    root = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(root)
    root.location = loc; root.rotation_euler = (0, 0, yaw); root.scale = (scale,) * 3
    alu = mat("#c7cad3", 0.45); key = mat("#33353f", 0.6)
    W, D = 0.33, 0.23
    box(name + "_base", (0, 0, 0.011), (W, D, 0.022), alu, (0, 0, 0), 0.008, root)
    box(name + "_keys", (0, 0.015, 0.0185), (W - 0.04, D - 0.08, 0.004), key, (0, 0, 0), 0.001, root)
    box(name + "_pad", (0, -0.085, 0.0185), (0.11, 0.05, 0.003), mat("#b3b6c0", 0.5), (0, 0, 0), 0.001, root)
    hinge = bpy.data.objects.new(name + "_hinge", None); bpy.context.scene.collection.objects.link(hinge); hinge.parent = root
    hinge.location = (0, -D / 2 + 0.006, 0.018); hinge.rotation_euler = (math.radians(lid_deg - 90), 0, 0)  # lid leans back (-Y), screen faces +Y (user)
    lidw, lidh = W, 0.215
    box(name + "_lid", (0, -0.003, lidh / 2), (lidw, 0.016, lidh), alu, (0, 0, 0), 0.007, hinge)
    box(name + "_bezel", (0, 0.0045, lidh / 2), (lidw - 0.01, 0.006, lidh - 0.01), mat("#17181f", 0.4), (0, 0, 0), 0.002, hinge)
    sm = emit_image(tex, 1.0, name + "_screen")
    sp = plane(name + "_scr", (0, 0.0085, lidh / 2), (lidw - 0.05), (lidh - 0.05), sm, (math.pi / 2, 0, math.pi), hinge)
    return {"root": root, "hinge": hinge, "screen": sp, "W": W * scale, "H": lidh * scale}

def phone(loc, rot, tex, scale=1.4, name="phone"):
    q = rot if isinstance(rot, Quaternion) else Euler(rot).to_quaternion()
    root = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(root)
    root.location = loc; root.rotation_mode = "QUATERNION"; root.rotation_quaternion = q; root.scale = (scale,) * 3
    w, h = 0.072, 0.152
    box(name + "_body", (0, 0, 0), (w + 0.012, h + 0.012, 0.014), mat("#202128", 0.35), (0, 0, 0), 0.008, root)
    sm = emit_image(tex, 1.0, name + "_screen")
    plane(name + "_scr", (0, 0, 0.0072), w * 0.93, h * 0.955, sm, (0, 0, 0), root)   # screen faces +Z of root
    return {"root": root, "w": w * scale, "h": h * scale}

# ------------------------------------------------------------------ room
THEMES = {
    "day":     dict(wall="#aab6e8", wall2="#b9c3ef", floor="#c9b79c", sky=(0.80, 0.88, 1.0), sky_s=0.9, sun="#ffe2b8", sun_p=200, fill=35, fill_col="#d8e0ff", lamp=0, world=(0.28, 0.32, 0.5)),
    "dim":     dict(wall="#8e9bd6", wall2="#9aa6dc", floor="#b2a28a", sky=(0.98, 0.72, 0.5), sky_s=0.8, sun="#ffc48c", sun_p=140, fill=28, fill_col="#c8d2ff", lamp=4, world=(0.2, 0.23, 0.38)),
    "evening": dict(wall="#2d3a6b", wall2="#34437a", floor="#6f6a78", sky=(0.07, 0.09, 0.26), sky_s=1.0, sun="#7c8fe8", sun_p=25, fill=20, fill_col="#7f90e0", lamp=30, world=(0.04, 0.05, 0.12)),
}

def room(theme="dim", clock=None, blinds=0.6, friend=False):
    T = THEMES[theme]
    wm, wm2, fl = mat(T["wall"], 0.95), mat(T["wall2"], 0.95), mat(T["floor"], 0.9)
    X0, X1, Y0, Y1, H = -2.0, 2.2, -2.5, 2.4, 2.6
    box("floor", ((X0 + X1) / 2, (Y0 + Y1) / 2, -0.05), (X1 - X0 + .2, Y1 - Y0 + .2, 0.1), fl, bevel=0)
    box("ceiling", ((X0 + X1) / 2, (Y0 + Y1) / 2, H + 0.05), (X1 - X0 + .2, Y1 - Y0 + .2, 0.1), mat("#e8e8f0", 0.95), bevel=0)
    box("wall_back", ((X0 + X1) / 2, Y1 + 0.05, H / 2), (X1 - X0 + .2, 0.1, H), wm2, bevel=0)
    box("wall_front", ((X0 + X1) / 2, Y0 - 0.05, H / 2), (X1 - X0 + .2, 0.1, H), wm, bevel=0)
    box("wall_right", (X1 + 0.05, (Y0 + Y1) / 2, H / 2), (0.1, Y1 - Y0 + .2, H), wm, bevel=0)
    # left wall with window opening (y -0.45..0.85, z 1.25..2.25)
    wy0, wy1, wz0, wz1 = -0.5, 0.9, 1.2, 2.25
    xl = X0 - 0.05
    box("wl_below", (xl, (Y0 + Y1) / 2, wz0 / 2), (0.1, Y1 - Y0 + .2, wz0), wm, bevel=0)
    box("wl_above", (xl, (Y0 + Y1) / 2, (wz1 + H) / 2), (0.1, Y1 - Y0 + .2, H - wz1), wm, bevel=0)
    box("wl_a", (xl, (Y0 + wy0) / 2 - 0.05, (wz0 + wz1) / 2), (0.1, wy0 - Y0 + .1, wz1 - wz0), wm, bevel=0)
    box("wl_b", (xl, (wy1 + Y1) / 2 + 0.05, (wz0 + wz1) / 2), (0.1, Y1 - wy1 + .1, wz1 - wz0), wm, bevel=0)
    # window: frame, sky, blinds
    fm = mat("#f1eee6", 0.7)
    cy, cz = (wy0 + wy1) / 2, (wz0 + wz1) / 2
    for n, (l, s) in {"t": ((X0 + 0.02, cy, wz1), (0.07, wy1 - wy0 + .08, 0.05)), "b": ((X0 + 0.04, cy, wz0), (0.14, wy1 - wy0 + .08, 0.05)),
                      "l": ((X0 + 0.02, wy0, cz), (0.07, 0.05, wz1 - wz0)), "r": ((X0 + 0.02, wy1, cz), (0.07, 0.05, wz1 - wz0)), "m": ((X0 + 0.02, cy, cz), (0.05, 0.03, wz1 - wz0))}.items():
        box("win_" + n, l, s, fm, bevel=0.005)
    sky = emit_color("#000000"); sky.node_tree.nodes["Emission"].inputs["Color"].default_value = (*T["sky"], 1); sky.node_tree.nodes["Emission"].inputs["Strength"].default_value = T["sky_s"]
    plane("sky", (X0 - 0.4, cy, cz), (wy1 - wy0) * 2.2, (wz1 - wz0) * 2.2, sky, look_quat((1, 0, 0)))
    bl = mat("#e9e6f5" if theme != "evening" else "#6f7bb0", 0.7)
    n = int(14 * blinds)
    for i in range(n):
        box(f"blind{i}", (X0 + 0.07, cy, wz1 - 0.06 - i * 0.062), (0.012, wy1 - wy0 - 0.02, 0.042), bl, (0.22, 0, 0), 0.003)
    # sun/sky light through window
    L = bpy.data.lights.new("window_light", "AREA"); L.shape = "RECTANGLE"; L.size = wy1 - wy0; L.size_y = wz1 - wz0
    L.color = hexc(T["sun"])[:3]; L.energy = T["sun_p"]; lo = bpy.data.objects.new("window_light", L); bpy.context.scene.collection.objects.link(lo)
    lo.location = (X0 - 0.3, cy, cz)
    _point(lo, V((0.5, cy, 1.0)))
    # ceiling fill
    F = bpy.data.lights.new("fill", "AREA"); F.shape = "RECTANGLE"; F.size = 3.5; F.size_y = 3.5; F.energy = T["fill"]; F.color = hexc(T["fill_col"])[:3]
    fo = bpy.data.objects.new("fill", F); bpy.context.scene.collection.objects.link(fo); fo.location = (0, 0, H - 0.05); fo.rotation_euler = (math.pi, 0, 0)
    # desk in FRONT of the character (he sits behind it, facing +X = camera side), window wall behind him
    wood = mat("#c89b6d", 0.7); wood2 = mat("#a87c52", 0.75)
    box("desk_top", (-0.65, 0.0, 0.735), (0.78, 2.1, 0.045), wood, bevel=0.012)
    for sy in (-1.0, 1.0): box(f"desk_leg_{sy}", (-0.32, sy, 0.36), (0.05, 0.05, 0.72), wood2, bevel=0.01)
    box("desk_drawers", (-0.9, 0.78, 0.36), (0.5, 0.45, 0.7), wood2, bevel=0.012)
    ch = mat("#6a7fbf" if theme != "evening" else "#53639c", 0.85)
    box("chair_seat", (-1.45, 0.15, 0.43), (0.46, 0.46, 0.07), ch, bevel=0.02)
    box("chair_back", (-1.72, 0.15, 0.72), (0.05, 0.44, 0.5), ch, bevel=0.02)
    cyl("chair_post", (-1.45, 0.15, 0.2), 0.03, 0.4, mat("#3a3c46", 0.5), seg=12)
    for k in range(5):
        a_ = k * 2 * math.pi / 5; limb(f"chair_leg{k}", (-1.45, 0.15, 0.05), (-1.45 + 0.26 * math.cos(a_), 0.15 + 0.26 * math.sin(a_), 0.03), 0.04, mat("#3a3c46", 0.5))
    # bed (back-right), rug, shelf, poster, clock, lamp, mug, books, plant
    bm_, bd = mat("#e9e4f6" if theme != "evening" else "#6d78b4", 0.95), mat("#8a73b8" if theme != "evening" else "#51467f", 0.9)
    box("bed_frame", (-0.85, 1.65, 0.18), (1.7, 1.5, 0.36), wood2, bevel=0.02)
    box("bed_mattress", (-0.85, 1.65, 0.43), (1.62, 1.42, 0.16), bm_, bevel=0.05)
    box("bed_blanket", (-0.7, 1.65, 0.52), (1.3, 1.4, 0.07), bd, bevel=0.035, jitter=0.006, seed=4)
    box("bed_pillow", (-1.55, 1.65, 0.57), (0.28, 0.6, 0.12), mat("#f3f1fa", 0.95), bevel=0.05)
    rug = mat("#8da0d8" if theme != "evening" else "#3d4b86", 0.95)
    box("rug", (-0.3, 0.1, 0.008), (2.4, 1.8, 0.016), rug, bevel=0.005)
    sh = mat("#b88b5e", 0.8)
    for z in (1.25, 1.75): box(f"shelf{z}", (-0.7, Y1 - 0.12, z), (1.2, 0.22, 0.04), sh, bevel=0.01)
    for i, c in enumerate(["#e57e6d", "#e0b85a", "#68b5a6", "#7e8ce0", "#d7d3ea", "#e08fb4", "#6d9fe0"]):
        box(f"book{i}", (-1.2 + i * 0.075, Y1 - 0.12, 1.25 + 0.14), (0.05, 0.14, 0.22 + (i % 3) * 0.03), mat(c, 0.8), bevel=0.006)
    for i, c in enumerate(["#9bc3e0", "#e8b96a", "#b99be0"]):
        box(f"book2_{i}", (-0.5 + i * 0.07, Y1 - 0.12, 1.75 + 0.12), (0.05, 0.14, 0.2 + (i % 2) * 0.04), mat(c, 0.8), bevel=0.006)
    pm = emit_image(os.path.join(TEX, "poster.png"), 0.55, "poster")
    box("poster_frame", (0.55, Y1 - 0.025, 1.7), (0.52, 0.03, 0.72), mat("#f1eee6", 0.7), bevel=0.006)
    plane("poster", (0.55, Y1 - 0.045, 1.7), 0.46, 0.66, pm, look_quat((0, -1, 0)))
    # cork board on front wall? (behind camera in some shots) + door
    box("door", (0.6, Y0 + 0.02, 1.05), (0.95, 0.05, 2.1), mat("#d7c3a4", 0.8), bevel=0.01)
    cyl("door_knob", (0.25, Y0 + 0.07, 1.0), 0.03, 0.04, mat("#e6c35a", 0.4), (math.pi / 2, 0, 0), 12)
    # clock on back wall
    if clock:
        cm = emit_image(os.path.join(TEX, clock), 0.5, "clock")
        cyl("clock_rim", (1.5, Y1 - 0.025, 1.85), 0.265, 0.03, mat("#40384a", 0.6), (math.pi / 2, 0, 0), 24)
        plane("clock", (1.5, Y1 - 0.045, 1.85), 0.5, 0.5, cm, look_quat((0, -1, 0)))
    # lamp (desk, warm)
    lm = mat("#f2d79a", 0.6)
    box("lamp_base", (-0.85, 0.95, 0.77), (0.14, 0.14, 0.03), mat("#4b4458", 0.5), bevel=0.008)
    limb("lamp_arm", (-0.85, 0.95, 0.78), (-0.78, 0.9, 1.1), 0.025, mat("#4b4458", 0.5), bevel=0.005)
    limb("lamp_arm2", (-0.78, 0.9, 1.1), (-0.65, 0.8, 1.12), 0.025, mat("#4b4458", 0.5), bevel=0.005)
    shade = cyl("lamp_shade", (-0.6, 0.78, 1.07), 0.09, 0.1, lm, (0.3, 0.0, 0), 14); shade.scale = (1, 1, 1)
    bulb = emit_color("#ffe2a8", 6.0 if T["lamp"] > 20 else 2.0)
    sphere("lamp_bulb", (-0.6, 0.78, 1.02), 0.04, bulb)
    if T["lamp"]:
        P = bpy.data.lights.new("lamp", "POINT"); P.energy = T["lamp"]; P.color = hexc("#ffcf8a")[:3]; P.shadow_soft_size = 0.05
        po = bpy.data.objects.new("lamp", P); bpy.context.scene.collection.objects.link(po); po.location = (-0.6, 0.75, 0.98)
    # desk clutter: mug, notebook, books, plant
    box("mug", (-0.55, 0.55, 0.79), (0.08, 0.08, 0.09), mat("#f2efe6", 0.5), bevel=0.01); box("mug_in", (-0.55, 0.55, 0.836), (0.065, 0.065, 0.004), mat("#5b3d2a", 0.5), bevel=0)
    box("notebook", (-0.5, -0.75, 0.765), (0.2, 0.26, 0.02), mat("#e57e6d", 0.8), (0, 0, 0.2), 0.006)
    for i, c in enumerate(["#7e8ce0", "#e8b96a"]): box(f"deskbook{i}", (-0.85, -0.7, 0.775 + i * 0.03), (0.22, 0.3, 0.03), mat(c, 0.8), (0, 0, 0.1 * i), 0.006)
    cyl("pot", (1.95, -0.6, 0.18), 0.16, 0.36, mat("#d9806a", 0.8), seg=14); 
    for i in range(6): limb(f"leaf{i}", (1.95, -0.6, 0.36), (1.95 + 0.22 * math.cos(i), -0.6 + 0.22 * math.sin(i), 0.75 + 0.12 * (i % 3)), 0.08, mat("#6fae7e", 0.8), bevel=0.02)
    # string lights on back wall
    for i in range(10):
        x = -1.9 + i * 0.28; z = 2.3 - 0.12 * math.sin(i * 0.65 + 1)
        sphere(f"bulbs{i}", (x, Y1 - 0.05, z), 0.022, emit_color("#ffe6a8", 5.0 if theme == "evening" else 2.0))
    return {"bounds": (X0, X1, Y0, Y1, H), "theme": T}

def _point(obj, target):
    d = V(target) - obj.location
    obj.rotation_mode = "QUATERNION"; obj.rotation_quaternion = d.to_track_quat("-Z", "Y")

# ------------------------------------------------------------------ world, camera, render
def world(color=(0.1, 0.1, 0.2), strength=0.5):
    w = bpy.data.worlds.new("w"); w.use_nodes = True; bg = w.node_tree.nodes["Background"]
    bg.inputs["Color"].default_value = (*color, 1); bg.inputs["Strength"].default_value = strength; bpy.context.scene.world = w

def add_glow(loc, target, color="#9fc2ff", power=40, size=0.35):
    A = bpy.data.lights.new("glow", "AREA"); A.shape = "RECTANGLE"; A.size = size; A.size_y = size * 0.65; A.energy = power; A.color = hexc(color)[:3]
    o = bpy.data.objects.new("glow", A); bpy.context.scene.collection.objects.link(o); o.location = loc; _point(o, V(target)); return o

def spot_fill(loc, target, power=60, color="#ffffff", size=1.0):
    A = bpy.data.lights.new("kick", "AREA"); A.size = size; A.energy = power; A.color = hexc(color)[:3]
    o = bpy.data.objects.new("kick", A); bpy.context.scene.collection.objects.link(o); o.location = loc; _point(o, V(target)); return o

def camera(loc, target, lens=35, shift_y=0.0, shift_x=0.0, roll=0.0, dof_target=None, fstop=0):
    c = bpy.data.cameras.new("cam"); c.lens = lens; c.sensor_fit = "VERTICAL"; c.sensor_width = 36; c.sensor_height = 36
    c.shift_y = shift_y; c.shift_x = shift_x; c.clip_start = 0.02; c.clip_end = 60
    o = bpy.data.objects.new("cam", c); bpy.context.scene.collection.objects.link(o); o.location = loc
    d = V(target) - V(loc); o.rotation_mode = "QUATERNION"; q = d.to_track_quat("-Z", "Y")
    q = q @ Quaternion((0, 0, 1), roll); o.rotation_quaternion = q
    if fstop:
        c.dof.use_dof = True; c.dof.aperture_fstop = fstop; c.dof.focus_distance = (V(dof_target) - V(loc)).length if dof_target is not None else d.length
    bpy.context.scene.camera = o; return o

def render(name, out, quick=False, samples=None):
    sc = bpy.context.scene
    sc.render.resolution_x, sc.render.resolution_y = 1080, 1920; sc.render.resolution_percentage = int(os.environ.get("QPCT", "50")) if quick else 100
    sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGB"; sc.render.film_transparent = False
    sc.view_settings.view_transform = "Standard"; sc.view_settings.look = "None"; sc.view_settings.exposure = -0.25
    sc.render.engine = "CYCLES"; cy = sc.cycles; cy.device = "CPU"
    cy.samples = samples or (12 if quick else 56); cy.use_denoising = True; cy.denoiser = "OPENIMAGEDENOISE"
    cy.max_bounces = 5; cy.diffuse_bounces = 4; cy.glossy_bounces = 2; cy.transmission_bounces = 2; cy.sample_clamp_indirect = 8.0
    cy.seed = 7; cy.use_adaptive_sampling = True; sc.render.filter_size = 1.2
    try: sc.render.threads_mode = "AUTO"
    except Exception: pass
    os.makedirs(out, exist_ok=True); path = os.path.join(out, name + ".png"); sc.render.filepath = path
    bpy.ops.render.render(write_still=True); print("RENDERED", path)
    return path

def hands_on_keys(lap, side=0.0):
    return None


def tolocal(loc, yaw, wp):
    """world point -> person-local coords (root at loc, yaw about Z)."""
    return Matrix.Rotation(-yaw, 3, "Z") @ (V(wp) - V(loc))

def screen_cam(lap, dist=0.8, lens=40, up=0.12, side=0.0, tilt=0.0, **kw):
    """Camera on the laptop-screen normal, `dist` m away, looking at screen centre (portrait frame, 16:10 screen fills width)."""
    bpy.context.view_layer.update(); m = lap["screen"].matrix_world; c = m.translation.copy(); n = (m.to_3x3() @ V((0, 0, 1))).normalized()
    right = n.cross(V((0, 0, 1))).normalized()
    loc = c + n * dist + V((0, 0, up)) + right * side
    return camera(loc, c - V((0, 0, tilt)), lens, **kw)
