"""shot_03_tabs (5.0 s, 150 frames): Day 3, 2 AM. Slow pull-back from Danny's tired eyes to a wide dark room; six tabs pop in from 1.0 s; clock reads 2:00."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shared import core as C, easing as E, props as P, scenes as S, ui_textures as U
A = C.parse_args(); N = 150
build = os.path.dirname(A.out.rstrip('/')) or '.'
C.reset(N)
scr = U.write_seq(build, 'shot3_screen', N, U.screen_shot3)
lap, d, glow = S.night_desk(build, scr, N, glow=34)
P.wall_clock((-0.9, 2.985, 2.1), U.write_still(build, 'clock', U.clock_png()), seconds_hand_frames=N, hour_deg=60, minute_deg=0)
d.pose(1, 'sit', **S.desk_pose(dict(neck=(8, 0, 0))))
d.pose(N, 'sit', **S.desk_pose(dict(neck=(10, 0, 2))))
d.idle(1, N, seed=31, eye_open=0.72)                 # tired, half-lidded
d.brow_pose(1, -0.005, 6)
cam = C.CameraRig(focal=50, fstop=0)
cam.at(1, (0.32, 0.75, 1.52), (0.3, 2.35, 1.5), 55)
cam.at(E.sec(1.2), (0.4, 0.2, 1.5), (0.3, 2.3, 1.45), 50)
cam.at(N, (1.1, -3.4, 1.8), (0.2, 2.0, 1.15), 32)
C.vignette(cam, [(1, 0.12), (N, 0.12)], U.write_still(build, 'vignette', U.vignette_png()))
C.setup_render(A.out, A.scale, A.samples)
C.render(A.out, A.frames)
