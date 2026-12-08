import bpy, sys, math
sys.path.insert(0, '/home/user/contentvideos/brian/src')
from brian_rig import *
out = sys.argv[sys.argv.index('--')+1]
bpy.ops.wm.read_factory_settings(use_empty=True)
stage(); build_brian((0, 0, 0)); setup_render(720, 1080, 40)
views = {'front34': ((1.5, -3.2, 1.3), (0, 0, 0.85), 55), 'side': ((3.4, -0.2, 1.1), (0, 0, 0.85), 55),
         'back': ((-1.2, 3.0, 1.3), (0, 0, 0.85), 55), 'head': ((0.7, -1.3, 1.6), (0, 0, 1.5), 60)}
for n, (l, t, f) in views.items():
    camera(l, t, f); bpy.context.scene.render.filepath = f'{out}/brian_{n}.png'; bpy.ops.render.render(write_still=True)
