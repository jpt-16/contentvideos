"""[AI-assisted] shot_01a_hook_wide  (0-3s wide, overwhelmed, blank doc)"""
from common import *

A, lap = setup("dim", "doc_blank.png")
jacob(brows=(0.5, 0.5), mouth="worry", lean=0.12, sweat=True, head=(-0.3, 0.15, 0.0), lhand=W((-1.45, 0.45, 1.2)), rhand=W(KEYR), lpole=(0, 0.3, 1), rpole=(0, 0.5, -0.5))
lib.add_glow((-0.75, -0.3, 1.0), (-1.4, 0.1, 1.1), "#a8c4ff", 4, 0.4)
lib.camera((1.2, 0.35, 1.45), (-1.3, 0.0, 1.0), 35)
lib.render("shot_01a_hook_wide", A["out"], A["quick"], A["samples"])
