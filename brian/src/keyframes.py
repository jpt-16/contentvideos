# Keyframe stills for "Brian vs the essay".  blender-python:  python src/keyframes.py -- <name|all> <outdir>
import bpy, sys, math, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from brian_rig import mat, box, blob, cyl, setup_render, camera
from people import build_person, pose_sit, pose_stand, rot
import sets as S

def fresh(night=False):
    bpy.ops.wm.read_factory_settings(use_empty=True); S.room(night=night)
    (S.night_lights if night else S.day_lights)()

def hide_person(p):
    for o in bpy.data.objects:
        q = o
        while q.parent: q = q.parent
        if q == p['root']: o.hide_render = True

def brian_seat(night=False, typing=True, **kw):
    S.desk(); S.chair(); S.laptop(**kw)
    b = build_person('Brian', origin=(0, 0.1, 0)); pose_sit(b, typing); return b

def shot_1():
    fresh(); b = brian_seat(); S.lamp(-0.62, -0.78); S.window(); S.wall_img('calendar.png', (0.95, 2.37, 1.75), (1.1, 0.77)); S.shelf_poster(-0.2, 1.7)
    S.pencil_cup(0.55, -0.8, 0.645); camera((1.1, -3.9, 1.4), (0.55, 0.3, 1.2), 40)
def shot_2a():
    fresh(); b = brian_seat(); S.window(); camera((0.4, 0.45, 1.38), (-0.02, -0.76, 0.93), 42)
def shot_2b():
    fresh(); b = brian_seat(typing=False); S.window(); S.lamp()
    rot(b['sh'][1], -88, 0, -8); rot(b['sh'][-1], -60, 0, 6); rot(b['neck'], 0, 0, 6); camera((1.15, -2.35, 1.2), (0.0, 0.1, 1.0), 45)
def shot_3():
    fresh(True); b = brian_seat(screen='search.png', glow=1.0); S.lamp(); S.window(night=True)
    S.wall_img('clock.png', (0.0, -0.78, 0.69), (0.14, 0.07), rot=(70, 0, 0), strength=1.4)
    sn = box((0, 0, 0), (0.09, 0.03, 0.14), mat('snack', '#f59f00'), parent=b['arm'][-1][3]); sn.location = (0, -0.07, 0.0)
    rot(b['sh'][-1], -95, 0, 8); camera((2.3, -3.6, 1.7), (0.0, 0.2, 1.0), 38)
def shot_4a():
    fresh(True); b = brian_seat(screen='doc_9.png'); S.lamp(); S.window(night=True)
    rot(b['sh'][-1], 0, 38, 0); rot(b['sh'][1], 0, -38, 0); rot(b['neck'], -4, 0, 8); camera((1.4, -2.5, 1.35), (0.0, 0.1, 1.1), 40)
def shot_4b():
    fresh(True); b = brian_seat(screen='screen_chat.png', glow=0.9); S.window(night=True)
    hide_person(b); camera((0.0, 0.12, 1.0), (0.0, -0.78, 0.82), 42)
def shot_5():
    fresh(True); b = brian_seat(screen='doc_650.png', glow=1.0); S.lamp(); S.window(night=True)
    S.wall_img('draft.png', (0.58, -0.72, 0.84), (0.26, 0.32), rot=(75, 0, -10), strength=1.2)
    S.wall_img('cart.png', (-0.5, 2.37, 1.6), (0.55, 0.55)); camera((0.95, -1.9, 1.25), (0.0, -0.1, 1.1), 42)

def classroom(reveal=False):
    fresh(); S.window(x=-1.8, z=1.8); S.wall_img('essay.png', (-2.2, 2.37, 1.8), (0.0001, 0.0001))  # keep import use
    wb = mat('whiteboard', '#f8f9fa', .4); S.plane((0.8, 2.35, 1.7), (2.4, 1.2), wb, rot=(90, 0, 0))
    cols = ['#e5a0b8', '#7ab3e8', '#f2c46d', '#a98be0', '#85c9a6']
    def seat(n, x, y, spec):
        S.chair(x, y-0.0, d=-1); S.desk(x, y+0.55, w=0.8, d=0.5, h=0.62)
        p = build_person(n, spec, origin=(x, y, 0), yaw=180); pose_sit(p, True, look=-6); return p
    people = [seat('S1', -1.2, 0.35, dict(top=cols[0], bottom='#3d4a6b', hair='#2b2118', brow='#2b2118', style='short', stain=False, pencil=False)),
              seat('S2', -0.4, 0.35, dict(top=cols[1], bottom='#4a4f73', hair='#d9b36a', brow='#a8813a', style='short', stain=False, pencil=False, skin='#d9a77f')),
              seat('S3', 1.2, 0.35, dict(top=cols[2], bottom='#3d4a6b', hair='#1d1a1a', brow='#1d1a1a', style='short', stain=False, pencil=False, skin='#b8825a')),
              seat('S4', -0.8, -0.6, dict(top=cols[3], bottom='#555555', hair='#8a4b2a', brow='#8a4b2a', style='short', stain=False, pencil=False)),
              seat('S5', 1.5, -0.6, dict(top=cols[4], bottom='#3d4a6b', hair='#3b2a20', brow='#3b2a20', style='short', stain=False, pencil=False, skin='#c68e66'))]
    brian = seat('Brian', 0.4, -0.6, {})
    reyes = build_person('Reyes', dict(top='#7a4f8f', bottom='#3a3350', hair='#4a3228', brow='#3a2a24', style='ponytail', glasses=True, stain=False, pencil=False, pack=False,
                                       long_pants=True, scale=1.08, skin='#e0b08c', blouse='#f3e6d0', shoe='#2a2535'), origin=(0.25, 1.75, 0))
    rot(reyes['sh'][1], -62, 0, 0); rot(reyes['sh'][-1], -20, 0, 0)
    bpy.context.view_layer.update(); hp = reyes['arm'][1][3].matrix_world.translation
    pw, ph = 0.30, 0.40
    paper = box((hp.x - 0.04, hp.y - 0.10, hp.z + 0.10), (pw, 0.004, ph), mat('paper', '#ffffff', .6))
    if reveal: S.plane((hp.x - 0.04, hp.y - 0.103, hp.z + 0.10), (pw, ph), S.emit_img('essaytex', 'essay.png', 0.7), rot=(90, 0, 0))
    return brian, reyes, paper
def shot_6a():
    brian, reyes, paper = classroom(); camera((0.1, -2.7, 1.75), (0.3, 1.6, 1.25), 40)
def shot_6b():
    brian, reyes, paper = classroom(); camera((0.7, 0.6, 1.08), (0.4, -0.6, 1.08), 50)
def shot_6c():
    brian, reyes, paper = classroom(True); camera((0.5, 0.2, 1.35), (0.42, 1.7, 1.25), 38)

SHOTS = dict(s1=shot_1, s2a=shot_2a, s2b=shot_2b, s3=shot_3, s4a=shot_4a, s4b=shot_4b, s5=shot_5, s6a=shot_6a, s6b=shot_6b, s6c=shot_6c)
if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--')+1:]; names = list(SHOTS) if a[0] == 'all' else [a[0]]; out = a[1]
    scale = float(a[2]) if len(a) > 2 else 1.0
    for n in names:
        SHOTS[n](); setup_render(int(1080*scale), int(1920*scale), 32 if scale == 1 else 24)
        bpy.context.scene.render.filepath = f'{out}/{n}.png'; bpy.ops.render.render(write_still=True)
