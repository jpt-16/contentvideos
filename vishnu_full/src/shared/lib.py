"""Shared Blender helpers: scene setup, materials, primitives, camera rig, rendering."""
import bpy, math, os, sys, json, random, time, argparse
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from easing import *

SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(SRC)
TEX = os.path.join(ROOT, "textures")

def hexc(h, g=1.0):
    h = h.lstrip("#"); r, gg, b = (int(h[i:i+2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: (c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4) * g
    return (f(r), f(gg), f(b), 1.0)

_mats = {}
def mat(name, col="#cccccc", rough=0.6, emit=0.0, metal=0.0, alpha=1.0, unique=False, ecol=None):
    key = name if not unique else name + str(len(_mats))
    if key in _mats: return _mats[key]
    m = bpy.data.materials.new(key); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = hexc(col); b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal; b.inputs["Alpha"].default_value = alpha
    if emit:
        b.inputs["Emission Color"].default_value = hexc(ecol or col); b.inputs["Emission Strength"].default_value = emit
    _mats[key] = m; return m

def gmat(name, col, rough=0.5):
    """material whose saturation/value can be animated (dishes fading to grey). returns (mat, hue_sat_node)"""
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    hs = nt.nodes.new("ShaderNodeHueSaturation"); hs.inputs["Color"].default_value = hexc(col)
    nt.links.new(hs.outputs["Color"], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = rough
    return m, hs

def img_mat(path, strength=1.0, alpha=False, name=None):
    m = bpy.data.materials.new(name or os.path.basename(path)); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    tex = nt.nodes.new("ShaderNodeTexImage"); tex.image = bpy.data.images.load(path); tex.interpolation = "Linear"
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs["Strength"].default_value = strength
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(tex.outputs["Color"], em.inputs["Color"])
    if alpha:
        tr = nt.nodes.new("ShaderNodeBsdfTransparent"); mix = nt.nodes.new("ShaderNodeMixShader")
        nt.links.new(tex.outputs["Alpha"], mix.inputs[0]); nt.links.new(tr.outputs[0], mix.inputs[1])
        nt.links.new(em.outputs[0], mix.inputs[2]); nt.links.new(mix.outputs[0], out.inputs[0])
    else:
        nt.links.new(em.outputs[0], out.inputs[0])
    return m

def prim(kind, name, loc=(0, 0, 0), scale=(1, 1, 1), rot=(0, 0, 0), m=None, parent=None, bevel=0.0, seg=20, **kw):
    if kind == "sphere": bpy.ops.mesh.primitive_uv_sphere_add(radius=1, segments=seg, ring_count=max(8, seg // 2))
    elif kind == "box": bpy.ops.mesh.primitive_cube_add(size=1)
    elif kind == "cyl": bpy.ops.mesh.primitive_cylinder_add(radius=1, depth=1, vertices=kw.get("verts", seg))
    elif kind == "cone": bpy.ops.mesh.primitive_cone_add(radius1=1, radius2=kw.get("r2", 0), depth=1, vertices=kw.get("verts", seg))
    elif kind == "torus": bpy.ops.mesh.primitive_torus_add(major_radius=1, minor_radius=kw.get("minor", 0.1), major_segments=32, minor_segments=10)
    elif kind == "plane": bpy.ops.mesh.primitive_plane_add(size=1)
    o = bpy.context.active_object; o.name = name
    o.location = loc; o.scale = scale; o.rotation_euler = rot
    if kind in ("sphere", "cyl", "cone", "torus"):
        for p in o.data.polygons: p.use_smooth = True
    if bevel and kind == "box":
        md = o.modifiers.new("bv", "BEVEL"); md.width = bevel; md.segments = 3
    if m: o.data.materials.append(m)
    if parent: o.parent = parent
    return o

def empty(name, loc=(0, 0, 0), rot=(0, 0, 0), parent=None):
    o = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(o)
    o.location = loc; o.rotation_euler = rot
    if parent: o.parent = parent
    return o

def text3d(body, size, loc, m, parent=None, rot=(math.pi / 2, 0, 0), extrude=0.01, align="CENTER", name="text"):
    cu = bpy.data.curves.new(name, "FONT"); cu.body = body; cu.size = size; cu.extrude = extrude
    cu.align_x = align; cu.align_y = "CENTER"
    o = bpy.data.objects.new(name, cu); bpy.context.collection.objects.link(o)
    o.location = loc; o.rotation_euler = rot; o.data.materials.append(m)
    if parent: o.parent = parent
    return o

def imgplane(path, w, h, loc, rot=(math.pi / 2, 0, 0), parent=None, strength=1.0, alpha=False, name=None):
    o = prim("plane", name or os.path.basename(path), loc, (w, h, 1), rot, img_mat(path, strength, alpha), parent)
    return o

# ---------- scene / render ----------
def new_scene(world="#cfd8e8", wstrength=0.9):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    try: bpy.ops.preferences.addon_enable(module="cycles")
    except Exception: pass
    s = bpy.context.scene
    s.render.engine = "CYCLES"
    w = bpy.data.worlds.new("w"); w.use_nodes = True; s.world = w
    bg = w.node_tree.nodes["Background"]; bg.inputs[0].default_value = hexc(world); bg.inputs[1].default_value = wstrength
    s.view_settings.view_transform = "Standard"; s.view_settings.look = "None"
    return s

def set_world(col, strength):
    bg = bpy.context.scene.world.node_tree.nodes["Background"]; bg.inputs[0].default_value = hexc(col); bg.inputs[1].default_value = strength

def light(kind, loc, energy, col="#ffffff", size=1.5, target=None, rot=None, name="light"):
    d = bpy.data.lights.new(name, kind); d.energy = energy; d.color = hexc(col)[:3]
    if kind == "AREA": d.size = size
    if kind == "SUN": d.angle = 0.3
    o = bpy.data.objects.new(name, d); bpy.context.collection.objects.link(o); o.location = loc
    if target:
        v = Vector(target) - Vector(loc); o.rotation_euler = v.to_track_quat("-Z", "Y").to_euler()
    if rot: o.rotation_euler = rot
    return o

class Cam:
    """camera with keyed moves, punch zooms and damped shake. keys: [(t, loc, target, lens)]"""
    def __init__(self, keys, punches=(), shakes=(), fstop=5.6, seed=1):
        self.keys, self.punches, self.shakes, self.seed = keys, punches, shakes, seed
        cd = bpy.data.cameras.new("cam"); cd.sensor_width = 36; cd.sensor_fit = "HORIZONTAL"
        cd.dof.use_dof = True; cd.dof.aperture_fstop = fstop
        self.o = bpy.data.objects.new("cam", cd); bpy.context.collection.objects.link(self.o)
        bpy.context.scene.camera = self.o
    def at(self, t):
        k = self.keys
        loc = keyed(t, [(a, tuple(b)) for a, b, c, d in k]); tgt = keyed(t, [(a, tuple(c)) for a, b, c, d in k])
        lens = keyed(t, [(a, d) for a, b, c, d in k])
        for t0, dur in self.punches:                       # 1.00x -> 1.20x in 6 frames, settle back
            x = t - t0
            if 0 <= x < dur: lens *= 1 + 0.2 * (math.sin(math.pi * min(1, x / dur)) if x < dur else 0) * (1 if x < 0.2 else 0.0) if False else 1 + 0.2 * ease_out(min(1, x / 0.2)) * (1 - ease_io(prog(x, 0.2, dur))) / (1 + 0.2) * 1.2 if False else 1
        for t0, dur in self.punches:
            x = t - t0
            if 0 <= x < dur:
                up = ease_out(prog(x, 0, 0.2)); down = ease_io(prog(x, 0.35, dur))
                lens *= 1 + 0.2 * up * (1 - down)
        rng = random.Random(self.seed)
        off = Vector((0, 0, 0))
        for t0, amp in self.shakes:                         # ~3-4 px, damped over 8 frames (0.27 s)
            x = t - t0
            if 0 <= x < 0.27:
                d = (1 - x / 0.27) ** 2
                off += Vector((math.sin(x * 190 + t0), 0, math.cos(x * 230 + t0 * 2))) * amp * d
        return Vector(loc) + off, Vector(tgt) + off, lens
    def apply(self, t):
        loc, tgt, lens = self.at(t)
        self.o.location = loc
        self.o.rotation_euler = (tgt - loc).to_track_quat("-Z", "Y").to_euler()
        self.o.data.lens = lens
        self.o.data.dof.focus_distance = max(0.3, (tgt - loc).length)

def parse_args():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True); ap.add_argument("--scale", type=float, default=0.5)
    ap.add_argument("--fps", type=int, default=15); ap.add_argument("--samples", type=int, default=12)
    ap.add_argument("--frames", default=""); ap.add_argument("--threads", type=int, default=1)
    ap.add_argument("--test", action="store_true", help="render first, middle and last frame only")
    return ap.parse_args(argv)

def render_shot(shot, build, animate, nframes_fn, args):
    """shot = timeline entry; build() makes the scene; animate(t) poses everything for time t (seconds)."""
    s = bpy.context.scene
    s.render.resolution_x = int(1080 * args.scale); s.render.resolution_y = int(1920 * args.scale)
    s.render.resolution_percentage = 100; s.render.fps = args.fps
    s.cycles.samples = args.samples; s.cycles.use_denoising = True; s.cycles.device = "CPU"
    try: s.cycles.denoiser = "OPENIMAGEDENOISE"
    except Exception: pass
    s.cycles.max_bounces = 3; s.cycles.diffuse_bounces = 2; s.cycles.glossy_bounces = 2
    s.cycles.transmission_bounces = 2; s.cycles.transparent_max_bounces = 6; s.cycles.use_adaptive_sampling = True
    s.cycles.adaptive_threshold = 0.03; s.cycles.seed = 7
    s.render.threads_mode = "FIXED"; s.render.threads = args.threads
    s.render.image_settings.file_format = "PNG"; s.render.image_settings.color_mode = "RGB"
    n = int(round(shot["length"] * args.fps))
    if args.frames:
        a, b = args.frames.split("-"); idx = list(range(int(a), min(int(b), n - 1) + 1))
    elif args.test: idx = [0, n // 2, n - 1]
    else: idx = list(range(n))
    os.makedirs(args.out, exist_ok=True)
    t0 = time.time()
    for k, f in enumerate(idx):
        s.cycles.seed = 7 + f
        fp = os.path.join(args.out, "frame_%04d.png" % f)
        if os.path.exists(fp) and not args.test: continue
        animate(f / args.fps)
        s.render.filepath = fp
        bpy.ops.render.render(write_still=True)
        if k == 0: print("first frame %.1fs" % (time.time() - t0), flush=True)
    print("done %s frames=%d total=%.1fs" % (shot["name"], len(idx), time.time() - t0), flush=True)

def load_shot(sid):
    sys.path.insert(0, SRC)
    from script_data import build_timeline
    tl = build_timeline()
    return next(s for s in tl["shots"] if s["shot"] == sid), tl
