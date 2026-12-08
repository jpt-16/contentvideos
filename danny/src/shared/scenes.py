"""Common night-desk setup used by shots 3-7: bedroom + laptop + Danny seated behind the desk, laptop glow light."""
from . import core as C, props as P, rooms as R, lights as L
from .blocky_characters import Danny

DESK_LAPTOP = (0.3, 1.9, 0.8)       # laptop root position (on the desk top)
DANNY_PELVIS = (0.3, 2.4, 0.52)

def night_desk(build, screen_png, nframes, open_deg=14, glow=30, lamp=True, strength=1.1, static=False):
    R.bedroom(build, night=True)
    sm = C.screen_mat('screen', screen_png, nframes, strength, static=static)
    lap = P.laptop(DESK_LAPTOP, open_deg=open_deg, screen=sm)
    d = Danny(DANNY_PELVIS)
    g = L.point('ScreenGlow', (0.3, 2.0, 1.05), glow, '#bfe4ff', 0.25)
    return lap, d, g

def desk_pose(extra=None):
    """seated at the desk, hands resting by the laptop. returns kwargs for Danny.pose('sit', **kw)"""
    kw = dict(torso=(12, 0, 0), shL=(-38, 0, 10), elL=(-70, 0, 0), shR=(-38, 0, -10), elR=(-70, 0, 0))
    if extra: kw.update(extra)
    return kw
