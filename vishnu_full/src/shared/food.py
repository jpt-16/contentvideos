"""Animated food: bubbling curry, puffing naan, rice, samosas, chai, steam. All poses are pure functions of t."""
import math, random
from lib import *

def T(name): return os.path.join(TEX, name)
GOLD = "#e3b76b"; SAUCE = "#d9822b"

class Steam:
    def __init__(self, loc, n=6, spread=0.12, rise=0.55, size=0.07, parent=None, seed=1):
        self.m = mat("steam" + str(seed), "#ffffff", 0.9, alpha=0.32); self.rng = random.Random(seed)
        self.rise = rise; self.p = []
        for i in range(n):
            o = prim("sphere", "steam", loc, (size, size, size * 1.7), m=self.m, parent=parent, seg=10)
            self.p.append((o, self.rng.uniform(-spread, spread), self.rng.uniform(-spread, spread), self.rng.random(), self.rng.uniform(0.8, 1.3)))
        self.loc = loc
    def pose(self, t, amt=1.0):
        for o, ox, oy, ph, sp in self.p:
            u = (t * 0.5 * sp + ph) % 1.0
            o.location = (self.loc[0] + ox + 0.05 * math.sin(u * 9 + ph * 6), self.loc[1] + oy, self.loc[2] + u * self.rise)
            k = amt * math.sin(math.pi * u) ** 0.8 * (0.6 + u)
            o.scale = (0.001 + 0.07 * k, 0.001 + 0.07 * k, 0.001 + 0.12 * k)

class CurryPot:
    def __init__(self, loc=(0, 0, 0), scale=1.0, seed=2):
        self.root = empty("pot", loc); self.root.scale = (scale,) * 3; R = self.root
        steel = mat("steel", "#b8bcc4", 0.3, metal=0.8)
        prim("cyl", "pot", (0, 0, 0.11), (0.26, 0.26, 0.22), m=steel, parent=R, seg=32)
        prim("torus", "rim", (0, 0, 0.22), (0.27, 0.27, 0.27), m=steel, parent=R, minor=0.05)
        for sx in (-1, 1): prim("box", "handle", (sx * 0.31, 0, 0.17), (0.09, 0.05, 0.04), m=mat("hdl", "#2a2a2e"), parent=R, bevel=0.01)
        self.sauce_m = mat("sauce", SAUCE, 0.18)
        self.sauce = prim("cyl", "sauce", (0, 0, 0.2), (0.235, 0.235, 0.03), m=self.sauce_m, parent=R, seg=32)
        chick = mat("chicken", "#e8c79a", 0.5)
        rng = random.Random(seed)
        for i in range(9):
            a = rng.uniform(0, 6.28); r = rng.uniform(0.02, 0.17)
            prim("box", "chunk", (r * math.cos(a), r * math.sin(a), 0.222), (0.075, 0.06, 0.04), (0, 0, a), chick, R, bevel=0.015)
        for i in range(6):
            a = rng.uniform(0, 6.28); r = rng.uniform(0.04, 0.2)
            prim("box", "herb", (r * math.cos(a), r * math.sin(a), 0.232), (0.03, 0.03, 0.01), (0, 0, a), mat("herb", "#4f8a3a"), R)
        self.bub = []; bm = mat("bubble", "#f3b25d", 0.12)
        for i in range(16):
            a = rng.uniform(0, 6.28); r = rng.uniform(0, 0.2)
            o = prim("sphere", "bubble", (r * math.cos(a), r * math.sin(a), 0.225), (0.001,) * 3, m=bm, parent=R, seg=10)
            self.bub.append((o, rng.uniform(0.5, 1.1), rng.random(), rng.uniform(0.025, 0.05)))
        self.steam = Steam((loc[0], loc[1], loc[2] + 0.3 * scale), 8, 0.1, 0.8 * scale, 0.075 * scale, seed=seed)
    def pose(self, t, boil=1.0, steam=1.0):
        for o, per, ph, sz in self.bub:
            u = (t / per + ph) % 1.0
            k = back_out(u / 0.78, 2.4) if u < 0.78 else max(0, 1 - (u - 0.78) / 0.07) * 1.15
            s = sz * k * boil
            o.scale = (max(0.001, s), max(0.001, s), max(0.001, s * 0.8))
        self.sauce.scale = (0.235, 0.235, 0.03 + 0.006 * math.sin(t * 9) * boil)
        self.steam.pose(t, steam)

class Naan:
    def __init__(self, loc, scale=1.0, gm=None):
        self.root = empty("naan", loc); self.root.scale = (scale,) * 3
        if gm: self.m, self.hs = gm
        else: self.m = mat("naan" + str(random.random()), GOLD, 0.6); self.hs = None
        self.body = prim("sphere", "naan", (0, 0, 0), (0.3, 0.2, 0.03), m=self.m, parent=self.root, seg=24)
        self.char = [prim("sphere", "char", (x, y, 0.028), (0.03, 0.025, 0.006), m=mat("char", "#6b3e1d", 0.8), parent=self.root, seg=8)
                     for x, y in ((-0.12, 0.04), (0.08, -0.06), (0.15, 0.06), (-0.03, -0.09), (0.0, 0.08), (-0.2, -0.03))]
    def pose(self, t, puff=0.0, tear=0.0):
        self.body.scale = (0.3 * (1 - 0.1 * puff), 0.2 * (1 - 0.1 * puff), 0.03 + 0.17 * puff)
        for c in self.char: c.location.z = 0.03 + 0.17 * puff * 0.95 * (1 - abs(c.location.x) * 0.5)
        self.root.rotation_euler = (0, 0, 0.3 * tear)

class RiceBowl:
    def __init__(self, loc, scale=1.0, gm=None):
        self.root = empty("rice", loc); self.root.scale = (scale,) * 3
        prim("cone", "bowl", (0, 0, 0.06), (0.16, 0.16, 0.12), m=mat("bowl", "#f2efe8", 0.3), parent=self.root, r2=0.1, seg=24)
        self.m, self.hs = gm if gm else (mat("rice" + str(random.random()), "#fbfaf4", 0.7), None)
        prim("sphere", "rice", (0, 0, 0.12), (0.15, 0.15, 0.08), m=self.m, parent=self.root, seg=20)
        self.steam = Steam((loc[0], loc[1], loc[2] + 0.2 * scale), 4, 0.05, 0.45 * scale, 0.04 * scale, seed=7)
    def pose(self, t, steam=1.0): self.steam.pose(t, steam)

class Samosas:
    def __init__(self, loc, scale=1.0, gm=None):
        self.root = empty("samosas", loc); self.root.scale = (scale,) * 3
        self.m, self.hs = gm if gm else (mat("sam" + str(random.random()), "#d79b3b", 0.5), None)
        prim("cyl", "plate", (0, 0, 0.01), (0.22, 0.22, 0.02), m=mat("splate", "#f2efe8", 0.3), parent=self.root, seg=24)
        self.s = [prim("cone", "samosa", (x, y, 0.07), (0.08, 0.08, 0.1), (0, 0, a), self.m, self.root, verts=3) for x, y, a in ((-0.07, 0.03, 0.3), (0.08, 0.03, 1.2), (0.0, -0.08, 2.4))]
        self.snd = Steam((loc[0], loc[1], loc[2] + 0.15 * scale), 3, 0.05, 0.3 * scale, 0.03 * scale, seed=9)
    def pose(self, t, sizzle=1.0, spin=0.0):
        for i, o in enumerate(self.s):
            o.rotation_euler.z = 0.3 + i + spin; o.location.z = 0.07 + 0.006 * math.sin(t * 25 + i) * sizzle
        self.snd.pose(t, sizzle)

class Chai:
    def __init__(self, loc, scale=1.0, gm=None):
        self.root = empty("chai", loc); self.root.scale = (scale,) * 3
        prim("cyl", "cup", (0, 0, 0.06), (0.07, 0.07, 0.12), m=mat("cup", "#f2efe8", 0.3), parent=self.root)
        prim("box", "cuph", (0.09, 0, 0.07), (0.05, 0.015, 0.06), m=mat("cup", "#f2efe8", 0.3), parent=self.root, bevel=0.005)
        self.m, self.hs = gm if gm else (mat("chaim" + str(random.random()), "#c08a52", 0.2), None)
        prim("cyl", "tea", (0, 0, 0.115), (0.062, 0.062, 0.012), m=self.m, parent=self.root)
        self.steam = Steam((loc[0], loc[1], loc[2] + 0.15 * scale), 4, 0.03, 0.35 * scale, 0.03 * scale, seed=11)
    def pose(self, t, steam=1.0): self.steam.pose(t, steam)

def fade(dish, k):
    """k 0..1: colour -> grey (sad)"""
    hs = getattr(dish, "hs", None)
    if hs: hs.inputs["Saturation"].default_value = 1 - k; hs.inputs["Value"].default_value = 1 - 0.35 * k

class Plate:
    """serving plate: curry + rice + naan wedge. portion 1 or 2 (double)"""
    def __init__(self, loc, portion=1.0):
        self.root = empty("plate", loc)
        prim("cyl", "plate", (0, 0, 0.015), (0.24, 0.24, 0.03), m=mat("plate", "#f7f5ef", 0.25), parent=self.root, seg=32)
        self.curry = prim("sphere", "pcurry", (-0.06, 0.0, 0.03), (0.13, 0.13, 0.04), m=mat("sauce", SAUCE, 0.18), parent=self.root)
        self.rice = prim("sphere", "price", (0.1, 0.04, 0.03), (0.1, 0.09, 0.05), m=mat("rice", "#fbfaf4", 0.7), parent=self.root)
        self.naan = prim("cyl", "pnaan", (0.02, -0.12, 0.04), (0.1, 0.07, 0.015), (0, 0, 0.3), mat("naanp", GOLD, 0.6), self.root)
        self.chunks = [prim("box", "pchunk", (-0.06 + 0.04 * i - 0.05, 0.03 * (i % 2), 0.065), (0.04, 0.035, 0.03), (0, 0, i), mat("chicken", "#e8c79a", 0.5), self.root, bevel=0.01) for i in range(4)]
        self.steam = Steam((loc[0], loc[1], loc[2] + 0.1), 4, 0.06, 0.45, 0.04, seed=13)
    def pose(self, t, k=1.0, steam=1.0):
        for o, s in ((self.curry, (0.13, 0.13, 0.04)), (self.rice, (0.1, 0.09, 0.05)), (self.naan, (0.1, 0.07, 0.015))):
            o.scale = tuple(max(0.001, x * k) if i < 2 else max(0.001, x * k) for i, x in enumerate(s))
        self.curry.scale = (0.13 * max(k, 0.001), 0.13 * max(k, 0.001), (0.04 + 0.03 * (k - 1 if k > 1 else 0)) * max(k, 0.001))
        for c in self.chunks: c.scale = (0.04 * max(k, 0.001),) * 3
        self.steam.pose(t, steam * min(1, k))
