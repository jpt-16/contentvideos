"""[AI-assisted] shot_03a_cursor  (10-20s extreme close-up blank page + cursor)"""
from common import *

A, lap = setup("dim", "doc_blank.png")
jacob(head=(-0.35, 0.12, 0.0), rhand=W(KEYR), lhand=W(KEYL))
lib.screen_cam(lap, 0.62, 50, up=0.0)
lib.render("shot_03a_cursor", A["out"], A["quick"], A["samples"])
