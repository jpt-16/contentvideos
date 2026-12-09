"""[AI-assisted] shot_02_friend_text  (3-10s phone in hand, friend text, eyebrows up)"""
from common import *

A, lap = setup("dim", "doc_blank.png")
Y = -math.pi / 2 - 0.15
jacob(yaw=Y, head=(-0.1, 0.12, 0.0), brows=(-0.2, -0.2), brow_raise=0.03, mouth="o", eyes="wide", lean=0.05, rhand=W((-1.05, 0.3, 1.0), Y), rpole=(0, 0.3, -1), lhand=None)
lib.phone((-0.98, 0.28, 1.0), lib.look_quat((1, -0.1, 0.35)), t("phone_friend_text.png"), scale=1.7)
lib.camera((0.3, 0.55, 1.2), (-1.2, 0.2, 1.05), 40, dof_target=(-1.0, 0.0, 1.0), fstop=5)
lib.render("shot_02_friend_text", A["out"], A["quick"], A["samples"])
