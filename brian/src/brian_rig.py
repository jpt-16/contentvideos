# Brian character (original low-poly faceted toy figure). Deterministic, no randomness.
import bpy, bmesh, math
from mathutils import Vector

def mat(name, hexc, rough=0.75):
    h = hexc.lstrip('#'); c = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    c = [x**2.2 for x in c]
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = rough
    return m

def _fin(o, m, parent=None):
    o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth = False
    if parent: o.parent = parent
    return o

def box(loc, size, m, rot=(0, 0, 0), parent=None, taper=None):
    bpy.ops.mesh.primitive_cube_add(location=loc); o = bpy.context.object
    o.scale = (size[0]/2, size[1]/2, size[2]/2); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if taper:  # (top_scale_x, top_scale_y)
        for v in o.data.vertices:
            if v.co.z > 0: v.co.x *= taper[0]; v.co.y *= taper[1]
    o.rotation_euler = [math.radians(r) for r in rot]
    return _fin(o, m, parent)

def blob(loc, size, m, sub=2, parent=None, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, location=loc); o = bpy.context.object
    o.scale = (size[0]/2, size[1]/2, size[2]/2); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.rotation_euler = [math.radians(r) for r in rot]
    return _fin(o, m, parent)

def cyl(loc, r, d, m, rot=(0, 0, 0), parent=None, v=6):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=d, location=loc); o = bpy.context.object
    o.rotation_euler = [math.radians(a) for a in rot]
    return _fin(o, m, parent)

def build_brian(origin=(0, 0, 0), pose=0):
    root = bpy.data.objects.new('Brian', None); bpy.context.collection.objects.link(root); root.location = origin
    skin = mat('skin', '#f1c9a5'); skin2 = mat('skin2', '#e3b48e')
    tee = mat('tee', '#5fae7a'); khaki = mat('khaki', '#c9b58a'); hair = mat('hair', '#6b4a2f'); hair2 = mat('hair2', '#4a3220')
    red = mat('red', '#e5484d'); blue = mat('blue', '#3d6fd1'); shoe = mat('shoe', '#f2f2f2'); sole = mat('sole', '#8a8f9c')
    dark = mat('dark', '#1a1a22', .5); white = mat('white', '#ffffff', .4); mustard = mat('mustard', '#d9a21b')
    pack = mat('pack', '#2f3e6b'); pencil = mat('pencil', '#f2c230'); wood = mat('wood', '#e8c9a0')
    P = root
    # legs (thin, long, semigenius-ish proportions)
    for s in (-1, 1):
        x = s*0.095
        box((x, 0, 0.60), (0.12, 0.13, 0.42), khaki, parent=P)            # shorts leg
        box((x, 0, 0.30), (0.075, 0.08, 0.20), skin, parent=P)            # shin
        box((x, 0, 0.14), (0.085, 0.09, 0.14), red if s < 0 else blue, parent=P)  # mismatched sock
        box((x, -0.035, 0.045), (0.11, 0.21, 0.09), shoe, parent=P)
        box((x, -0.035, 0.012), (0.115, 0.215, 0.025), sole, parent=P)
    # hips + torso (oversized tee, tapered shoulders)
    box((0, 0, 0.83), (0.325, 0.20, 0.16), khaki, parent=P)
    box((0, 0, 1.08), (0.40, 0.24, 0.40), tee, parent=P, taper=(1.12, 1.0))
    box((0, 0, 0.91), (0.43, 0.27, 0.08), tee, parent=P)                   # tee hem, boxy
    blob((0.07, -0.125, 1.03), (0.07, 0.01, 0.055), mustard, sub=1, parent=P)  # mustard stain
    for s in (-1, 1):  # shoulder puffs + sleeves + arms
        blob((s*0.235, 0, 1.25), (0.17, 0.17, 0.15), tee, sub=1, parent=P)
        sl = (s*0.255, 0, 1.12)
        arm_rot = (0, 0, 0)
        box(sl, (0.115, 0.125, 0.22), tee, rot=arm_rot, parent=P)
        box((s*0.255, 0, 0.93), (0.07, 0.075, 0.26), skin, rot=arm_rot, parent=P)
        blob((s*0.255, 0, 0.78), (0.14, 0.12, 0.14), skin, sub=1, parent=P)
    _h0 = len(bpy.data.objects)
    # neck + head (faceted ico-sphere = the low-poly look)
    box((0, 0, 1.31), (0.10, 0.10, 0.09), skin2, parent=P)
    head = blob((0, 0, 1.50), (0.30, 0.30, 0.34), skin, sub=2, parent=P)
    # ears
    for s in (-1, 1): blob((s*0.152, 0.005, 1.49), (0.04, 0.05, 0.075), skin2, sub=1, parent=P)
    # nose bump
    blob((0, -0.152, 1.47), (0.05, 0.05, 0.06), skin2, sub=1, parent=P)
    # eyes: wide open dots + brows (confident, slightly raised)
    for s in (-1, 1):
        blob((s*0.065, -0.135, 1.53), (0.07, 0.03, 0.075), white, sub=1, parent=P)
        blob((s*0.065, -0.150, 1.53), (0.034, 0.02, 0.04), dark, sub=1, parent=P)
        box((s*0.068, -0.140, 1.595), (0.085, 0.02, 0.018), hair2, rot=(0, 0, s*-6), parent=P)
    # permanent small confident smile: 7 connected segments along a parabola (corners up)
    xs = [-0.066 + i*0.022 for i in range(7)]
    for i in range(6):
        x0, x1 = xs[i], xs[i+1]; z0 = 1.372 + 7*x0*x0; z1 = 1.372 + 7*x1*x1
        ang = math.degrees(math.atan2(z1 - z0, x1 - x0))
        box(((x0+x1)/2, -0.1475, (z0+z1)/2), (0.026, 0.015, 0.014), dark, rot=(0, -ang, 0), parent=P)
    # blond bowl cut: dome (lower half removed) + neat fringe blocks + cowlick
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, location=(0, 0.012, 1.59)); h = bpy.context.object
    h.scale = (0.164, 0.168, 0.125); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    bm = bmesh.new(); bm.from_mesh(h.data)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < 0.0], context='VERTS'); bm.to_mesh(h.data); bm.free()
    _fin(h, hair, P)
    for i, x in enumerate((-0.105, -0.035, 0.035, 0.105)):
        box((x, -0.142, 1.645 - abs(x)*0.1), (0.072, 0.03, 0.06 + (0.012 if i % 2 else 0)), hair, rot=(10, 0, 0), parent=P)
    for s_ in (-1, 1): box((s_*0.152, 0.01, 1.585), (0.03, 0.17, 0.12), hair, parent=P)
    box((0, 0.145, 1.56), (0.29, 0.03, 0.17), hair, parent=P)
    box((0.04, -0.01, 1.72), (0.035, 0.05, 0.06), hair, rot=(0, 0, 28), parent=P)  # cowlick
    # pencil behind (his right = +x) ear, no eraser
    cyl((0.158, -0.03, 1.575), 0.009, 0.15, pencil, rot=(80, 0, 12), parent=P)
    # bigger head: scale every head part about the neck pivot
    piv = Vector((0, 0, 1.36)); k = 1.28
    for o in list(bpy.data.objects)[_h0:]:
        if o.type == 'MESH' and o.parent == P and o.location.z > 1.35:
            o.location = piv + (o.location - piv) * k; o.scale = tuple(x*k for x in o.scale)
    # half-open backpack
    box((0, 0.20, 1.07), (0.30, 0.13, 0.36), pack, parent=P)
    box((0, 0.215, 1.27), (0.30, 0.13, 0.04), pack, rot=(-18, 0, 0), parent=P)
    return root

def stage(wall='#b9c6ee', floor='#e9dcc3'):
    bpy.ops.mesh.primitive_plane_add(size=14, location=(0, 0, 0)); f = bpy.context.object; f.data.materials.append(mat('floor', floor, .9))
    bpy.ops.mesh.primitive_plane_add(size=14, location=(0, 2.2, 3), rotation=(math.pi/2, 0, 0)); w = bpy.context.object; w.data.materials.append(mat('wall', wall, .95))
    w_ = bpy.context.scene.world or bpy.data.worlds.new('W'); bpy.context.scene.world = w_; w_.use_nodes = True
    bg = w_.node_tree.nodes['Background']; bg.inputs['Color'].default_value = (.75, .8, .95, 1); bg.inputs['Strength'].default_value = .45
    bpy.ops.object.light_add(type='AREA', location=(-3, -3, 4.5)); k = bpy.context.object
    k.data.energy = 230; k.data.size = 4; k.rotation_euler = (math.radians(55), 0, math.radians(-35))
    bpy.ops.object.light_add(type='AREA', location=(3.5, -2, 2.5)); r = bpy.context.object
    r.data.energy = 60; r.data.size = 4; r.rotation_euler = (math.radians(70), 0, math.radians(50))

def setup_render(w, h, samples=48):
    s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.cycles.samples = samples
    s.cycles.use_denoising = True; s.render.resolution_x = w; s.render.resolution_y = h; s.render.resolution_percentage = 100
    s.view_settings.view_transform = 'Standard'; s.cycles.seed = 7

def camera(loc, target, lens=50):
    bpy.ops.object.camera_add(location=loc); c = bpy.context.object; c.data.lens = lens
    d = Vector(target) - Vector(loc); c.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    bpy.context.scene.camera = c; return c
