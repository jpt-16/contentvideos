"""shot_04_sample-essay (5.0 s, 150 frames): Danny copies a sample essay; ghost copies fan out behind him and fade into the dark; impact at 3.2 s."""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shared import core as C, easing as E, props as P, scenes as S, ui_textures as U
A = C.parse_args(); N = 150
build = os.path.dirname(A.out.rstrip('/')) or '.'
C.reset(N)
scr = U.write_seq(build, 'shot4_screen', N, U.screen_shot4)
lap, d, glow = S.night_desk(build, scr, N, glow=34)
d.pose(1, 'sit', **S.desk_pose())
d.pose(E.sec(0.8), 'sit', **S.desk_pose(dict(torso=(16, 0, 0), neck=(10, 0, 0))))
d.pose(E.sec(1.3), 'sit', **S.desk_pose(dict(torso=(16, 0, 0), neck=(10, 0, 0), shR=(-42, 0, -12))))
d.pose(N, 'sit', **S.desk_pose(dict(torso=(14, 0, 0), neck=(8, 0, 0))))
d.idle(1, N, seed=41, eye_open=0.8)
# ghost copies: a fan of dozens of the same doc behind him, fading into the dark
pg = U.write_still(build, 'essaypage', U.sample_essay_page_png(3))
rnd = random.Random(4)
PIV = (0.3, 2.9, 0.9)
n = 36
for i in range(n):
    a_final = -80 + 160 * i / (n - 1) + rnd.uniform(-2, 2)
    m = C.screen_mat('ghost%d' % i, pg, 1, 0.9, static=True)
    pivot = C.empty('gp%d' % i, PIV)
    page = C.plane('gpage%d' % i, 0.46, 0.6, (0, -0.0 - 0.002 * i, 1.0 + 0.0), m, pivot)
    E.hide_until(pivot, E.sec(1.0))
    E.key_rot(pivot, E.sec(1.0), (0, 0, 0)); E.key(pivot, 'rotation_euler', E.sec(1.0), (0, 0, 0))
    pivot.rotation_euler = (0, math.radians(0), 0); pivot.keyframe_insert('rotation_euler', frame=E.sec(1.0))
    pivot.rotation_euler = (0, math.radians(a_final), 0); pivot.keyframe_insert('rotation_euler', frame=E.sec(3.0))
    fade = max(0.04, 0.55 * (1 - abs(a_final) / 95.0) ** 2.0)
    E.key_node(m, 'Emission', 'Strength', E.sec(1.0), 0.6)
    E.key_node(m, 'Emission', 'Strength', E.sec(3.0), fade)
cam = C.CameraRig(focal=40, fstop=0)
cam.at(1, (0.8, -1.4, 1.55), (0.3, 2.2, 1.2), 42)
cam.at(E.sec(3.0), (0.65, -1.7, 1.55), (0.3, 2.2, 1.2), 40)
cam.at(N, (1.0, -3.6, 1.8), (0.3, 2.2, 1.3), 34)
cam.thump(E.sec(3.2), 3.5)
C.vignette(cam, [(1, 0.12), (N, 0.12)], U.write_still(build, 'vignette', U.vignette_png()))
C.setup_render(A.out, A.scale, A.samples)
C.render(A.out, A.frames)
