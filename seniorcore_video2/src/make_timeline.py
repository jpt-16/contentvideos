"""[AI-assisted] Builds timeline.json / timeline.csv / master_voiceover.mp3 / EDIT_BRIEF.md from audio/beat_N.mp3 (+ audio/words.json) and moves.py.
Run: python3 src/make_timeline.py      (re-run whenever the voice changes)"""
import os, json, subprocess, csv, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from moves import *
R = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
A = os.path.join(R, "audio")
def dur(p): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).decode())
words = json.load(open(os.path.join(A, "words.json"))) if os.path.exists(os.path.join(A, "words.json")) else {}
beat_start, t = {}, LEAD
durs = {b: dur(os.path.join(A, f"beat_{b}.mp3")) for b in BEATS}
for b in sorted(BEATS): beat_start[b] = t; t += durs[b] + GAP
voice_end = t - GAP; total = voice_end + TAIL
def cue_time(b, cue):
    if cue is None: return beat_start[b]
    w, occ = cue; hits = [x for x in words.get(str(b), []) if x[0].strip(".,!?\"'").lower() == w.lower()]
    if not hits: raise SystemExit(f"cue word '{w}' not in audio/words.json beat {b}")
    return beat_start[b] + hits[occ][1]
from build_captions import CAPTIONS
segs = []
for i, s in enumerate(SEGMENTS):
    st = cue_time(s["beat"], s["cue"])
    segs.append(dict(s, start=round(st, 3)))
for i, s in enumerate(segs):
    s["end"] = round(segs[i + 1]["start"] + segs[i + 1]["xfade"] if i + 1 < len(segs) else total, 3)   # overlap = dissolve
    s["still"] = f"clean/{s['still']}.png"; s["caption"] = CAPTIONS[os.path.basename(s["still"])[:-4]]
    s["duration"] = round(s["end"] - s["start"], 3); s["ease"] = "ease_in_out"
tl = dict(fps=FPS, resolution=[1080, 1920], total_seconds=round(total, 3), voiceover="master_voiceover.mp3",
          beats=[dict(beat=b, text=BEATS[b], start=round(beat_start[b], 3), end=round(beat_start[b] + durs[b], 3), file=f"audio/beat_{b}.mp3") for b in sorted(BEATS)], segments=segs)
json.dump(tl, open(os.path.join(R, "timeline.json"), "w"), indent=2)
with open(os.path.join(R, "timeline.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["start", "end", "still", "zoom_from", "zoom_to", "center_from", "center_to", "dissolve_in", "caption", "note"])
    for s in segs: w.writerow([s["start"], s["end"], s["still"], s["z0"], s["z1"], s["c0"], s["c1"], s["xfade"], s["caption"], s["note"]])
# master voiceover: beats placed at beat_start with silence between
fc, ins = [], []
for b in sorted(BEATS):
    ins += ["-i", os.path.join(A, f"beat_{b}.mp3")]; fc.append(f"[{b-1}:a]adelay={int(beat_start[b]*1000)}|{int(beat_start[b]*1000)}[a{b}]")
mix = "".join(f"[a{b}]" for b in sorted(BEATS)) + f"amix=inputs={len(BEATS)}:normalize=0,apad=whole_dur={total}[out]"
subprocess.check_call(["ffmpeg", "-y", "-v", "error", *ins, "-filter_complex", ";".join(fc + [mix]), "-map", "[out]", "-t", str(total), os.path.join(R, "master_voiceover.mp3")])
print("total", round(total, 2), "s;", len(segs), "segments; wrote timeline.json, timeline.csv, master_voiceover.mp3")
