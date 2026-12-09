import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "shared"))
from kit import *

def build(shot):
    set_world("#2b3455", 0.12); light("AREA", (0.2, -1.5, 2.8), 260, "#cfe0ff", 3, target=(0, 2.0, 1.0), name="mon")
    c = bedroom(); c = {"b": c}
    seat_chair(-0.9, 1.9)
    c["vish"] = Person("vishnu", (-0.9, 1.9, 0), 0.9, seated=True, name="vishnu")
    c["lap"] = laptop((0.35, 2.3, 0.8), 0.0, "doc_blank.png", 0.75)
    c["naan"] = Naan((0.2, 1.7, 2.1), 1.5); c["curry"] = CurryPot((1.0, 2.0, 1.35), 0.5, seed=4)
    c["cam"] = Cam([(0, (0.3, -1.0, 1.4), (-0.1, 2.0, 1.1), 36), (8.6, (0.1, -0.5, 1.35), (-0.1, 2.0, 1.1), 42)], punches=[(1.0, 0.5), (4.2, 0.5)], shakes=[(4.3, 0.012)], fstop=2.8)
    c["vw"] = words_of(shot, "VISHNU"); return c
def animate(c, t, shot):
    v = c["vish"]; gr = 1 if 4.2 < t < 4.8 else 0
    v.pose(t, talk=v.mouth_amt(t, c["vw"]), brows=(0, 0, 0.8, 0.8), look=(0.7, 0), head=(0.15, 0.1, 0.05 * math.sin(t * 2)), gulp=gr, eyes_wide=0.3, shrug=0.4)
    c["lap"]["lid"].rotation_euler.x = -0.15
    k = popf(t, 3.0, 0.4) * (1 - clamp((t - 6.3) / 0.4)); c["naan"].root.scale = (1.5 * max(0.001, k),) * 3
    c["naan"].pose(t, puff=clamp((t - 3.4) / 0.8)); c["naan"].root.location.z = 2.1 + 0.05 * math.sin(t * 4)
    s = max(0.001, popf(t, 3.8, 0.4) * (1 - clamp((t - 6.3) / 0.4))); c["curry"].root.scale = (0.5 * s,) * 3; c["curry"].pose(t)
    c["cam"].apply(t)
if __name__ == "__main__": main(6, build, animate)
