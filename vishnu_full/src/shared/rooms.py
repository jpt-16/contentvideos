"""The three sets. Each returns a dict of useful objects. Camera looks along +Y from negative Y."""
import math
from lib import *
from food import *

def T(name): return os.path.join(TEX, name)
BX = lambda nm, loc, sc, col, rough=0.7, bevel=0.02, rot=(0, 0, 0), parent=None: prim("box", nm, loc, sc, rot, mat("m_" + col + str(rough), col, rough), parent, bevel=bevel)

def floor_wall(wall="#e6d3bd", floor="#d6a56c", w=9, depth=3.4, floor_rough=0.6):
    prim("plane", "floor", (0, 0, 0), (w, 12, 1), m=mat("floor" + floor, floor, floor_rough))
    BX("backwall", (0, depth + 0.1, 2.5), (w, 0.2, 5.0), wall, 0.9, 0)
    BX("sidewallL", (-w / 2 + 0.1, 1.2, 2.5), (0.2, 6, 5.0), wall, 0.9, 0)
    BX("sidewallR", (w / 2 - 0.1, 1.2, 2.5), (0.2, 6, 5.0), wall, 0.9, 0)
    BX("baseboard", (0, depth - 0.02, 0.06), (w, 0.04, 0.12), "#ffffff", 0.6, 0)

def window(loc, tex, w=1.3, h=0.95):
    x, y, z = loc
    imgplane(T(tex), w, h, (x, y - 0.0, z), name="window")
    for dx, dz, sw, sh in ((0, h / 2 + 0.04, w + 0.16, 0.08), (0, -h / 2 - 0.04, w + 0.16, 0.08), (-w / 2 - 0.04, 0, 0.08, h), (w / 2 + 0.04, 0, 0.08, h), (0, 0, 0.05, h), (0, 0, w, 0.05)):
        BX("wframe", (x + dx, y - 0.03, z + dz), (sw, 0.06, sh), "#ffffff", 0.5, 0.01)

def kitchen(table=True):
    floor_wall("#ead6bd", "#cf9c62")
    d = {}
    window((-0.2, 3.18, 1.7), "street.png")
    # fridge + magnets + family photo
    BX("fridge", (-2.1, 2.8, 0.95), (0.95, 0.75, 1.9), "#e8ecef", 0.35, 0.04)
    BX("fridge_line", (-2.1, 2.42, 1.3), (0.95, 0.02, 0.02), "#9aa0a8", 0.4, 0)
    BX("handle", (-1.7, 2.4, 1.25), (0.04, 0.04, 0.4), "#9aa0a8", 0.3, 0.01)
    imgplane(T("family_photo.png"), 0.34, 0.26, (-2.2, 2.4, 1.5), name="photo")
    for i, (x, z, c) in enumerate(((-2.45, 1.65, "#e8833a"), (-2.0, 1.7, "#3b6fb6"), (-2.3, 1.2, "#5f8f6a"), (-1.9, 1.15, "#d9534f"))):
        BX("magnet", (x, 2.4, z), (0.07, 0.03, 0.07), c, 0.4, 0.01)
    imgplane(T("blank.png"), 0.22, 0.28, (-2.45, 2.395, 1.5), name="note")
    # counter + stove + shelf
    BX("counter", (1.35, 2.85, 0.45), (2.6, 0.7, 0.9), "#f2efe9", 0.5, 0.02)
    BX("counter_top", (1.35, 2.85, 0.92), (2.7, 0.76, 0.05), "#8a6a4b", 0.5, 0.01)
    BX("stove", (1.2, 2.85, 0.96), (0.8, 0.62, 0.04), "#25262b", 0.3, 0.01)
    for bx, by in ((1.0, 2.7), (1.4, 2.7), (1.0, 3.0), (1.4, 3.0)): prim("cyl", "burner", (bx, by, 0.99), (0.1, 0.1, 0.01), m=mat("burner", "#4a4b52", 0.3))
    BX("backsplash", (1.35, 3.17, 1.35), (2.7, 0.04, 0.6), "#f7f4ee", 0.3, 0.01)
    BX("shelf", (1.5, 3.02, 1.9), (2.0, 0.28, 0.05), "#8a6a4b", 0.5, 0.01)
    for i, c in enumerate(("#c8453a", "#e0a82e", "#5a8f4a", "#a35a2e", "#d98a3a")):
        prim("cyl", "tin", (0.7 + i * 0.26, 3.02, 2.0), (0.07, 0.07, 0.16), m=mat("tin" + c, c, 0.4, metal=0.4), seg=16)
    for i in range(3): prim("cyl", "tiffin", (2.15, 3.02, 2.0 + 0.0 + i * 0.001 + (i * 0.0)), (0.1, 0.1, 0.05), m=mat("tiffin", "#c5c9d0", 0.25, metal=0.9), seg=24).location.z = 1.95 + i * 0.07
    prim("cyl", "tiffin_lid", (2.15, 3.02, 2.17), (0.08, 0.08, 0.04), m=mat("tiffin", "#c5c9d0", 0.25, metal=0.9), seg=24)
    imgplane(T("towel.png"), 0.28, 0.4, (2.1, 2.5, 0.72), name="towel")
    d["pot"] = CurryPot((1.2, 2.85, 0.98), 1.0)
    if table:
        BX("table_top", (0, 1.15, 0.77), (2.4, 1.05, 0.07), "#b5814f", 0.45, 0.02)
        for sx in (-1, 1):
            for sy in (-1, 1): BX("tleg", (sx * 1.08, 1.15 + sy * 0.4, 0.37), (0.08, 0.08, 0.74), "#8f6339", 0.5, 0.01)
        for cx, cy in ((-0.6, 0.9), (0.55, 0.9)):
            BX("seat", (cx, cy, 0.42), (0.45, 0.45, 0.06), "#a8734f", 0.5, 0.02)
            for lx in (-0.18, 0.18):
                for ly in (-0.18, 0.18): BX("cleg", (cx + lx, cy + ly, 0.2), (0.04, 0.04, 0.4), "#8f6339", 0.5, 0)
        BX("runner", (0, 1.15, 0.81), (2.0, 0.3, 0.01), "#c8453a", 0.7, 0)
    return d

def classroom():
    floor_wall("#dfe6d8", "#c9b79c", depth=3.6)
    d = {}
    BX("board_frame", (-0.3, 3.55, 1.65), (3.3, 0.06, 1.35), "#7a5a3a", 0.5, 0.02)
    BX("board", (-0.3, 3.5, 1.65), (3.15, 0.04, 1.2), "#2f5d4a", 0.9, 0)
    BX("tray", (-0.3, 3.45, 1.0), (3.0, 0.1, 0.05), "#7a5a3a", 0.5, 0.01)
    imgplane(T("flag.png"), 0.8, 0.52, (2.3, 3.45, 1.9), name="flag"); BX("pole", (2.3, 3.45, 1.25), (0.03, 0.03, 2.4), "#c9a24a", 0.3, 0)
    # clock
    prim("cyl", "clock", (-2.3, 3.47, 2.3), (0.22, 0.22, 0.03), (math.pi / 2, 0, 0), mat("clockr", "#d9605a", 0.4), seg=32)
    prim("cyl", "clockf", (-2.3, 3.45, 2.3), (0.19, 0.19, 0.03), (math.pi / 2, 0, 0), mat("clockf", "#f4f4f4", 0.3), seg=32)
    BX("clockh1", (-2.3, 3.43, 2.34), (0.016, 0.01, 0.12), "#222222", 0.4, 0); BX("clockh2", (-2.26, 3.43, 2.3), (0.1, 0.01, 0.016), "#222222", 0.4, 0)
    # door w/ lockers
    BX("door", (-3.3, 2.6, 1.0), (0.1, 1.0, 2.0), "#a87b4e", 0.6, 0.02)
    for i in range(5): BX("locker", (-3.9 + 0.0, 0.2 + i * 0.5, 1.0), (0.1, 0.46, 1.8), ("#4a79b5", "#3b6a9e")[i % 2], 0.4, 0.01)
    # desks
    for dx in (-1.6, 0.0, 1.6):
        BX("desk", (dx, 1.0, 0.72), (0.9, 0.6, 0.05), "#c9a26a", 0.5, 0.01)
        for sx in (-1, 1): BX("dleg", (dx + sx * 0.4, 1.0, 0.36), (0.04, 0.04, 0.72), "#6b6f78", 0.3, 0)
    BX("teacher_desk", (1.9, 2.8, 0.76), (1.1, 0.6, 0.06), "#9a6c3e", 0.5, 0.01)
    return d

def bedroom():
    floor_wall("#7c8fb5", "#8e6c4c", w=7, depth=3.2, floor_rough=0.7)
    d = {}
    window((0.0, 3.18, 1.9), "night.png", 1.5, 1.0)
    imgplane(T("poster1.png"), 0.5, 0.7, (-1.8, 3.17, 1.8), name="poster1"); imgplane(T("poster2.png"), 0.5, 0.7, (1.8, 3.17, 1.7), name="poster2")
    BX("desk", (0.2, 2.3, 0.74), (2.2, 0.9, 0.06), "#b98a58", 0.5, 0.02)
    for sx in (-1, 1): BX("dleg", (0.2 + sx * 1.0, 2.3, 0.36), (0.08, 0.8, 0.72), "#8f6339", 0.5, 0.01)
    BX("bed", (-2.0, 1.8, 0.3), (1.2, 2.2, 0.6), "#d9755f", 0.8, 0.05)
    BX("shelf", (-1.6, 3.05, 1.4), (1.1, 0.25, 0.05), "#8f6339", 0.5, 0.01)
    for i, c in enumerate(("#e0a82e", "#5a8f4a", "#c8453a", "#3b6fb6")): BX("book", (-1.95 + i * 0.12, 3.05, 1.5), (0.09, 0.18, 0.28), c, 0.6, 0.01)
    # lamp
    BX("lampbase", (1.0, 2.55, 0.8), (0.18, 0.18, 0.03), "#2c2c34", 0.4, 0.01); BX("lamparm", (1.0, 2.55, 1.05), (0.03, 0.03, 0.5), "#2c2c34", 0.4, 0)
    prim("cone", "lampshade", (1.0, 2.5, 1.3), (0.17, 0.17, 0.16), m=mat("lampshade", "#f2c46a", 0.5, emit=1.2), seg=20, r2=0.07)
    d["lamp"] = light("POINT", (1.0, 2.35, 1.2), 70, "#ffd9a0", name="lamplight")
    return d

def laptop(loc, yaw=0.0, screen=None, w=0.6):
    """returns dict(root, screen_obj). screen faces -Y rotated by yaw."""
    R = empty("laptop", loc, (0, 0, yaw))
    BX("lbase", (0, 0, 0.01), (w, 0.4, 0.02), "#c9cdd3", 0.3, 0.01, parent=R)
    lid = empty("lid", (0, 0.2, 0.02), (-0.15, 0, 0), R)
    BX("lback", (0, 0, 0.17), (w, 0.015, 0.34), "#c9cdd3", 0.3, 0.01, parent=lid)
    BX("lbezel", (0, -0.01, 0.17), (w - 0.02, 0.005, 0.32), "#1c1d22", 0.4, 0, parent=lid)
    scr = imgplane(T(screen), w - 0.05, 0.3, (0, -0.016, 0.17), parent=lid, strength=1.0, name="screen") if screen else None
    return {"root": R, "lid": lid, "screen": scr}

def set_screen(scr, tex):
    scr.data.materials.clear(); scr.data.materials.append(img_mat(T(tex), 1.0, name=tex))
