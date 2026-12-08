"""shot_07_twist (6.0 s, 180 frames): 4 AM. Danny rereads, speaks his line, rubs his eyes, looks at the camera. Last 12 frames frozen. No CTA."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shared import core as C, easing as E, props as P, scenes as S, ui_textures as U
A = C.parse_args(); N = 180; FREEZE = 12; F_END = N - FREEZE      # frames > F_END are frozen
build = os.path.dirname(A.out.rstrip('/')) or '.'
C.reset(N)
scr = U.write_seq(build, 'shot7_screen', N, lambda f: U.screen_shot7(min(f, F_END)))
lap, d, glow = S.night_desk(build, scr, N, glow=46)
glow.location = (0.3, 2.05, 0.9)                                   # laptop glow lights the face from below
d.pose(1, 'sit', **S.desk_pose(dict(torso=(14, 0, 0), neck=(16, 0, 0))))                              # rereading
d.pose(E.sec(0.35), 'sit', **S.desk_pose(dict(torso=(10, 0, 0), neck=(0, 0, 0))))                    # looks up, line
d.pose(E.sec(1.8), 'sit', **S.desk_pose(dict(torso=(10, 0, 0), neck=(2, 0, 0))))
d.pose(E.sec(2.4), 'sit', **S.desk_pose(dict(torso=(12, 0, 0), neck=(6, 0, 0), shR=(-150, 0, -16), elR=(-125, 0, 0))))   # rubs eyes
d.pose(E.sec(3.1), 'sit', **S.desk_pose(dict(torso=(12, 0, 0), neck=(6, 0, 0), shR=(-148, 0, -10), elR=(-130, 0, 0))))
d.pose(E.sec(3.8), 'sit', **S.desk_pose(dict(torso=(8, 0, 0), neck=(-2, 0, 0))))
d.pose(F_END, 'sit', **S.desk_pose(dict(torso=(8, 0, 0), neck=(-2, 0, 0))))                           # looks to camera, then frozen
d.idle(1, E.sec(2.2), seed=71, eye_open=0.8)
d.idle(E.sec(3.4), F_END - 4, seed=72, eye_open=0.8)
d.talk(C.speech_frames([9], 35.0))
d.brow_pose(1, 0.0); d.brow_pose(E.sec(0.35), 0.015); d.brow_pose(F_END, -0.004, 6)
cam = C.CameraRig(focal=50, fstop=0)
cam.at(1, (0.5, -0.6, 1.55), (0.3, 2.3, 1.4), 45)
cam.at(E.sec(3.5), (0.34, 0.9, 1.52), (0.3, 2.35, 1.5), 55)       # slow dolly in on his face
cam.at(F_END, (0.33, 1.0, 1.52), (0.3, 2.35, 1.5), 56)
cam.at(N, (0.33, 1.0, 1.52), (0.3, 2.35, 1.5), 56)
C.vignette(cam, [(1, 0.0), (E.sec(5.6), 0.0), (N, 0.15)], U.write_still(build, 'vignette', U.vignette_png()))
C.setup_render(A.out, A.scale, A.samples)
C.render(A.out, A.frames)
