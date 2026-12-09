import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "shared"))
from kit import *

def build(shot):
    set_world("#e8efe0", 0.4); std_lights(e=300, fill=90, warm="#fffbea")
    classroom(); c = {}
    seat_chair(0, 1.45, "#4a79b5")
    c["vish"] = Person("vishnu", (0, 1.45, 0), 0, seated=True, name="vishnu")
    c["paper"] = imgplane(os.path.join(TEX, "paper_grade.png"), 0.45, 0.6, (0.0, 0.7, 1.35), rot=(math.pi / 2, 0, 0), name="paper")
    c["n96"] = num3d("96", (0.0, 1.2, 2.3), 0.9, "#ff4b3e")
    c["cam"] = Cam([(0, (0.0, -0.8, 1.45), (0.0, 1.4, 1.35), 40), (5.6, (0.0, -0.3, 1.45), (0.0, 1.4, 1.4), 44)], punches=[(1.9, 0.5)], shakes=[(2.0, 0.016)], fstop=2.8)
    c["vw"] = words_of(shot, "VISHNU"); return c
def animate(c, t, shot):
    r = clamp((t - 1.9) / 0.3)
    c["vish"].pose(t, talk=c["vish"].mouth_amt(t, c["vw"]), smile=0.2 + 0.8 * r, brows=(0.6 * r, 0.6 * r, 0.1, 0.1), eyes_wide=0.6 * r,
                   arm_l=(1.3 * r, 0.2, 0.4), arm_r=(1.3 * r, 0.2, 0.4), bob=0.06 * abs(math.sin(t * 8)) * r, look=(0, 0.3), head=(-0.1 * r, 0, 0.04 * math.sin(t * 9) * r))
    c["paper"].location.z = 1.2 + 0.3 * ease_out(prog(t, 0.3, 1.2)); c["paper"].rotation_euler.y = 0.05 * math.sin(t * 5)
    setpop(c["n96"], popf(t, 2.0, 0.25)); c["n96"].rotation_euler.z = 0.08 * math.sin(t * 9)
    c["cam"].apply(t)
if __name__ == "__main__": main(10, build, animate)
