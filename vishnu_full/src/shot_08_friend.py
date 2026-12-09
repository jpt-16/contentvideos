import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "shared"))
from kit import *

def build(shot):
    set_world("#e8efe0", 0.4); std_lights(e=300, fill=90, warm="#fffbea")
    classroom(); c = {}
    seat_chair(-0.55, 1.45, "#4a79b5")
    c["vish"] = Person("vishnu", (-0.55, 1.45, 0), 0.25, seated=True, name="vishnu")
    c["arj"] = Person("arjun", (0.75, 1.5, 0), -0.45, name="arjun")
    c["lap"] = laptop((-0.55, 0.95, 0.77), 0.0, "search_page.png", 0.55)
    c["cam"] = Cam([(0, (0.0, -0.9, 1.5), (0.0, 1.4, 1.3), 38), (8.0, (0.0, -0.4, 1.5), (0.1, 1.4, 1.3), 44)], punches=[(2.3, 0.5)], fstop=2.8)
    c["aw"] = words_of(shot, "ARJUN"); return c
def animate(c, t, shot):
    c["vish"].pose(t, brows=(0, 0, 0.7, 0.7), look=(0.7, 0), head=(0.1, -0.2, 0))
    a = c["arj"]; lean = 0.25 * ease_out(prog(t, 1.6, 2.4))
    a.pose(t, talk=a.mouth_amt(t, c["aw"]), smile=0.3, lean=lean, brows=(0.3, 0.3, 0, 0), look=(-0.6, 0), arm_r=(1.0, 0.3, 0.5), head=(0, 0.25, 0))
    c["cam"].apply(t)
if __name__ == "__main__": main(8, build, animate)
