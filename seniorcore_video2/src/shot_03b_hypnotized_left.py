"""[AI-assisted] shot_03b_hypnotized_left  (10-20s from his LEFT side, headphones on, glow)"""
from common import *

A, lap = setup("dim", "doc_blank_nocursor.png")
Y = -math.pi / 2 - 0.3
jacob(yaw=Y, head=(0.0, 0.05, 0.0), mouth="flat", brows=(0.1, 0.1), headphones="on", lean=0.04, rhand=W(KEYR, Y), lhand=W(KEYL, Y))
lib.add_glow((-0.75, -0.3, 1.0), (-1.4, 0.1, 1.1), "#9fc2ff", 12, 0.4)
lib.camera((-0.9, 1.75, 1.2), (-1.3, 0.1, 1.08), 40, dof_target=(-1.4, 0.15, 1.1), fstop=5)
lib.render("shot_03b_hypnotized_left", A["out"], A["quick"], A["samples"])
