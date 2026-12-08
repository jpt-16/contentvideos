"""Room shells. living_room = shots 1-2 (day). bedroom = shots 3-7 (night / lamp-lit)."""
import math
from . import core as C, props as P, lights as L, ui_textures as U

def M(n, h, r=0.8): return C.mat(n, h, r)

def _color_pops():
    # cushions on the couch ends, potted plant, pennant garland, colourful book spines, framed pictures
    for x, col, rz in ((-0.95, '#ff6b6b', 12), (0.95, '#7b61ff', -12), (-0.8, '#ffd23f', -8)):
        C.box('cushion', (0.34, 0.12, 0.34), (x, 2.12, 0.62), M('cushion', col, .9), 0.05, rot=(-12, 0, rz), seg=3)
    C.cylinder('pot', 0.17, 0.3, (3.2, 2.2, 0.15), M('pot', '#e5484d', .7))
    for i, (dx, dz, r) in enumerate(((0, 0.55, 0.2), (-0.12, 0.75, 0.17), (0.12, 0.8, 0.17), (0, 1.0, 0.15))):
        C.sphere('leaf%d' % i, r, (3.2 + dx, 2.2, 0.3 + dz), M('leaf', '#2fbf71', .8))
    cols = ['#ff595e', '#ffca3a', '#8ac926', '#1982c4', '#6a4c93', '#ff924c']
    for i in range(14):                                  # pennant garland along the back wall
        x = -2.6 + i * 0.4; z = 2.55 - 0.12 * math.sin(i / 13 * math.pi)
        C.box('flag', (0.22, 0.012, 0.26), (x, 2.975, z), M('flag%d' % (i % 6), cols[i % 6], .8), 0.008, rot=(0, 0, 45))
    P.poster((-2.9, 2.99, 2.1), (0.4, 0.5), ('#ff6b6b', '#ffd23f', '#7b61ff'))

def living_room(build, table_y=0.7):
    L.day_rig()
    C.box('floor', (14, 16, 0.1), (0, -2, -0.05), M('floor', '#e8b27a', .55), 0)
    C.box('backwall', (14, 0.1, 3.0), (0, 3.05, 1.5), M('wall', '#ffe2b0', .95), 0)
    C.box('wainscot', (14, 0.04, 1.05), (0, 2.985, 0.6), M('wainscot', '#4fc3d9', .9), 0)
    C.box('wainscot_cap', (14, 0.06, 0.06), (0, 2.975, 1.15), M('wcap', '#fff3dd', .6), .01)
    C.box('leftwall', (0.1, 16, 3.0), (-4.0, -2, 1.5), M('wall2', '#ffc2b0', .95), 0)
    C.box('rightwall', (0.1, 16, 3.0), (4.0, -2, 1.5), M('wall3', '#ffc2b0', .95), 0)
    C.box('trim', (14, 0.06, 0.12), (0, 2.99, 0.06), M('trim', '#fff3dd', .6), .01)
    C.box('ceiling', (14, 16, 0.1), (0, -2, 3.05), M('ceil', '#fff6e8', .95), 0)
    P.window((-1.9, 3.0, 1.75))
    _color_pops()
    P.couch((0, 2.3, 0))
    P.coffee_table((0, table_y, 0))
    P.rug((0, 1.2, 0), 3.4, 2.6, '#ff9d76')
    C.box('rug_in', (2.8, 2.0, 0.012), (0, 1.2, 0.016), M('rug2', '#ffd166', .95), .004)
    C.box('rug_in2', (2.2, 1.4, 0.012), (0, 1.2, 0.022), M('rug3', '#06a77d', .95), .004)
    P.poster((-0.6, 2.99, 2.0), (0.45, 0.6), ('#f4b942', '#e5484d', '#14b8a6'))
    P.shelf((-3.1, 2.8, 1.5), 1.0)
    P.lamp((3.0, 2.5, 0.5), strength=45)
    C.box('sidetable', (0.5, 0.5, 0.5), (3.0, 2.5, 0.25), M('wood', '#c99b6d', .55), .02)
    cal = U.calendar_png()
    p = U.write_still(build, 'calendar', cal)
    P.decal('calendar', p, 0.5, 0.58, (1.2, 2.985, 1.85), 1.0)
    P.poster((2.3, 2.99, 1.7), (0.5, 0.35), ('#14b8a6', '#f4f1ea', '#f4b942'))

def bedroom(build, night=True):
    if night: L.night_rig()
    else: L.day_rig()
    wallc = '#1d2340' if night else '#b9c6ee'
    C.box('floor', (14, 16, 0.1), (0, -2, -0.05), M('floor', '#6b5a50' if night else '#d9b48a', .6), 0)
    C.box('backwall', (14, 0.1, 3.0), (0, 3.05, 1.5), M('wall', wallc, .95), 0)
    C.box('leftwall', (0.1, 16, 3.0), (-3.0, -2, 1.5), M('wall2', '#232b52' if night else '#aebbe6', .95), 0)
    C.box('rightwall', (0.1, 16, 3.0), (3.0, -2, 1.5), M('wall3', '#232b52' if night else '#aebbe6', .95), 0)
    C.box('trim', (14, 0.06, 0.12), (0, 2.99, 0.06), M('trim', '#3a4270' if night else '#f4f1ea', .6), .01)
    C.box('ceiling', (14, 16, 0.1), (0, -2, 3.05), M('ceil', '#2a3260' if night else '#efe9df', .95), 0)
    P.desk((0.3, 1.75, 0), 1.8)
    P.window((-1.6, 3.0, 1.9), day=not night)
    P.bed((-2.1, 1.9, 0), 1.2, 1.8)
    P.poster((1.6, 2.99, 2.1), (0.5, 0.65), ('#14b8a6', '#f4b942', '#e5484d'))
    P.poster((2.3, 2.99, 1.7), (0.4, 0.5), ('#8b7bd8', '#f4f1ea', '#f4b942'))
    P.shelf((1.9, 2.82, 1.2), 0.9)
    P.rug((0.2, 0.9, 0), 2.6, 2.0, '#3a4270' if night else '#e9dcc3')
    P.lamp((1.05, 1.85, 0.77), True, '#f6c667', 30 if night else 20)
    P.chair((0.3, 2.4, 0), 0)
