"""[AI-assisted] Shared scene setup for the 13 shots (imported by every shot_XX script).
Layout: character sits BEHIND the desk facing +X (camera side), window wall behind his head, laptop screen angled to camera."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "shared"))
import lib
from lib import V
TEX = lib.TEX
t = lambda n: os.path.join(TEX, n)
LAP = (-0.62, -0.42, 0.7575)
LYAW = -math.pi / 2 - 0.25            # screen normal faces camera, slightly toward -Y
PL, YAW0 = (-1.5, 0.18, 0.52), -math.pi / 2 + 0.1

def setup(theme="dim", doc="doc_blank.png", clock=None, blinds=0.55):
    A = lib.args(); lib.reset()
    lib.world({"day": (0.28, 0.32, 0.5), "dim": (0.2, 0.23, 0.38), "evening": (0.04, 0.05, 0.12)}[theme], 0.4)
    lib.room(theme, clock=clock, blinds=blinds)
    lap = lib.laptop(LAP, LYAW, t(doc), scale=1.3)
    return A, lap

def jacob(yaw=YAW0, loc=PL, name="jacob", **kw):
    d = dict(head=(-0.35, 0.12, 0.0), headphones="neck"); d.update(kw)
    return lib.person(name, loc, yaw, **d)

def W(p, yaw=YAW0, loc=PL): return lib.tolocal(loc, yaw, p)
KEYL = (-0.72, -0.62, 0.8); KEYR = (-0.72, -0.28, 0.8)
