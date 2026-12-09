import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "shared"))
from kit import *

def build(shot):
    set_world("#f3e6d3", 0.35); std_lights()
    d = kitchen()
    c = {"d": d}
    c["mama"] = Person("mama", (0.55, 0.9, 0.0), -2.4, seated=True, name="mama")
    c["vish"] = Person("vishnu", (-0.6, 0.9, 0.0), -0.8, seated=True, name="vishnu")
    # plates on table
    c["plate"] = Plate((0, 0.95, 0.81), 1.0)
    c["bag"] = trashbag((1.5, 0.3, 0))
    mt = shot["lines"] if "lines" in shot else []
    c["cam"] = Cam([(0, (0.1, -2.3, 1.55), (0.0, 1.0, 1.25), 38), (7.3, (0.0, -2.0, 1.5), (0.0, 1.0, 1.25), 44)],
                   punches=[(2.4, 0.5), (5.6, 0.5)], shakes=[(2.6, 0.012), (5.7, 0.016)], fstop=2.8)
    c["mw"] = words_of(shot, "MAMA")
    return c

def animate(c, t, shot):
    mt = c["mw"]; m = c["mama"].mouth_amt(t, mt)
    c["mama"].pose(t, talk=m, brows=(0.1, 0.1, -0.4, -0.4), look=(-0.5, 0), arm_r=(0.9, 0.3, 1.0), head=(0.0, 0.1, 0.0))
    c["vish"].pose(t, talk=0, brows=(0.6, 0.6, 0.8, 0.8), look=(0.7, 0), head=(0.1, -0.2, 0.0), eyes_wide=0.5)
    c["d"]["pot"].pose(t); c["plate"].pose(t)
    setpop(c["bag"], popf(t, 5.6, 0.25)); c["cam"].apply(t)

if __name__ == "__main__": main(4, build, animate)
