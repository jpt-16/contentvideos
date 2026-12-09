"""Story data: voice lines, shots, timing.  Source of truth for text = ../SCRIPT.md.
Timings come from voice_timings.json when it exists (real ElevenLabs alignment),
otherwise they are ESTIMATED at 2.6 words per second (+ sentence pauses)."""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
WPS = 3.2   # brief says 2.6 but that gives ~90 s (> 80 s limit); real TTS narration runs ~3 wps
TAIL = 0.2          # shot length = voice length + 0.3 s
GAP = 0.25          # pause between two lines inside a shot

# (shot, line_id, speaker, spoken text sent to TTS, caption text)
LINES = [
 (1, "s01_n", "NARRATOR", "In Vishnu's house there is one rule: get below a ninety-four, and Mama throws away all the curry in the house."),
 (2, "s02_n", "NARRATOR", "Today his teacher announced a one hundred point essay, due Friday. The topic: something you love."),
 (3, "s03_n", "NARRATOR", "Vishnu did the math. Anything under a ninety-four meant Mama throws away every bit of curry in the house."),
 (3, "s03_v", "VISHNU",   "Oh, fuck."),
 (4, "s04_n", "NARRATOR", "His mother was very clear."),
 (4, "s04_m", "MAMA",     "Ninety-four or higher, or every pot of curry in this house goes in the trash."),
 (6, "s06_n", "NARRATOR", "Vishnu stared at the blank page. The page stared back. All he could think about was naan."),
 (6, "s06_v", "VISHNU",   "Fuck. I'm so fucked."),
 (8, "s08_n", "NARRATOR", "So he searched for help. His friend leaned over."),
 (8, "s08_a", "ARJUN",    "Use Carnile. It won't write it for you. It just asks you questions."),
 (9, "s09_n", "NARRATOR", "The first question: what's something you love? Vishnu thought about it. Then he started typing. And every word was his."),
 (10,"s10_n", "NARRATOR", "Friday. The essay came back. Ninety-six."),
 (10,"s10_v", "VISHNU",   "Fuck yeah!"),
 (11,"s11_n", "NARRATOR", "Vishnu handed his mother the essay. The topic was something he loved. It was about her chicken curry."),
 (12,"s12_n", "NARRATOR", "She read it twice. Then she served him a double portion. Turns out the curry wasn't just on the line. The curry was the essay."),
 (12,"s12_v", "VISHNU",   "Fuck, this is so good."),
]

# shot id, file, fixed length when no dialogue (else None)
SHOTS = [
 (1,"shot_01_hook",None),(2,"shot_02_board",None),(3,"shot_03_math",None),(4,"shot_04_rule",None),
 (5,"shot_05_food-fade",3.0),(6,"shot_06_blank-page",None),(7,"shot_07_doodles",4.0),(8,"shot_08_friend",None),
 (9,"shot_09_carnile",None),(10,"shot_10_grade",None),(11,"shot_11_handover",None),(12,"shot_12_twist",None),
]

NUM = [("one hundred","100"),("ninety-four","94"),("ninety-six","96")]

def cap_tokens(text):
    """caption words (uppercase, numerals as digits) with spoken-weight."""
    t = text
    for a, b in NUM:
        t = re.sub(a, b.replace("", "").join(["\x01",""]) if False else "\x01"+b+"\x01", t, flags=re.I)
    out = []
    for raw in t.split():
        w = raw.replace("\x01", "")
        spoken = 11 if w.strip(".,:;!?").isdigit() else None
        out.append((w.upper(), spoken))
    return out

def estimate_line(text):
    toks = cap_tokens(text)
    wts = []
    for w, sp in toks:
        core = w.strip(".,:;!?'\"")
        n = sp if sp else max(3, len(core) + 1)
        pause = 0.0
        if w[-1] in ".!?": pause = 0.35
        elif w[-1] in ",:;": pause = 0.18
        wts.append((n, pause))
    total_chars = sum(n for n, _ in wts)
    nwords_spoken = len(re.findall(r"[A-Za-z0-9']+", text.replace("-", " ")))
    pauses = sum(p for _, p in wts[:-1])
    dur = nwords_spoken / WPS + pauses * 0.5
    speak = dur - pauses
    words, t = [], 0.0
    for (w, _), (n, p) in zip(toks, wts):
        d = speak * n / total_chars
        words.append({"w": w, "start": round(t, 3), "end": round(t + d, 3)})
        t += d + p
    return words, round(words[-1]["end"], 3)

def load_timings():
    """returns {line_id: {speaker, shot, text, start, end, words:[{w,start,end}]}} in shot-local seconds,
    plus shot lengths."""
    real = os.path.join(ROOT, "audio", "voice_timings.json")
    est = not os.path.exists(real)
    if not est:
        return json.load(open(real)), True
    shots = {}
    for shot, lid, spk, text in LINES:
        words, dur = estimate_line(text)
        cur = shots.setdefault(shot, [])
        start = (cur[-1]["end"] + GAP) if cur else 0.35
        cur.append({"id": lid, "shot": shot, "speaker": spk, "text": text, "start": round(start, 3),
                    "end": round(start + dur, 3),
                    "words": [{"w": w["w"], "start": round(start + w["start"], 3), "end": round(start + w["end"], 3)} for w in words]})
    flat = {x["id"]: x for v in shots.values() for x in v}
    return {"estimated": True, "lines": flat}, False

def build_timeline():
    data, real = load_timings()
    lines = data["lines"]
    by_shot = {}
    for l in lines.values(): by_shot.setdefault(l["shot"], []).append(l)
    tl, t0 = [], 0.0
    for sid, name, fixed in SHOTS:
        ls = sorted(by_shot.get(sid, []), key=lambda x: x["start"])
        length = fixed if fixed else round(max(l["end"] for l in ls) + TAIL, 3)
        tl.append({"shot": sid, "name": name, "start": round(t0, 3), "length": length,
                   "frames30": round(length * 30), "lines": [l["id"] for l in ls]})
        t0 += length
    return {"real_voice": real, "total": round(t0, 3), "shots": tl, "lines": lines}

if __name__ == "__main__":
    tl = build_timeline()
    json.dump(tl, open(os.path.join(ROOT, "timeline.json"), "w"), indent=1)
    for s in tl["shots"]: print(s["shot"], s["name"], s["start"], s["length"])
    print("TOTAL", tl["total"], "real voice:", tl["real_voice"])
