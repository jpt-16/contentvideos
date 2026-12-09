import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "shared"))
from kit import *

def build(shot):
    set_world("#2b3455", 0.12); light("AREA", (0.2, -1.5, 2.8), 260, "#cfe0ff", 3, target=(0, 2.0, 1.0), name="mon")
    c = {"b": bedroom()}; seat_chair(-0.9, 1.9)
    c["vish"] = Person("vishnu", (-0.9, 1.9, 0), 0.9, seated=True, name="vishnu")
    c["lap"] = laptop((0.3, 2.2, 0.8), 0.0, "carnile_page.png", 0.9)
    c["cam"] = Cam([(0, (0.2, -0.3, 1.35), (-0.1, 2.0, 1.15), 38), (8.8, (0.3, 0.6, 1.3), (0.2, 2.1, 1.2), 46)], punches=[(1.0, 0.5), (3.6, 0.5)], shakes=[], fstop=2.8)
    c["shown"] = "carnile_page.png"; return c
def animate(c, t, shot):
    seq = [(0, "carnile_page.png"), (3.4, "carnile_typed.png"), (5.6, "carnile_q2.png"), (7.4, "carnile_q3.png")]
    cur = [f for a, f in seq if t >= a][-1]
    if cur != c["shown"]: set_screen(c["lap"]["screen"], cur); c["shown"] = cur
    typing = t > 3.4
    c["vish"].pose(t, smile=0.2 + 0.6 * clamp((t - 3.4) / 2), brows=(0.4, 0.4, 0, 0), look=(0.8, 0), head=(0.05, 0.25, 0),
                   arm_r=(1.0 + 0.1 * math.sin(t * 22) * typing, 0.4, 1.1))
    c["cam"].apply(t)
if __name__ == "__main__": main(9, build, animate)
