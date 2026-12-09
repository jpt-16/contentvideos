import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "shared"))
from kit import *

def build(shot):
    set_world("#2b3455", 0.12); light("AREA", (0.2, -1.5, 2.8), 260, "#cfe0ff", 3, target=(0, 2.0, 1.0), name="mon")
    c = {"b": bedroom()}; seat_chair(-0.9, 1.9)
    c["vish"] = Person("vishnu", (-0.9, 1.9, 0), 0.9, seated=True, name="vishnu")
    c["pg"] = imgplane(os.path.join(TEX, "paper_plain.png"), 0.7, 0.5, (0.1, 2.0, 0.83), rot=(0, 0, 0), name="paper")
    c["d"] = [imgplane(os.path.join(TEX, f), 0.28, 0.28, (x, 2.05, 0.835), rot=(0, 0, 0), alpha=True, name=f) for f, x in (("doodle_naan.png", -0.12), ("doodle_bowl.png", 0.1), ("doodle_samosa.png", 0.3))]
    c["f"] = [Naan((-0.12, 2.0, 1.05), 0.7), RiceBowl((0.12, 2.0, 1.0), 0.8), Samosas((0.34, 2.0, 1.0), 0.6)]
    c["cam"] = Cam([(0, (0.2, -0.3, 1.5), (0.1, 2.0, 0.95), 42), (4.0, (0.2, 0.3, 1.45), (0.1, 2.0, 1.0), 42)], punches=[(1.0, 0.5)], fstop=2.8)
    return c
def animate(c, t, shot):
    c["vish"].pose(t, smile=0.5, brows=(0.5, 0.5, 0, 0), look=(0.7, -0.4), head=(0.2, 0.1, 0), arm_r=(0.9, 0.1, 1.2))
    for i, (d, f) in enumerate(zip(c["d"], c["f"])):
        t0 = 0.8 + i * 0.7; k = popf(t, t0, 0.35)
        d.scale = (0.28 * max(0.001, 1 - k), 0.28 * max(0.001, 1 - k), 1) if k > 0.05 else (0.28, 0.28, 1)
        f.root.scale = (max(0.001, k) * (0.7, 0.8, 0.6)[i],) * 3
        f.pose(t) if i else f.pose(t, puff=k)
    c["cam"].apply(t)
if __name__ == "__main__": main(7, build, animate)
