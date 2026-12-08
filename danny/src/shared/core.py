"""Shared Blender helpers: scene reset, materials, rounded blocks, planes, camera rig, render setup."""
import bpy, bmesh, math, os, sys, argparse, time
from mathutils import Vector
from . import easing as E

FPS = 30
W, H = 1080, 1920
SAFE_TOP, SAFE_BOTTOM = 150, 380
_mats = {}

def parse_args():
    argv = sys.argv
    argv = argv[argv.index('--') + 1:] if '--' in argv else argv[1:]
    p = argparse.ArgumentParser()
    p.add_argument('--out', required=True)
    p.add_argument('--frames', default='', help='comma list of frames for test stills, e.g. 1,90')
    p.add_argument('--scale', type=int, default=50, help='render resolution percentage (output is upscaled by ffmpeg)')
    p.add_argument('--samples', type=int, default=12)
    return p.parse_args(argv)

def hexc(h, a=1.0):
    h = h.lstrip('#')
    return tuple((int(h[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4)) + (a,)

def reset(nframes):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    _mats.clear()
    sc = bpy.context.scene
    sc.frame_start, sc.frame_end = 1, nframes
    sc.render.fps = FPS
    return sc

# ---------------------------------------------------------------- materials
def mat(name, hexcol, rough=0.6, emit=None, emit_strength=1.0):
    key = (name, hexcol, rough, emit, emit_strength)
    if key in _mats:
        return _mats[key]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = hexc(hexcol)
    b.inputs['Roughness'].default_value = rough
    if emit:
        b.inputs['Emission Color'].default_value = hexc(emit)
        b.inputs['Emission Strength'].default_value = emit_strength
    _mats[key] = m
    return m

def screen_mat(name, first_png, nframes, strength=1.0, static=False):
    """emission material showing a PNG sequence (frame f -> file f). Nodes are named for keyframing."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    tex = nt.nodes.new('ShaderNodeTexImage')
    tex.name = 'Tex'
    img = bpy.data.images.load(first_png)
    if not static:
        img.source = 'SEQUENCE'
        tex.image_user.frame_duration = nframes
        tex.image_user.frame_start = 1
        tex.image_user.frame_offset = 0
        tex.image_user.use_auto_refresh = True
    tex.image = img
    tex.interpolation = 'Linear'
    em = nt.nodes.new('ShaderNodeEmission'); em.name = 'Emission'
    em.inputs['Strength'].default_value = strength
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    nt.links.new(tex.outputs['Color'], em.inputs['Color'])
    nt.links.new(em.outputs['Emission'], out.inputs['Surface'])
    return m

def alpha_mat(name, png, strength=1.0, static=True, nframes=1):
    """textured emission with alpha cutout (decals, badges, ghosts)"""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    tex = nt.nodes.new('ShaderNodeTexImage'); tex.name = 'Tex'
    tex.image = bpy.data.images.load(png)
    em = nt.nodes.new('ShaderNodeEmission'); em.name = 'Emission'; em.inputs['Strength'].default_value = strength
    tr = nt.nodes.new('ShaderNodeBsdfTransparent')
    mix = nt.nodes.new('ShaderNodeMixShader')
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    nt.links.new(tex.outputs['Color'], em.inputs['Color'])
    nt.links.new(tex.outputs['Alpha'], mix.inputs['Fac'])
    nt.links.new(tr.outputs['BSDF'], mix.inputs[1])
    nt.links.new(em.outputs['Emission'], mix.inputs[2])
    nt.links.new(mix.outputs['Shader'], out.inputs['Surface'])
    return m

# ---------------------------------------------------------------- geometry
def _link(o, parent=None):
    bpy.context.scene.collection.objects.link(o)
    if parent is not None:
        o.parent = parent
    return o

def empty(name, loc=(0, 0, 0), parent=None, rot=(0, 0, 0)):
    o = bpy.data.objects.new(name, None)
    o.location = loc
    o.rotation_euler = tuple(math.radians(a) for a in rot)
    return _link(o, parent)

def box(name, size, loc, material, bevel=0.02, parent=None, rot=(0, 0, 0), seg=2):
    """block with real dimensions (scale stays 1 so the bevel is even)"""
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co.x *= size[0]; v.co.y *= size[1]; v.co.z *= size[2]
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me)
    o.location = loc
    o.rotation_euler = tuple(math.radians(a) for a in rot)
    o.data.materials.append(material)
    if bevel:
        bv = o.modifiers.new('bevel', 'BEVEL')
        bv.width = min(bevel, min(size) * 0.45); bv.segments = seg; bv.limit_method = 'ANGLE'
    return _link(o, parent)

def sphere(name, r, loc, material, parent=None, scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=24, ring_count=16, location=loc)
    o = bpy.context.object
    bpy.context.scene.collection.objects.unlink(o) if o.name in bpy.context.scene.collection.objects else None
    for c in o.users_collection:
        c.objects.unlink(o)
    o.name = name; o.scale = scale
    o.data.materials.append(material)
    for p in o.data.polygons: p.use_smooth = True
    return _link(o, parent)

def cylinder(name, r, depth, loc, material, parent=None, rot=(0, 0, 0), verts=32):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=depth, vertices=verts, location=loc)
    o = bpy.context.object
    for c in o.users_collection:
        c.objects.unlink(o)
    o.name = name
    o.rotation_euler = tuple(math.radians(a) for a in rot)
    o.data.materials.append(material)
    return _link(o, parent)

def plane(name, w, h, loc, material, parent=None, rot=(0, 0, 0)):
    """quad in the XZ plane facing -Y (towards a camera at -Y), with UVs"""
    me = bpy.data.meshes.new(name)
    me.from_pydata([(-w / 2, 0, -h / 2), (w / 2, 0, -h / 2), (w / 2, 0, h / 2), (-w / 2, 0, h / 2)], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new(name='UV')
    for i, c in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]):
        uv.data[i].uv = c
    o = bpy.data.objects.new(name, me)
    o.location = loc
    o.rotation_euler = tuple(math.radians(a) for a in rot)
    o.data.materials.append(material)
    return _link(o, parent)

def ghost(o):
    """invisible to light/shadow/reflections (decals, vignette)"""
    for a in ('visible_shadow', 'visible_diffuse', 'visible_glossy', 'visible_transmission', 'visible_volume_scatter'):
        if hasattr(o, a):
            setattr(o, a, False)

def world_pos(obj):
    bpy.context.view_layer.update()
    return obj.matrix_world.translation.copy()

# ---------------------------------------------------------------- camera
class CameraRig:
    def __init__(self, focal=40, fstop=0.0, shift_y=-115 / 1080):
        d = bpy.data.cameras.new('Cam')
        d.lens = focal; d.sensor_fit = 'HORIZONTAL'; d.sensor_width = 36
        d.shift_y = shift_y            # moves the picture up so the subject sits in the safe band
        self.shake = empty('CamShake')
        self.obj = bpy.data.objects.new('Camera', d)
        _link(self.obj, self.shake)
        self.target = empty('CamTarget')
        c = self.obj.constraints.new('TRACK_TO')
        c.target = self.target; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
        d.dof.use_dof = fstop > 0
        if fstop:
            d.dof.focus_object = self.target; d.dof.aperture_fstop = fstop
        bpy.context.scene.camera = self.obj
        self.d = d

    def at(self, frame, loc, look, focal=None):
        E.key(self.obj, 'location', frame, loc)
        E.key(self.target, 'location', frame, look)
        if focal:
            E.key(self.d, 'lens', frame, focal)

    def thump(self, frame, dist=3.0):
        E.damped_shake(self.shake, frame, 0.0075 * dist / 3.0 * 1.0)   # ~3 px at 1080 px width

def vignette(cam_rig, amount_keys, tex_png):
    """camera-child plane with a radial black gradient; amount_keys=[(frame, strength)]"""
    m = alpha_mat('Vignette', tex_png, 1.0)
    # black emission: swap the color path for a flat black, drive opacity with Mix factor via Emission strength=0 -> use transparency mix
    nt = m.node_tree
    em = nt.nodes['Emission']
    for l in list(nt.links):
        if l.to_node == em and l.to_socket.name == 'Color':
            nt.links.remove(l)
    em.inputs['Color'].default_value = (0, 0, 0, 1)
    mul = nt.nodes.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'; mul.name = 'Amt'
    mul.inputs[1].default_value = 1.0
    tex = nt.nodes['Tex']
    for l in list(nt.links):
        if l.from_node == tex and l.from_socket.name == 'Alpha':
            nt.links.remove(l)
    nt.links.new(tex.outputs['Color'], mul.inputs[0])
    mix = [n for n in nt.nodes if n.type == 'MIX_SHADER'][0]
    nt.links.new(mul.outputs['Value'], mix.inputs['Fac'])
    for f, a in amount_keys:
        mul.inputs[1].default_value = a
        mul.inputs[1].keyframe_insert('default_value', frame=f)
    p = plane('VignettePlane', 1.0, 1.0, (0, 0, -0.5), m, parent=cam_rig.obj, rot=(90, 0, 0))
    # camera looks down -Z of its own space: put the plane at z=-0.5 facing the camera
    p.rotation_euler = (math.radians(-90), 0, 0)
    p.location = (0, 0, -0.5)
    p.scale = (1.9, 3.4, 1.0)
    ghost(p)
    return p

# ---------------------------------------------------------------- world + render
def world(color='#b9c6ee', strength=0.6):
    w = bpy.data.worlds.new('World')
    w.use_nodes = True
    bg = w.node_tree.nodes['Background']
    bg.inputs['Color'].default_value = hexc(color)
    bg.inputs['Strength'].default_value = strength
    bpy.context.scene.world = w

def setup_render(out_dir, scale=50, samples=12):
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'          # EEVEE needs a GPU/EGL: not available headless on this machine
    cy = sc.cycles
    cy.device = 'CPU'; cy.samples = samples; cy.preview_samples = samples
    cy.use_adaptive_sampling = True; cy.adaptive_threshold = 0.05
    cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'
    cy.max_bounces = 4; cy.diffuse_bounces = 3; cy.glossy_bounces = 2; cy.transparent_max_bounces = 6
    cy.seed = 7; cy.use_animated_seed = False        # fixed seed -> deterministic frames
    cy.sampling_pattern = 'AUTOMATIC'
    sc.render.resolution_x, sc.render.resolution_y = W, H
    sc.render.resolution_percentage = scale
    sc.render.image_settings.file_format = 'PNG'
    sc.render.image_settings.color_mode = 'RGB'
    sc.view_settings.view_transform = 'Standard'
    sc.view_settings.look = 'None'
    sc.render.threads_mode = 'AUTO'
    sc.render.use_persistent_data = True
    os.makedirs(out_dir, exist_ok=True)
    sc.render.filepath = os.path.join(out_dir, 'frame_')

def render(out_dir, frames_arg=''):
    sc = bpy.context.scene
    t0 = time.time()
    if frames_arg:
        for f in [int(x) for x in frames_arg.split(',')]:
            sc.frame_set(f)
            sc.render.filepath = os.path.join(out_dir, 'test_%04d.png' % f)
            bpy.ops.render.render(write_still=True)
            print('frame', f, 'done, elapsed %.1fs' % (time.time() - t0), flush=True)
    else:
        for f in range(sc.frame_start, sc.frame_end + 1):
            p = os.path.join(out_dir, 'frame_%04d.png' % f)
            if os.path.exists(p):
                continue                     # resumable
            sc.frame_set(f)
            sc.render.filepath = p
            bpy.ops.render.render(write_still=True)
            if f % 10 == 0:
                print('frame', f, 'elapsed %.0fs' % (time.time() - t0), flush=True)
    print('RENDER DONE %.1fs' % (time.time() - t0))


def speech_frames(line_ids, clip_start_sec):
    """(first, last) frame of each voice line in this clip, from audio/voice_timings.json (final-video seconds)"""
    import json
    tm = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))), 'audio', 'voice_timings.json')))
    out = []
    for l in tm:
        if l['id'] in line_ids:
            out.append((E.sec(l['start'] - clip_start_sec), E.sec(l['end'] - clip_start_sec)))
    return out
