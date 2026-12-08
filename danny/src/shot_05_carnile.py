"""shot_05_carnile (9.0 s, 270 frames): Danny sighs, clicks a bookmark, chat pops in, two Carnile questions + his one reply. Middle of the video."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shared import core as C, easing as E, props as P, scenes as S, ui_textures as U
A = C.parse_args(); N = 270
build = os.path.dirname(A.out.rstrip('/')) or '.'
C.reset(N)
scr = U.write_seq(build, 'shot5_screen', N, U.screen_shot5)
lap, d, glow = S.night_desk(build, scr, N, glow=34, strength=1.15)
d.pose(1, 'sit', **S.desk_pose(dict(torso=(-12, 0, 0), neck=(-6, 0, 0))))               # leans back
d.pose(E.sec(0.5), 'sit', **S.desk_pose(dict(torso=(-14, 0, 0), neck=(-8, 0, 0), shL=(-25, 0, 8), shR=(-25, 0, -8))))   # sigh
d.pose(E.sec(1.1), 'sit', **S.desk_pose(dict(torso=(8, 0, 0), neck=(4, 0, 0), shR=(-48, 0, -6), elR=(-60, 0, 0))))     # leans in, clicks
d.pose(E.sec(2.5), 'sit', **S.desk_pose(dict(torso=(4, 0, 0), neck=(2, 0, 0))))
d.pose(E.sec(7.0), 'sit', **S.desk_pose(dict(torso=(3, 0, 0), neck=(2, 0, 0))))
d.pose(N, 'sit', **S.desk_pose(dict(torso=(2, 0, 0), neck=(0, 0, 0))))
d.idle(1, N, seed=51, eye_open=0.85)
d.talk(C.speech_frames([6, 7], 21.0))
d.brow_pose(1, 0.0); d.brow_pose(E.sec(7.0), 0.0); d.brow_pose(E.sec(8.0), 0.03)       # eyebrows go up at the end
cam = C.CameraRig(focal=42, fstop=0)
cam.at(1, (0.9, -0.2, 1.5), (0.3, 2.3, 1.2), 42)
cam.at(E.sec(1.5), (0.7, -0.1, 1.45), (0.3, 2.2, 1.15), 44)
cam.at(E.sec(2.5), (0.3, 0.7, 1.55), (0.3, 2.04, 0.97), 42)       # punch-in to the laptop screen
cam.at(E.sec(7.0), (0.3, 0.72, 1.52), (0.3, 2.04, 0.98), 42)
cam.at(N, (0.3, 0.95, 1.4), (0.3, 2.04, 1.0), 42)               # slow push-in on the bubble
C.vignette(cam, [(1, 0.12), (N, 0.12)], U.write_still(build, 'vignette', U.vignette_png()))
C.setup_render(A.out, A.scale, A.samples)
C.render(A.out, A.frames)
