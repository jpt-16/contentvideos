"""Stylised 3D people built from rounded primitives, driven by pose(). Front of every character is -Y."""
import math, random
from lib import *

SPECS = {
 "vishnu": dict(skin="#a8734f", hair="#14100e", style="messy", top="#e8833a", bottom="#3a4a68", glasses=True, hood=True, h=1.0),
 "mama":   dict(skin="#9a6444", hair="#17110f", style="bun", top="#5f8f6a", under="#efe6d6", bottom="#4b3f58", earrings=True, apron=False, h=0.97),
 "arjun":  dict(skin="#b98259", hair="#17120f", style="short", top="#3b6fb6", under="#f4f4f4", bottom="#2d3350", h=1.0),
 "carter": dict(skin="#e0b394", hair="#6b4426", style="curly", top="#7b5a8a", under="#f1efe9", bottom="#33343c", glasses=True, h=0.99),
}

class Person:
    def __init__(self, key, loc=(0, 0, 0), yaw=0.0, seated=False, name=None, scale=1.0):
        sp = SPECS[key]; self.key = key; n = name or key; self.sp = sp
        self.rng = random.Random(hash(key) % 1000)
        skin = mat(f"{n}_skin", sp["skin"], 0.55); skin2 = mat(f"{n}_skin2", sp["skin"], 0.55)
        dark = mat("eyeblack", "#120d0b", 0.3); white = mat("eyewhite", "#f6f3ee", 0.25)
        hair = mat(f"{n}_hair", sp["hair"], 0.7); top = mat(f"{n}_top", sp["top"], 0.75)
        bot = mat(f"{n}_bot", sp["bottom"], 0.8); shoe = mat("shoe", "#f2f2f2" if key in ("vishnu", "arjun") else "#2b2522", 0.5)
        lip = mat("mouth", "#5a1d1a", 0.4)
        self.root = empty(n + "_root", loc, (0, 0, yaw)); self.root.scale = (scale * sp["h"],) * 3
        self.seated = seated
        R = self.root
        self.spine = empty(n + "_spine", (0, 0, 0.92), parent=R)
        sp_ = self.spine
        # torso (chunky bevelled boxes, flat shaded like the reference)
        BX = lambda nm, loc, sc, m, par, bv=0.03, rot=(0, 0, 0): prim("box", nm, loc, sc, rot, m, par, bevel=bv)
        BX(n + "_chest", (0, 0, 0.18), (0.54, 0.3, 0.52), top, sp_, 0.05)
        BX(n + "_belly", (0, 0, -0.1), (0.5, 0.28, 0.3), top, sp_, 0.05)
        if sp.get("under") and key in ("mama", "arjun", "carter"):
            BX(n + "_under", (0, -0.155, 0.36), (0.16, 0.02, 0.2), mat(n + "_underm", sp["under"], 0.7), sp_, 0.01)
        if sp.get("hood"):
            BX(n + "_hood", (0, 0.1, 0.4), (0.4, 0.14, 0.14), top, sp_, 0.05)
            BX(n + "_pocket", (0, -0.16, -0.02), (0.3, 0.04, 0.14), top, sp_, 0.02)
            self.strings = [prim("box", n + f"_str{i}", (x, -0.17, 0.3), (0.018, 0.018, 0.2), m=mat("string", "#f1ede4"), parent=sp_) for i, x in enumerate((-0.07, 0.07))]
        if key == "mama" and sp.get("apron"):
            BX(n + "_apron", (0, -0.16, 0.0), (0.4, 0.03, 0.55), mat("apron", "#f3ead7"), sp_, 0.01)
        if key == "carter":
            BX(n + "_lapel", (0, -0.155, 0.34), (0.1, 0.02, 0.24), mat("lapel", "#5f4570"), sp_, 0.01)
        BX(n + "_neck", (0, 0, 0.5), (0.13, 0.13, 0.12), skin, sp_, 0.01)
        self.throat = prim("sphere", n + "_throat", (0, -0.075, 0.5), (0.03, 0.03, 0.04), m=skin2, parent=sp_)
        # head
        self.head = empty(n + "_head", (0, 0, 0.56), parent=sp_); self.head.scale = (1.0, 1.0, 1.0)
        H = self.head
        BX(n + "_skull", (0, 0, 0.16), (0.42, 0.37, 0.42), skin, H, 0.05)
        BX(n + "_nose", (0, -0.2, 0.1), (0.05, 0.05, 0.07), skin2, H, 0.01)
        for sx in (-1, 1):
            BX(n + "_ear", (sx * 0.225, 0.0, 0.14), (0.04, 0.07, 0.12), skin2, H, 0.01)
            if sp.get("earrings"):
                prim("sphere", n + "_stud", (sx * 0.25, -0.01, 0.07), (0.016, 0.016, 0.016), m=mat("gold", "#d6a935", 0.25, metal=1), parent=H)
        # eyes: dark rectangles with a white glint (reference style)
        self.eyes, self.pupils, self.lids, self.brows = [], [], [], []
        for sx in (-1, 1):
            ew = prim("box", n + "_eye", (sx * 0.1, -0.188, 0.17), (0.05, 0.02, 0.08), m=dark, parent=H)
            pu = prim("box", n + "_glint", (0, 0, 0), (0.016, 0.022, 0.026), m=mat("glint", "#ffffff", 0.1, emit=3), parent=H)
            lid = prim("box", n + "_lid", (sx * 0.1, -0.196, 0.17), (0.062, 0.012, 0.001), m=skin, parent=H)
            br = prim("box", n + "_brow", (sx * 0.1, -0.19, 0.255), (0.09, 0.02, 0.02), m=hair, parent=H, bevel=0.006)
            self.eyes.append(ew); self.pupils.append(pu); self.lids.append(lid); self.brows.append(br)
        self.mouth = prim("box", n + "_mouth", (0, -0.19, 0.03), (0.1, 0.012, 0.012), m=lip, parent=H)
        self.cheeks = [prim("box", n + "_cheek", (sx * 0.13, -0.186, 0.08), (0.001, 0.001, 0.001), m=mat(n + "_blush", "#c86a5e", 0.6), parent=H) for sx in (-1, 1)]
        if sp.get("glasses"):
            gm = mat("glasses", "#0e0e10", 0.3)
            for sx in (-1, 1):
                cx = sx * 0.1; z0 = 0.17
                for dx, dz, w, h in ((0, 0.062, 0.14, 0.014), (0, -0.062, 0.14, 0.014), (-0.07, 0, 0.014, 0.13), (0.07, 0, 0.014, 0.13)):
                    prim("box", n + "_gl", (cx + dx, -0.2, z0 + dz), (w, 0.012, h), m=gm, parent=H)
            prim("box", n + "_bridge", (0, -0.2, 0.19), (0.05, 0.012, 0.014), m=gm, parent=H)
        # hair (flat chunky slabs)
        st = sp["style"]
        BX(n + "_hair_top", (0, 0.0, 0.4), (0.47, 0.41, 0.12), hair, H, 0.04)
        BX(n + "_hair_back", (0, 0.13, 0.22), (0.45, 0.14, 0.34), hair, H, 0.04)
        for sx in (-1, 1): BX(n + "_hair_side", (sx * 0.23, 0.06, 0.28), (0.05, 0.26, 0.2), hair, H, 0.02)
        if st == "messy":
            BX(n + "_fringe", (0.02, -0.17, 0.36), (0.36, 0.1, 0.1), hair, H, 0.03, (0.0, 0.0, 0.08))
            self.cowlick = BX(n + "_cowlick", (0.07, -0.12, 0.49), (0.1, 0.08, 0.1), hair, H, 0.02, (0.4, 0.0, -0.4))
            BX(n + "_tuft", (-0.1, -0.05, 0.5), (0.1, 0.08, 0.08), hair, H, 0.02, (0, 0, 0.5))
        elif st == "bun":
            self.bun = BX(n + "_bun", (0, 0.24, 0.42), (0.17, 0.17, 0.17), hair, H, 0.05)
            BX(n + "_fringe", (0, -0.17, 0.35), (0.4, 0.08, 0.1), hair, H, 0.03)
        elif st == "short":
            BX(n + "_fringe", (0, -0.17, 0.36), (0.42, 0.08, 0.09), hair, H, 0.03)
            BX(n + "_quiff", (0.04, -0.12, 0.5), (0.26, 0.14, 0.08), hair, H, 0.03, (0.2, 0, 0.1))
        elif st == "curly":
            for i in range(14):
                x = self.rng.uniform(-0.22, 0.22); y = self.rng.uniform(-0.1, 0.2); z = self.rng.uniform(0.36, 0.5)
                BX(n + f"_curl{i}", (x, y, z), (0.09, 0.09, 0.09), hair, H, 0.03, (self.rng.random(), self.rng.random(), self.rng.random()))
            BX(n + "_fringe", (0, -0.17, 0.35), (0.42, 0.08, 0.1), hair, H, 0.03)
        # arms
        self.sh, self.el = [], []
        for sx in (-1, 1):
            shd = empty(n + "_shoulder", (sx * 0.34, 0, 0.36), parent=sp_)
            BX(n + "_deltoid", (0, 0, 0), (0.16, 0.16, 0.16), top, shd, 0.04)
            BX(n + "_uarm", (0, 0, -0.14), (0.13, 0.13, 0.3), top, shd, 0.03)
            elb = empty(n + "_elbow", (0, 0, -0.28), parent=shd)
            BX(n + "_elbowj", (0, 0, 0), (0.125, 0.125, 0.12), top, elb, 0.03)
            BX(n + "_farm", (0, 0, -0.13), (0.115, 0.115, 0.26), top if key != "mama" else skin, elb, 0.03)
            BX(n + "_hand", (0, 0, -0.29), (0.12, 0.1, 0.12), skin, elb, 0.03)
            self.sh.append(shd); self.el.append(elb)
        # legs
        self.legs = []
        for sx in (-1, 1):
            hp = empty(n + "_hip", (sx * 0.12, 0, -0.22), parent=sp_)
            BX(n + "_thigh", (0, 0, -0.2), (0.16, 0.16, 0.42), bot, hp, 0.03)
            kn = empty(n + "_knee", (0, 0, -0.41), parent=hp)
            BX(n + "_shin", (0, 0, -0.21), (0.14, 0.14, 0.4), bot, kn, 0.03)
            BX(n + "_shoe", (0, -0.05, -0.45), (0.16, 0.28, 0.1), shoe, kn, 0.03)
            self.legs.append(hp); self.knees = getattr(self, "knees", []) + [kn]
        if key == "mama":
            prim("box", n + "_skirt", (0, 0, -0.3), (0.56, 0.32, 0.5), m=bot, parent=sp_, bevel=0.05)
        if key == "vishnu":
            prim("box", n + "_bag", (0, 0.22, 0.15), (0.38, 0.14, 0.5), m=mat("bag", "#c8645a", 0.6), parent=sp_, bevel=0.04)
            for sx in (-1, 1): prim("box", n + "_strap", (sx * 0.15, -0.16, 0.25), (0.05, 0.03, 0.4), m=mat("strap", "#9c453d"), parent=sp_)
        self.root.location.z = loc[2] - (0.30 if seated else 0.0) + 0.0
        self.base_z = self.root.location.z
        self._blink = []; t = self.rng.uniform(0.6, 1.6)
        while t < 20: self._blink.append(t); t += self.rng.uniform(2.0, 3.0)
        self.seed = self.rng.uniform(0, 6)

    def blink_amt(self, t):
        for b in self._blink:
            x = (t - b) / 0.17
            if 0 <= x <= 1: return 1 - abs(2 * x - 1)
        return 0.0

    def mouth_amt(self, t, words):
        """open/close at ~7 Hz only while one of this character's words is being spoken"""
        for w in words:
            if w["start"] - 0.02 <= t <= w["end"] + 0.06:
                return 0.45 + 0.55 * abs(math.sin(2 * math.pi * 3.5 * t + self.seed)) * (0.7 + 0.3 * math.sin(t * 9))
        return 0.0

    def pose(self, t, talk=0.0, smile=0.0, brows=(0, 0, 0, 0), look=(0, 0), eyes_wide=0.0, blink=None,
             arm_l=(0, 0, 0), arm_r=(0, 0, 0), lean=0.0, head=(0, 0, 0), bob=0.0, shrug=0.0, offset=(0, 0, 0), gulp=0.0):
        """brows=(raise_l, raise_r, tilt_l, tilt_r) tilt>0 = worried; head=(pitch,yaw,roll) rad
        arm=(forward_raise, outward_roll, elbow_bend) rad"""
        br = self.blink_amt(t) if blink is None else blink
        s = self.seed
        breathe = 0.008 * math.sin(t * 2.2 + s)
        R = self.root
        R.location = (R.location.x, R.location.y, self.base_z)  # keep placement
        self.spine.location.z = 0.92 + breathe + bob
        self.spine.location.x = offset[0]; self.spine.location.y = offset[1]
        self.spine.rotation_euler = (lean, 0, 0.02 * math.sin(t * 1.3 + s))
        self.head.rotation_euler = (head[0] + 0.02 * math.sin(t * 1.7 + s), head[1] + 0.03 * math.sin(t * 1.1 + s), head[2])
        self.head.location.z = 0.56
        # face
        m = clamp(talk)
        self.mouth.scale = (0.1 * (1 + 0.5 * smile) * (1 - 0.25 * m), 0.012, 0.012 + 0.07 * m + 0.012 * smile)
        self.mouth.location.z = 0.03 - 0.03 * m
        for c in self.cheeks:
            k = clamp(smile); c.scale = (0.001 + 0.06 * k, 0.012 * k + 0.001, 0.001 + 0.04 * k)
        self.throat.scale = (0.03 * (1 + 0.8 * gulp), 0.03 * (1 + 0.5 * gulp), 0.04 * (1 + 1.2 * gulp))
        self.throat.location.z = 0.5 - 0.05 * gulp
        for i, sx in enumerate((-1, 1)):
            k = 1 + 0.3 * eyes_wide
            lx, lz = clamp(look[0], -1, 1) * 0.014, clamp(look[1], -1, 1) * 0.016
            self.eyes[i].scale = (0.05 * k, 0.02, 0.08 * k); self.eyes[i].location = (sx * 0.1 + lx * 0.5, -0.188, 0.17 + lz * 0.5)
            self.pupils[i].location = (sx * 0.1 + lx + 0.012, -0.2, 0.17 + lz + 0.022 * k)
            self.lids[i].scale = (0.064 * k, 0.012, max(0.001, 0.09 * k * br)); self.lids[i].location = (sx * 0.1, -0.198, 0.17 + 0.045 * k - 0.045 * k * br)
            raise_ = brows[i]; tilt = brows[2 + i]
            self.brows[i].location.z = 0.255 + 0.04 * raise_ + 0.015 * eyes_wide
            self.brows[i].rotation_euler = (0, (-tilt * 0.55) if sx < 0 else (tilt * 0.55), 0)
        # arms
        for i, (a, sx) in enumerate(((arm_l, -1), (arm_r, 1))):
            self.sh[i].rotation_euler = (-a[0], 0, sx * a[1] * -1) if False else (-a[0], 0, -sx * a[1])
            self.sh[i].location.z = 0.36 + 0.04 * shrug
            self.el[i].rotation_euler = (-a[2], 0, 0)
        if hasattr(self, "strings"):
            for j, st_ in enumerate(self.strings):
                st_.rotation_euler = (0.1 * math.sin(t * 3 + j) + lean * 0.5, 0, 0.1 * math.sin(t * 2.3 + j))
        if hasattr(self, "bun"): self.bun.location.y = 0.24 + 0.01 * math.sin(t * 2)
        for sx, hp in zip((-1, 1), self.legs):
            hp.rotation_euler = (-1.5 if self.seated else 0, 0, 0)
            self.knees[0 if sx < 0 else 1].rotation_euler = (1.5 if self.seated else 0, 0, 0)
            if self.seated:
                hp.location = (sx * 0.12, -0.25, -0.22)
