import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "shared"))
from kit import *

def build(shot):
    set_world("#e8efe0", 0.4); std_lights(e=300, fill=90, warm="#fffbea")
    classroom(); c = {}
    c["carter"] = Person("carter", (-0.3, 2.9, 0), 0, name="carter")
    c["vish"] = Person("vishnu", (-1.7, 0.9, 0), 1.0, seated=True, name="vishnu"); seat_chair(-1.7, 0.9, "#4a79b5")
    chalk = mat("chalk", "#f4f4ee", 0.9, emit=0.4)
    c["l1"] = text3d("ESSAY: 100 PTS", 0.2, (-0.3, 3.44, 2.0), chalk, rot=(math.pi/2,0,0), name="l1")
    c["l2"] = text3d("DUE FRIDAY", 0.2, (-0.3, 3.44, 1.7), chalk, name="l2")
    c["l3"] = text3d("TOPIC: SOMETHING YOU LOVE", 0.15, (-0.3, 3.44, 1.4), chalk, name="l3")
    c["cam"] = Cam([(0, (-0.2, -1.2, 1.5), (-0.3, 2.0, 1.45), 32), (5.8, (-0.3, 0.2, 1.5), (-0.3, 2.0, 1.45), 36)], punches=[(2.0, 0.5)], fstop=2.8)
    c["nw"] = words_of(shot, "NARRATOR"); return c
def animate(c, t, shot):
    for k, t0 in (("l1", 1.2), ("l2", 2.6), ("l3", 3.8)):
        o = c[k]; b = o.data.body if hasattr(o.data, "body") else ""
        full = {"l1": "ESSAY: 100 PTS", "l2": "DUE FRIDAY", "l3": "TOPIC: SOMETHING YOU LOVE"}[k]
        n = int(len(full) * clamp((t - t0) / 1.0)); o.data.body = full[:n] or " "
    w = c["nw"]; wr = math.sin(t * 7) * 0.4
    c["carter"].pose(t, talk=0.0, smile=0.6, arm_r=(1.6 + 0.2 * math.sin(t * 6), 0.2, 0.7) if t < 4.9 else (0.4, 0.2, 0.6), brows=(0.2, 0.2, 0, 0), head=(0, 0.2, 0))
    c["vish"].pose(t, brows=(0.5, 0.5, 0.2, 0.2), look=(-0.6, 0.3), head=(-0.05, 0.2, 0))
    c["cam"].apply(t)
if __name__ == "__main__": main(2, build, animate)
