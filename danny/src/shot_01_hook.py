"""shot_01_hook (6.0 s, 180 frames): Danny sprawled on the couch tossing a tennis ball; laptop closed; calendar impact at "six days"."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shared import core as C, easing as E, props as P, rooms as R, ui_textures as U
from shared.blocky_characters import Danny
from mathutils import Vector

A = C.parse_args(); N = 180
build = os.path.dirname(A.out.rstrip('/')) or '.'
C.reset(N)
R.living_room(build)
P.laptop((0, 0.7, 0.435), open_deg=None, yaw=0)                 # closed laptop on the coffee table
d = Danny((0, 2.0, 0.5))
d.pose(1, 'sprawl')
d.pose(N, 'sprawl', neck=(18, 0, 0))                              # a little head tilt over the shot
d.idle(1, N, seed=11)
d.brow_pose(1, 0.0)
# ball: leaves the hand, 1 s up / 1 s down, looped
hand = C.world_pos(d.p['elR']) + (d.p['elR'].matrix_world.to_3x3() @ Vector((0, 0, -0.33)))
ball = P.tennis_ball(hand + Vector((0, -0.02, 0.1)))
H0 = ball.location.z
for f in range(1, N + 1, 2):
    tau = ((f - 1) % 60) / 60.0                                   # 2 s period (1 s up, 1 s down)
    E.key(ball, 'location', f, (hand.x, hand.y - 0.03, H0 + 4 * 1.0 * tau * (1 - tau) * 1.6 / 1.0))
# camera: slow push-in wide -> medium
cam = C.CameraRig(focal=35, fstop=0)
cam.at(1, (1.9, -4.2, 1.7), (0.0, 2.0, 0.95), 35)
cam.at(N, (1.0, -1.7, 1.3), (0.35, 2.0, 1.0), 38)
# impact on "six days" (4.3 s): shake + badge pop on the calendar
f_hit = E.sec(4.3)
cam.thump(f_hit, 3.0)
badge = U.write_still(build, 'badge6', U.badge_png('6'))
b = P.decal('badge6', badge, 0.26, 0.26, (1.43, 2.97, 2.12), 1.0, alpha=True)
E.pop_in(b, f_hit, 8)
C.vignette(cam, [(1, 0.12), (N, 0.12)], U.write_still(build, 'vignette', U.vignette_png()))
C.setup_render(A.out, A.scale, A.samples)
C.render(A.out, A.frames)
