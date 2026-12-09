import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "shared"))
from kit import *

def build(shot):
    set_world("#f3e6d3", 0.35); std_lights()
    d = kitchen(); c = {"d": d}
    c["vish"] = Person("vishnu", (-0.6, 0.9, 0), -0.7, seated=True, name="vishnu")
    c["mama"] = Person("mama", (0.55, 0.9, 0), -2.5, seated=True, name="mama")
    c["paper"] = imgplane(os.path.join(TEX, "paper_grade.png"), 0.3, 0.4, (-0.3, 0.7, 1.05), rot=(math.pi / 2, 0, 0), name="paper")
    c["cam"] = Cam([(0, (0.0, -2.5, 1.5), (0.0, 1.0, 1.25), 36), (6.3, (0.0, -1.8, 1.45), (0.0, 1.0, 1.25), 44)], punches=[(2.0, 0.5)], fstop=2.8)
    c["nw"] = words_of(shot, "NARRATOR"); c["d"]["pot"].pose(0); return c
def animate(c, t, shot):
    k = ease_io(prog(t, 0.8, 2.2))
    c["vish"].pose(t, brows=(0.3, 0.3, 0.6, 0.6), look=(0.8, 0), arm_r=(1.4 * k, 0.1, 0.4), head=(0.05, -0.1, 0), smile=0.2)
    c["mama"].pose(t, brows=(0.2 * k, 0.2 * k, 0, 0), look=(-0.7, 0), arm_l=(1.2 * k, 0.2, 0.5), head=(0.1 * k, 0.1, 0))
    c["paper"].location = (-0.3 + 0.45 * k, 0.8 - 0.1 * k, 1.1 + 0.05 * math.sin(k * 3)); c["paper"].rotation_euler.z = 0.3 * k
    c["d"]["pot"].pose(t); c["cam"].apply(t)
if __name__ == "__main__": main(11, build, animate)
