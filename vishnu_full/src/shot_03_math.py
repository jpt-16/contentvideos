import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "shared"))
from kit import *

def build(shot):
    set_world("#e8efe0", 0.4); std_lights(e=300, fill=90, warm="#fffbea")
    classroom(); c = {}
    c["vish"] = Person("vishnu", (0, 1.45, 0), 0, seated=True, name="vishnu"); seat_chair(0, 1.45, "#4a79b5")
    chalk = mat("mth", "#fff3c0", 0.4, emit=0.8)
    c["t1"] = text3d("100", 0.45, (0.9, 1.2, 2.2), chalk, name="t1")
    c["t2"] = text3d("94", 0.55, (0.9, 1.2, 2.2), mat("ye", "#ffd23f", 0.4, emit=0.9), name="t2")
    c["bag"] = trashbag((1.6, 0.9, 0.0))
    c["cam"] = Cam([(0, (0.2, -0.6, 1.45), (0.1, 1.4, 1.3), 40), (8.2, (0.1, 0.0, 1.4), (0.05, 1.4, 1.3), 48)],
                   punches=[(3.0, 0.5), (5.4, 0.5)], shakes=[(3.1, 0.014), (5.5, 0.016)], fstop=2.8)
    c["vw"] = words_of(shot, "VISHNU"); return c
def animate(c, t, shot):
    v = c["vish"]; vw = c["vw"]
    worried = clamp((t - 3.0) / 1.0)
    v.pose(t, talk=v.mouth_amt(t, vw), brows=(0.3 * worried, 0.3 * worried, 0.4 + 0.5 * worried, 0.4 + 0.5 * worried), eyes_wide=0.2 + 0.8 * worried,
           look=(0.6, 0.4), arm_l=(0.0, 0.0, 0), head=(0.1 * worried, 0, 0.05 * math.sin(t * 20) * worried), shrug=0.5 * worried)
    a = 1 - clamp((t - 3.0) / 0.2); setpop(c["t1"], popf(t, 0.6, 0.25) * a)
    setpop(c["t2"], popf(t, 3.1, 0.25))
    setpop(c["bag"], popf(t, 5.4, 0.25))
    c["cam"].apply(t)
if __name__ == "__main__": main(3, build, animate)
