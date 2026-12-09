import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "shared"))
from kit import *

def build(shot):
    set_world("#f3e6d3", 0.35); std_lights()
    d = kitchen(); c = {"d": d}
    c["vish"] = Person("vishnu", (-0.6, 0.9, 0), -0.6, seated=True, name="vishnu")
    c["mama"] = Person("mama", (0.55, 0.9, 0), -2.5, seated=True, name="mama")
    c["plate"] = Plate((0, 0.95, 0.81), 1.0)
    c["n94"] = num3d("94", (0.0, 1.0, 2.2), 0.9); c["bag"] = trashbag((1.5, 0.3, 0))
    c["cam"] = Cam([(0, (0.0, -2.9, 1.5), (0.0, 1.0, 1.3), 32), (6.7, (0.0, -2.1, 1.45), (0.0, 1.0, 1.35), 40)],
                   punches=[(3.2, 0.5)], shakes=[(3.3, 0.014)], fstop=2.8)
    c["nw"] = words_of(shot, "NARRATOR"); return c
def animate(c, t, shot):
    c["vish"].pose(t, brows=(0.4, 0.4, 0.9, 0.9), look=(0.6, 0), head=(0.1, -0.1, 0), eyes_wide=0.4)
    c["mama"].pose(t, brows=(0, 0, -0.5, -0.5), look=(-0.4, 0), arm_l=(1.2, 0.2, 1.6), arm_r=(1.2, 0.2, 1.6), head=(0, 0.1, 0))
    c["d"]["pot"].pose(t); c["plate"].pose(t)
    setpop(c["n94"], popf(t, 3.3, 0.25)); c["n94"].rotation_euler.z = 0.1 * math.sin(t * 8)
    setpop(c["bag"], popf(t, 5.2, 0.25))
    c["cam"].apply(t)
if __name__ == "__main__": main(1, build, animate)
