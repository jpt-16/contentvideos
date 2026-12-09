import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "shared"))
from kit import *

def build(shot):
    set_world("#f3e6d3", 0.35); std_lights()
    d = kitchen(); c = {"d": d}
    c["vish"] = Person("vishnu", (-0.6, 0.9, 0), -0.7, seated=True, name="vishnu")
    c["mama"] = Person("mama", (0.55, 0.9, 0), -2.5, seated=True, name="mama")
    c["paper"] = imgplane(os.path.join(TEX, "paper_grade.png"), 0.3, 0.4, (0.25, 0.8, 1.05), rot=(math.pi / 2, 0, 0), name="paper")
    c["plate"] = Plate((-0.45, 0.72, 0.81), 1.0); c["plate2"] = Plate((-0.45, 0.72, 0.81), 1.0)
    c["cam"] = Cam([(0, (0.1, -2.3, 1.5), (0.1, 1.0, 1.3), 38), (6, (0.2, -1.6, 1.45), (0.15, 1.0, 1.4), 46), (12.2, (-0.2, -1.5, 1.4), (-0.35, 1.0, 1.1), 40)],
                   punches=[(5.5, 0.5), (9.0, 0.5)], shakes=[], fstop=2.8)
    c["vw"] = words_of(shot, "VISHNU"); return c
def animate(c, t, shot):
    read = 1 if t < 5.5 else 0
    wipe = clamp(math.sin(clamp((t - 5.0) / 1.0) * math.pi)) 
    c["mama"].pose(t, brows=(0.1, 0.1, 0.5 * wipe, 0.5 * wipe), look=(-0.4, 0.5 * read - 0.2), arm_l=(1.2 * read + 1.8 * wipe, 0.2, 0.8 + wipe), head=(0.2 * read, 0.1, 0.0), smile=0.7 * (1 - read))
    c["vish"].pose(t, talk=c["vish"].mouth_amt(t, c["vw"]), smile=0.8 * clamp((t - 8.0) / 0.5), brows=(0.4, 0.4, 0.5 * read, 0.5 * read), look=(0.5, -0.2),
                   arm_r=(0.6 if t > 8.5 else 0.2, 0.1, 1.6 if t > 8.5 and math.sin(t * 8) > 0 else 0.9), head=(0.1, 0.1, 0))
    c["paper"].location.z = 1.05 + (0.04 if read else -0.3 * clamp((t - 5.5) / 0.4))
    k = popf(t, 6.8, 0.3); c["plate"].pose(t, 1.0 * k); c["plate2"].root.location = (-0.45 + 0.0, 0.72, 0.81 + 0.05)
    c["plate2"].pose(t, 0.001 + 0.9 * popf(t, 7.4, 0.3)); c["plate2"].root.scale = (0.7, 0.7, 0.7)
    c["d"]["pot"].pose(t); c["cam"].apply(t)
if __name__ == "__main__": main(12, build, animate)
