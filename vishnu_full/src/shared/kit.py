"""Common shot harness."""
import json, os
from lib import *
from characters import Person
from rooms import *
from food import *

def words_of(shot, speaker):
    vt = json.load(open(os.path.join(ROOT, "audio", "voice_timings.json")))
    L = list(vt["lines"].values())
    out = []
    for l in L:
        if l["shot"] == shot["shot"] and l["speaker"] == speaker: out += l["words"]
    return out

def std_lights(key=(2.5, -2.5, 3.2), e=330, fill=90, warm="#fff1dc"):
    light("AREA", key, e, warm, 3.0, target=(0, 1.5, 1.0), name="key")
    light("AREA", (-3, -2, 2.5), fill, "#dfe8ff", 3.0, target=(0, 1.5, 1.0), name="fill")

def main(sid, build, animate, nfn=None):
    args = parse_args(); shot, tl = load_shot(sid)
    new_scene()
    ctx = build(shot)
    render_shot(shot, None, lambda t: animate(ctx, t, shot), nfn, args)

def popf(t, t0, dur=0.3):
    """0 before t0, overshoot pop to 1"""
    return back_out(prog(t, t0, t0 + dur), 2.2) if t >= t0 else 0.0

def trashbag(loc, bowls=True):
    R = empty("bag", loc)
    prim("sphere", "bagb", (0, 0, 0.3), (0.32, 0.28, 0.34), m=mat("bag", "#1f2430", 0.25), parent=R, seg=20)
    prim("cone", "bagtie", (0, 0, 0.66), (0.09, 0.09, 0.14), m=mat("bag", "#1f2430", 0.25), parent=R, r2=0.02)
    if bowls:
        for i in range(3): prim("sphere", "bagbowl", (-0.1 + 0.1 * i, -0.2, 0.3 + 0.05 * i), (0.07, 0.04, 0.05), m=mat("sauce", "#d9822b", 0.2), parent=R)
    return R

def setpop(o, k, s=1.0):
    k = max(0.001, k); o.scale = (s * k,) * 3

def num3d(txt, loc, size=0.6, col="#ffd23f"):
    return text3d(txt, size, loc, mat("num" + col, col, 0.4, emit=0.6), extrude=0.06, name="num" + txt)

def seat_chair(x, y, col="#a8734f"):
    prim("box", "seat", (x, y, 0.42), (0.45, 0.45, 0.06), m=mat("chs", col, 0.5), bevel=0.02)
    for lx in (-0.18, 0.18):
        for ly in (-0.18, 0.18): prim("box", "cl", (x + lx, y + ly, 0.2), (0.04, 0.04, 0.4), m=mat("chl", "#8f6339", 0.5))
