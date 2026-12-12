# Keyframe stills for barelypassingbrian videos 01-03.   python src/kf.py -- <name|all|v1|v2|v3|comma-list> <outdir> [scale]
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kfcommon import *
KF = {}
for m in ('kf_v1', 'kf_v2', 'kf_v3'):
    try: KF.update(__import__(m).__dict__.get('KF' + m[-1], {}))
    except ImportError as e: print('skip', m, e)
if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--')+1:]; sel, out = a[0], a[1]; sc = float(a[2]) if len(a) > 2 else 1.0; os.makedirs(out, exist_ok=True)
    names = [k for k in KF if sel == 'all' or k.startswith(sel+'_') or k in sel.split(',')]
    for n in names:
        try:
            bpy.ops.wm.read_factory_settings(use_empty=True); KF[n]()
            setup_render(int(1080*sc), int(1920*sc), 32 if sc >= .7 else 16); bpy.context.scene.render.filepath = os.path.join(out, n+'.png'); bpy.ops.render.render(write_still=True); print('OK', n, flush=True)
        except Exception as e:
            import traceback; traceback.print_exc(); print('FAIL', n, e, flush=True)
