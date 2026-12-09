"""[AI-assisted] shot_06_done_evening  (44-54s evening, lamp, clock, finished doc, texting friend)"""
from common import *

A, lap = setup("evening", "doc_done.png", clock="clock_evening.png", blinds=0.3)
Y = -math.pi / 2 - 0.15
jacob(yaw=Y, lean=0.05, head=(-0.1, 0.25, 0.0), mouth="smile", brows=(-0.05, -0.05), rhand=W((-1.05, 0.3, 0.95), Y), rpole=(0, 0.3, -1), lhand=None)
lib.phone((-0.98, 0.28, 0.95), lib.look_quat((1, -0.1, 0.45)), t("phone_typing_reply.png"), scale=1.5)
lib.add_glow((-0.75, -0.3, 1.0), (-1.4, 0.1, 1.1), "#ffd9a0", 6, 0.4)
lib.camera((0.9, 0.25, 1.35), (-1.2, 0.3, 1.1), 35)
lib.render("shot_06_done_evening", A["out"], A["quick"], A["samples"])
