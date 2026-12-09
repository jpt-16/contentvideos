import json, csv, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tl = json.load(open(os.path.join(ROOT, "timeline.json")))
desc = {1: "Kitchen: worried Vishnu, arms-crossed Mama, bubbling pot, 94 pops, trash bag", 2: "Classroom: Ms. Carter writes the 100 pt essay on the board", 3: "Classroom: Vishnu does the math, 100 -> 94, trash bag, 'Oh, fuck.'",
        4: "Kitchen: Mama states the rule, trash bag pops in", 5: "Kitchen table: naan, rice, samosas, chai fade to gray one by one", 6: "Bedroom desk, blank doc, stomach growl, floating naan, 'Fuck. I'm so fucked.'",
        7: "Doodles in the margin inflate into 3D naan, bowl, samosas", 8: "Classroom: Arjun leans in 'Use Carnile'", 9: "Carnile questions only, Vishnu types, every word his", 10: "Grade returns: 96, 'Fuck yeah!'",
        11: "Kitchen: Vishnu hands Mama the essay", 12: "Kitchen: Mama reads twice, wipes eye, double portion, 'Fuck, this is so good.'"}
with open(os.path.join(ROOT, "shot_list.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["shot", "name", "start_s", "length_s", "frames_30fps", "description", "voice_lines"])
    for s in tl["shots"]: w.writerow([s["shot"], s["name"], round(s["start"], 2), round(s["length"], 2), s["frames30"], desc[s["shot"]], "; ".join(l if isinstance(l, str) else l.get("id", "") for l in s["lines"])])
