"""shot_06_writing (5.0 s, 150 frames): Danny writes fast; side panel counter 0 -> 650/650; tennis ball forgotten in the foreground."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shared import core as C, easing as E, props as P, scenes as S, ui_textures as U
A = C.parse_args(); N = 150
build = os.path.dirname(A.out.rstrip('/')) or '.'
C.reset(N)
scr = U.write_seq(build, 'shot6_screen', N, U.screen_shot6)
lap, d, glow = S.night_desk(build, scr, N, glow=40)
pan = U.write_seq(build, 'shot6_panel', N, U.panel_shot6)
pm = C.screen_mat('panel', pan, N, 1.0)
panel = C.plane('YourDraft', 0.5, 0.617, (0.98, 1.55, 1.12), pm, rot=(0, 0, -14))
P.tennis_ball((-0.15, 0.2, 0.1))                                  # forgotten on the floor, foreground (soft focus)
# fast typing: hands bounce at ~6 Hz, asymmetric
base = S.desk_pose(dict(torso=(16, 0, 0), neck=(10, 0, 0)))
for f in range(1, N + 1, 3):
    k = (f // 3) % 2
    d.pose(f, 'sit', **S.desk_pose(dict(torso=(16 + 0.8 * k, 0, 0), neck=(10, 0, 0),
                                         shL=(-38 - 7 * k, 0, 10), elL=(-70 + 8 * k, 0, 0),
                                         shR=(-38 - 7 * (1 - k), 0, -10), elR=(-70 + 8 * (1 - k), 0, 0))))
d.idle(1, N, seed=61, eye_open=0.85)
# softens at 4.0 s: brows relax, a small smile (mouth wider and flatter)
d.brow_pose(1, 0.0, -4); d.brow_pose(E.sec(3.8), 0.0, -4); d.brow_pose(E.sec(4.4), 0.012, 4)
E.key(d.mouth, 'scale', 1, (1, 1, 0.18)); E.key(d.mouth, 'scale', E.sec(3.9), (1, 1, 0.18)); E.key(d.mouth, 'scale', E.sec(4.6), (1.35, 1, 0.3))
cam = C.CameraRig(focal=42, fstop=3.2)
cam.at(1, (0.55, -0.4, 1.35), (0.45, 2.1, 1.15), 40)
cam.at(N, (0.45, 0.55, 1.3), (0.4, 2.15, 1.2), 46)
C.vignette(cam, [(1, 0.12), (N, 0.12)], U.write_still(build, 'vignette', U.vignette_png()))
C.setup_render(A.out, A.scale, A.samples)
C.render(A.out, A.frames)
