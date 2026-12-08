"""shot_02_shrug (5.0 s, 150 frames): Danny shrugs with a thumbs up (his line plays), then slow zoom into the laptop: "Ever since" + cursor."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shared import core as C, easing as E, props as P, rooms as R, ui_textures as U
from shared.blocky_characters import Danny

A = C.parse_args(); N = 150; HOLD = 6
build = os.path.dirname(A.out.rstrip('/')) or '.'
C.reset(N)
R.living_room(build, table_y=1.15)
scr = U.write_seq(build, 'shot2_screen', N, lambda f: U.screen_shot2(min(f, N - HOLD)))
lap = P.laptop((0, 1.15, 0.435), open_deg=14, screen=C.screen_mat('scr2', scr, N, 1.1))
d = Danny((0, 1.95, 0.5))
d.pose(1, 'sit', torso=(-6, 0, 0), shL=(-30, 0, 8), elL=(-50, 0, 0), shR=(-30, 0, -8), elR=(-50, 0, 0))
# shrug + thumbs up (0.1 - 1.8 s): shoulders up, elbows out, right forearm up with thumb, head tilt
f1, f2, f3 = E.sec(0.15), E.sec(0.9), E.sec(1.8)
d.pose(f1, 'sit', torso=(-6, 0, 0), shL=(-30, 0, 8), elL=(-50, 0, 0), shR=(-30, 0, -8), elR=(-50, 0, 0))
d.pose(f2, 'sit', torso=(-3, 0, 0), neck=(0, 0, 8), shL=(-25, 0, 32), elL=(-70, 0, 0), shR=(-45, 0, -34), elR=(-105, 0, 0))
d.pose(f3, 'sit', torso=(-6, 0, 0), neck=(0, 0, 3), shL=(-30, 0, 8), elL=(-50, 0, 0), shR=(-60, 0, -20), elR=(-95, 0, 0))
d.pose(N - HOLD, 'sit', torso=(-4, 0, 0), shL=(-30, 0, 8), elL=(-50, 0, 0), shR=(-45, 0, -12), elR=(-80, 0, 0))
for f, z in ((1, 0.52), (f1, 0.52), (f2, 0.6), (f3, 0.53)):
    for sh in ('shL', 'shR'):
        E.key(d.p[sh], 'location', f, (d.p[sh].location.x, 0, z))
d.brow_pose(1, 0.0); d.brow_pose(f2, 0.02); d.brow_pose(f3, 0.0)
d.idle(1, N - HOLD, seed=21)
d.talk(C.speech_frames([2], 6.0))
cam = C.CameraRig(focal=40, fstop=0)
cam.at(1, (0.9, -2.3, 1.25), (0.0, 1.9, 0.95), 40)
cam.at(E.sec(1.8), (0.7, -2.05, 1.2), (0.0, 1.7, 0.9), 42)
cam.at(N - HOLD, (0.0, 0.25, 0.8), (0.0, 1.1, 0.69), 50)
cam.at(N, (0.0, 0.25, 0.8), (0.0, 1.1, 0.69), 50)
C.vignette(cam, [(1, 0.12), (N, 0.12)], U.write_still(build, 'vignette', U.vignette_png()))
C.setup_render(A.out, A.scale, A.samples)
C.render(A.out, A.frames)
