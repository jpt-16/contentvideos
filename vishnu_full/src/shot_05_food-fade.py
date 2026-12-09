import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "shared"))
from kit import *

def build(shot):
    set_world("#f3e6d3", 0.35); std_lights()
    d = kitchen(); c = {"d": d}
    R = lambda: gmat("g" + str(random.random()), "#ffffff")
    def hm(col): 
        m, hs = gmat("gd" + str(random.random()), col); return (m, hs)
    c["naan"] = Naan((-0.7, 1.0, 0.82), 1.2, hm(GOLD)); c["rice"] = RiceBowl((-0.2, 1.1, 0.8), 1.0, hm("#fbfaf4"))
    c["sam"] = Samosas((0.35, 1.0, 0.8), 1.0, hm("#d79b3b")); c["chai"] = Chai((0.8, 1.1, 0.8), 1.0, hm("#c08a52"))
    c["cam"] = Cam([(0, (0.0, -1.5, 1.5), (0.0, 1.0, 0.9), 40), (3.0, (0.0, -1.1, 1.35), (0.0, 1.0, 0.9), 40)], punches=[(1.8, 0.5)], shakes=[], fstop=2.8)
    return c
def animate(c, t, shot):
    c["naan"].pose(t, puff=0.5 + 0.5 * math.sin(t * 3)); c["rice"].pose(t); c["sam"].pose(t); c["chai"].pose(t); c["d"]["pot"].pose(t)
    for i, k in enumerate(("naan", "rice", "sam", "chai")): fade(c[k], ease_io(prog(t, 0.3 + i * 0.6, 0.9 + i * 0.6)))
    c["cam"].apply(t)
if __name__ == "__main__": main(5, build, animate)
