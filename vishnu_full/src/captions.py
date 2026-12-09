"""Word-by-word captions from audio/voice_timings.json + timeline.json -> captions/captions.{ass,srt,json}"""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tl = json.load(open(os.path.join(ROOT, "timeline.json")))
vt = json.load(open(os.path.join(ROOT, "audio", "voice_timings.json")))["lines"]
starts = {s["shot"]: s["start"] for s in tl["shots"]}
KEY = {"94", "96", "CURRY", "TRASH", "CARNILE", "QUESTIONS", "LOVE", "100"}
TITLES = {1: "UNDER 94 = NO CURRY", 2: "100 POINT ESSAY, DUE FRIDAY", 3: "TOPIC: SOMETHING YOU LOVE", 4: "HIS MOM WAS VERY CLEAR",
          6: "THE PAGE: BLANK", 8: "HIS FRIEND: \"USE CARNILE\"", 10: "FRIDAY. THE GRADE COMES BACK", 12: "THE CURRY WAS THE ESSAY."}
words = []
for l in vt.values():
    for w in l["words"]:
        words.append({"w": w["w"], "start": starts[l["shot"]] + w["start"], "end": starts[l["shot"]] + w["end"], "speaker": l["speaker"], "shot": l["shot"]})
words.sort(key=lambda x: x["start"])
# group 2-4 words, break on punctuation / long gaps / speaker change
groups, cur = [], []
for w in words:
    if cur and (w["speaker"] != cur[-1]["speaker"] or w["start"] - cur[-1]["end"] > 0.45 or len(cur) >= 4 or re.search(r"[.!?,:;]$", cur[-1]["w"]) and len(cur) >= 2):
        groups.append(cur); cur = []
    cur.append(w)
if cur: groups.append(cur)
# merge singleton groups into previous when possible
out = []
for g in groups:
    if len(g) == 1 and out and out[-1][-1]["speaker"] == g[0]["speaker"] and len(out[-1]) < 4 and g[0]["start"] - out[-1][-1]["end"] < 0.3 and not re.search(r"[.!?]$", out[-1][-1]["w"]): out[-1] += g
    else: out.append(g)
groups = out
def ts(t):
    cs = int(round(t * 100)); return "%d:%02d:%02d.%02d" % (cs // 360000, cs // 6000 % 60, cs // 100 % 60, cs % 100)
def srt(t):
    ms = int(round(t * 1000)); return "%02d:%02d:%02d,%03d" % (ms // 3600000, ms // 60000 % 60, ms // 1000 % 60, ms % 1000)
def clean(w): return re.sub(r"[^A-Z0-9'$%\-]", "", w.upper())
YEL = "&H3FD2FF&"   # #ffd23f in BGR
hdr = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Inter Black,92,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,6,0,2,60,60,560,1
Style: Title,Inter Black,60,&H003FD2FF,&H003FD2FF,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,5,0,8,60,60,190,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ev, srtl, js = [], [], []
for i, g in enumerate(groups):
    for j, w in enumerate(g):
        t0 = w["start"]; t1 = g[j + 1]["start"] if j + 1 < len(g) else max(w["end"] + 0.12, t0 + 0.2)
        if j + 1 == len(g): t1 = min(t1, w["end"] + 0.35)
        parts = []
        for k, x in enumerate(g):
            cw = clean(x["w"]) or x["w"].upper()
            if k > j: parts.append("{\\alpha&HFF&}" + cw)           # not yet spoken: invisible but keeps layout stable
            elif k == j and cw in KEY: parts.append("{\\c%s\\fscx100\\fscy100\\t(0,120,\\fscx115\\fscy115)}%s{\\r}" % (YEL, cw))
            elif cw in KEY: parts.append("{\\c%s}%s{\\r}" % (YEL, cw))
            else: parts.append(cw)
        ev.append("Dialogue: 0,%s,%s,Cap,,0,0,0,,%s" % (ts(t0), ts(t1), " ".join(parts)))
    txt = " ".join(clean(x["w"]) or x["w"].upper() for x in g)
    srtl.append("%d\n%s --> %s\n%s\n" % (i + 1, srt(g[0]["start"]), srt(g[-1]["end"] + 0.1), txt))
    js.append({"text": txt, "start": round(g[0]["start"], 3), "end": round(g[-1]["end"] + 0.1, 3), "speaker": g[0]["speaker"],
               "words": [{"w": clean(x["w"]), "start": round(x["start"], 3), "end": round(x["end"], 3), "key": clean(x["w"]) in KEY} for x in g]})
for sid, tx in TITLES.items():
    ev.append("Dialogue: 1,%s,%s,Title,,0,0,0,,{\\fad(120,150)}%s" % (ts(starts[sid] + 0.05), ts(starts[sid] + 1.55), tx))
os.makedirs(os.path.join(ROOT, "captions"), exist_ok=True)
open(os.path.join(ROOT, "captions", "captions.ass"), "w").write(hdr + "\n".join(ev) + "\n")
open(os.path.join(ROOT, "captions", "captions.srt"), "w").write("\n".join(srtl))
json.dump({"groups": js, "title_cards": {str(k): v for k, v in TITLES.items()}}, open(os.path.join(ROOT, "captions", "captions.json"), "w"), indent=1)
print(len(groups), "caption groups,", len(ev), "events")
