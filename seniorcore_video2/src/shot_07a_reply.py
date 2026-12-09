"""[AI-assisted] shot_07a_reply  (end: close-up phone, friend reply bubble)"""
from common import *

A, lap = setup("evening", "doc_done.png", clock="clock_evening.png"); lap["root"].location.z = -5
Y = -math.pi / 2 - 0.15
jacob(yaw=Y, head=(-0.1, 0.15, 0.0), mouth="flat", brows=(0.4, 0.4), rhand=W((-1.05, 0.3, 1.0), Y), rpole=(0, 0.3, -1), lhand=None)
lib.phone((-0.95, 0.28, 1.0), lib.look_quat((1, -0.1, 0.3)), t("phone_reply.png"), scale=2.0)
lib.camera((0.1, 0.3, 1.1), (-1.2, 0.2, 1.02), 40, dof_target=(-0.95, 0.0, 1.0), fstop=5)
lib.render("shot_07a_reply", A["out"], A["quick"], A["samples"])
