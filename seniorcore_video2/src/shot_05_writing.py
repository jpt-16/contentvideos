"""[AI-assisted] shot_05_writing  (32-44s relaxed typing, 412 words, small Carnile window)"""
from common import *

A, lap = setup("day", "doc_412.png", blinds=0.4)
jacob(head=(-0.3, 0.0, 0.0), mouth="smile", brows=(-0.05, -0.05), headphones="on", lean=0.02, rhand=W(KEYR), lhand=W(KEYL))
lib.add_glow((-0.75, -0.3, 1.0), (-1.4, 0.1, 1.1), "#e8f0ff", 6, 0.4)
lib.camera((0.7, 0.3, 1.3), (-1.2, -0.05, 1.0), 38)
lib.render("shot_05_writing", A["out"], A["quick"], A["samples"])
