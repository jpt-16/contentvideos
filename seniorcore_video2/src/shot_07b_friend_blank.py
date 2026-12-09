"""[AI-assisted] shot_07b_friend_blank  (end: friend at desk, blank doc, looking away)"""
from common import *

A, lap = setup("evening", "doc_blank_nocursor.png", clock="clock_afternoon.png")
lib.person("friend", PL, YAW0, hoodie=lib.MUSTARD, hair="#1c1816", hair_style="short", headphones=None, head=(0.9, 0.05, 0), mouth="smirk", brows=(-0.1, -0.1), lean=-0.05, rhand=W(KEYR), lhand=None, hair_seed=9)
lib.add_glow((-0.75, -0.3, 1.0), (-1.4, 0.1, 1.1), "#9fc2ff", 8, 0.4)
lib.camera((0.75, 0.1, 1.3), (-1.25, -0.1, 1.0), 38)
lib.render("shot_07b_friend_blank", A["out"], A["quick"], A["samples"])
