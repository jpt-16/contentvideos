"""[AI-assisted] shot_04b_search_results  (20-32s laptop screen fills frame)"""
from common import *

A, lap = setup('dim', 'search_results.png')
jacob(head=(-0.35, 0.15, 0.0), mouth='flat', brows=(0.2, 0.2), rhand=W(KEYR), lhand=W(KEYL))
lib.add_glow((-0.75, -0.3, 1.0), (-1.4, 0.1, 1.1), '#a8c4ff', 8, 0.4)
lib.screen_cam(lap, 0.95, 45, up=0.02, tilt=0.0)
lib.render("shot_04b_search_results", A["out"], A["quick"], A["samples"])
