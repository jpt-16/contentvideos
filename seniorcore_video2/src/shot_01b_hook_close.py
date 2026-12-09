"""[AI-assisted] shot_01b_hook_close  (0-3s closer: face + blank screen, worried eyes)"""
from common import *

A, lap = setup("dim", "doc_blank.png")
jacob(brows=(0.55, 0.55), mouth="worry", lean=0.1, head=(-0.35, 0.12, 0.0), lhand=None, rhand=W(KEYR), rpole=(0, 0.5, -0.5), lpole=(0, -0.5, -0.5))
lib.add_glow((-0.75, -0.3, 1.0), (-1.4, 0.1, 1.1), "#a8c4ff", 5, 0.4)
lib.camera((0.1, 0.05, 1.25), (-1.35, -0.05, 1.05), 40, dof_target=(-1.5, 0.15, 1.15), fstop=4)
lib.render("shot_01b_hook_close", A["out"], A["quick"], A["samples"])
