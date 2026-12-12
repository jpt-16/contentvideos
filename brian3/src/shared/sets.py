import bpy, math, os
from mathutils import Vector
from brian_rig import mat, box, blob, cyl, _fin
TEX = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tex')

def emit_img(name, fn, strength=1.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(os.path.join(TEX, fn)); t.image.colorspace_settings.name = 'sRGB'
    e = nt.nodes.new('ShaderNodeEmission'); e.inputs['Strength'].default_value = strength; o = nt.nodes.new('ShaderNodeOutputMaterial')
    nt.links.new(t.outputs['Color'], e.inputs['Color']); nt.links.new(e.outputs['Emission'], o.inputs['Surface']); return m

def plane(loc, size, m, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_plane_add(location=loc); o = bpy.context.object
    o.scale = (size[0]/2, size[1]/2, 1); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.rotation_euler = [math.radians(r) for r in rot]; o.data.materials.append(m); return o

def room(wall='#b9c6ee', floor='#e9dcc3', night=False, w=7):
    wc = '#1d2340' if night else wall
    plane((0, 0, 0), (14, 14), mat('floor', '#4a4f73' if night else floor, .9))
    plane((0, 2.4, 3), (14, 6), mat('wall', wc, .95), rot=(90, 0, 0))
    plane((-3.2, 0, 3), (14, 6), mat('wall2', wc, .95), rot=(90, 0, 90))
    plane((3.2, 0, 3), (14, 6), mat('wall3', wc, .95), rot=(90, 0, -90))
    world = bpy.context.scene.world or bpy.data.worlds.new('W'); bpy.context.scene.world = world; world.use_nodes = True
    bg = world.node_tree.nodes['Background']; bg.inputs['Color'].default_value = (.04, .05, .12, 1) if night else (.75, .8, .95, 1)
    bg.inputs['Strength'].default_value = .35 if night else .45

def light(kind, loc, energy, size=3, rot=(0, 0, 0), color=(1, 1, 1)):
    bpy.ops.object.light_add(type=kind, location=loc); l = bpy.context.object
    l.data.energy = energy; l.data.color = color
    if kind == 'AREA': l.data.size = size
    l.rotation_euler = [math.radians(r) for r in rot]; return l

def day_lights():
    light('AREA', (-3, -3, 4.5), 230, 4, (55, 0, -35)); light('AREA', (3.5, -2, 2.5), 60, 4, (70, 0, 50))

def night_lights():
    light('AREA', (-0.6, -1.3, 1.2), 60, 1.2, (80, 0, 0), (.75, .9, 1)); light('POINT', (1.4, -0.9, 1.6), 45, 0, color=(1, .78, .4))
    light('AREA', (0, -3, 3), 40, 4, (60, 0, 0), (.6, .7, 1))

def desk(x=0, y=-0.6, w=1.5, d=0.7, h=0.62):
    wood = mat('wood', '#c99b6d'); box((x, y, h), (w, d, 0.05), wood)
    for sx in (-1, 1):
        for sy in (-1, 1): box((x+sx*(w/2-0.05), y+sy*(d/2-0.05), h/2), (0.06, 0.06, h), wood)

def chair(x=0, y=0.15, h=0.30, d=1):
    c = mat('chair', '#4b5b86'); box((x, y, h), (0.46, 0.46, 0.06), c); box((x, y+0.22*d, h+0.30), (0.46, 0.05, 0.5), c)
    for sx in (-1, 1):
        for sy in (-1, 1): box((x+sx*0.19, y+sy*0.19, h/2), (0.04, 0.04, h), mat('chairleg', '#2f3a57'))

def laptop(x=0, y=-0.62, z=0.645, screen='doc_9.png', glow=0.8, facing='+y'):
    # facing '+y': screen faces +y (user sits at +y).  facing '-y': screen faces -y (user sits at -y).
    base = mat('lapbase', '#c9ced6', .4); box((x, y, z+0.01), (0.46, 0.32, 0.02), base)
    f = 1 if facing == '+y' else -1; hy = y - f*0.16
    box((x, hy - f*0.02, z+0.15), (0.48, 0.015, 0.31), base, rot=(10*f, 0, 0))
    rot_ = (80, 0, 180) if f == 1 else (80, 0, 0)
    s_ = plane((x, hy + f*0.004, z+0.15), (0.45, 0.28), emit_img('screen_'+os.path.basename(screen), screen, glow), rot=rot_); return s_

def lamp(x=-0.7, y=-0.8, z=0.645):
    box((x, y, z+0.015), (0.14, 0.14, 0.03), mat('lampbase', '#e9e0d0')); box((x, y, z+0.20), (0.025, 0.025, 0.36), mat('lamparm', '#e9e0d0'))
    blob((x, y-0.02, z+0.40), (0.20, 0.20, 0.14), mat('lampshade', '#f6c667', .5), sub=2)

def window(x=-1.6, z=1.7, night=False):
    box((x, 2.38, z), (1.3, 0.05, 1.5), mat('frame', '#f4efe6'))
    sky = bpy.data.materials.new('sky'); sky.use_nodes = True; nt = sky.node_tree; nt.nodes.clear()
    e = nt.nodes.new('ShaderNodeEmission'); e.inputs['Color'].default_value = (.05, .06, .16, 1) if night else (.78, .88, 1, 1); e.inputs['Strength'].default_value = 1.0 if night else 2.0
    o = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0], o.inputs[0])
    plane((x, 2.35, z), (1.15, 1.35), sky, rot=(90, 0, 0))

def wall_img(fn, loc, size, rot=(90, 0, 0), strength=0.9):
    return plane(loc, size, emit_img('w_'+fn, fn, strength), rot=rot)

def shelf_poster(x, z, c1='#e8a5a5', c2='#a5c8e8'):
    box((x, 2.37, z), (0.6, 0.02, 0.8), mat('p1'+c1, c1)); box((x, 2.36, z+0.12), (0.4, 0.02, 0.25), mat('p2'+c2, c2))

def bed(x=2.3, y=1.3):
    box((x, y, 0.25), (1.3, 2.0, 0.35), mat('bedbase', '#8c97bd')); box((x, y, 0.48), (1.25, 1.95, 0.14), mat('blanket', '#f3d9a4'))
    box((x, y+0.8, 0.6), (0.9, 0.4, 0.12), mat('pillow', '#ffffff'))

def pencil_cup(x, y, z):
    cyl((x, y, z+0.05), 0.04, 0.1, mat('cup', '#e5484d')); cyl((x+0.01, y, z+0.13), 0.006, 0.12, mat('pn', '#f2c230'), rot=(0, 10, 0))
