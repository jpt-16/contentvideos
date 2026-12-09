"""[AI-assisted] Captions (Pillow), contact sheet, shot_list.csv, QA, zip.  Run after src/render_all.sh:  python3 src/build.py"""
import os, csv, shutil, zipfile
from PIL import Image, ImageDraw, ImageFont
R = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CL, CP = os.path.join(R, "out", "clean"), os.path.join(R, "out", "captioned")
os.makedirs(CP, exist_ok=True)
FONT = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
C_DEC = "IT'S DECEMBER. MY ESSAY IS EMPTY."
C_2 = "THEN MY FRIEND TEXTS ME. HE SPENT 2 MONTHS ON HIS."
C_3 = "TWO MONTHS. MEANWHILE I'VE BEEN STARING AT THE SAME BLINKING LINE FOR 20 MINUTES."
C_3S = "TWO MONTHS. I'VE BEEN STARING AT THIS BLINKING LINE FOR 20 MINUTES."
C_END = "“TWO MONTHS. OF THINKING ABOUT STARTING.”"
SHOTS = [  # file, script time, what it shows, caption used, note
 ("shot_01a_hook_wide", "0-3s", "Wide: overwhelmed at desk, blank doc (0 words), dim late afternoon", C_DEC, "A of the slow zoom (wide)"),
 ("shot_01b_hook_close", "0-3s", "Closer: worried face + blank screen", C_DEC, "B of the slow zoom (close)"),
 ("shot_02_friend_text", "3-10s", "Phone in hand, friend text bubble 'I spent 2 months on my essay', eyebrows up", C_2, "single still"),
 ("shot_03a_cursor", "10-20s", "Extreme close-up of blank page + blinking cursor", C_3S, "start: slow zoom in on cursor (caption shortened from: " + C_3 + ")"),
 ("shot_03b_hypnotized_left", "10-20s", "Character from his left side, hypnotized, headphones on, laptop glow", C_3S, "A of the side-to-side move"),
 ("shot_03c_hypnotized_right", "10-20s", "Same pose from his right side", C_3S, "B of the side-to-side move"),
 ("shot_04a_search_typing", "20-32s", "Search bar with typed 'how to write common app essay'", "YOU'RE SO DESPERATE, YOU SEARCH \"HOW TO WRITE COMMON APP ESSAY\".", "single still (caption = first part of script caption)"),
 ("shot_04b_search_results", "20-32s", "Results loaded, Carnile link highlighted teal", "CARNILE POPS UP.", "single still (caption = middle part of script caption)"),
 ("shot_04c_carnile_questions", "20-32s", "Carnile page, question bubbles + his short answers", "YOU CLICK IT AND IT JUST ASKS YOU QUESTIONS.", "single still (caption = last part of script caption)"),
 ("shot_05_writing", "32-44s", "Relaxed typing, doc full of blurred doodle text, 412 words, small Carnile window", "I ANSWER. IT ASKS WHY. SOMEHOW EVERY WORD IS MINE.", "single still"),
 ("shot_06_done_evening", "44-54s", "Evening, lamp, clock hours later, finished doc, texting friend", "A COUPLE OF HOURS LATER, IT'S DONE. I TEXT HIM: HOW LONG DID YOURS TAKE?", "single still"),
 ("shot_07a_reply", "End", "Phone close-up: friend reply 'two months. of thinking about starting.'", C_END, "A (twist, reply)"),
 ("shot_07b_friend_blank", "End", "Twist: friend (mustard hoodie) at desk, laptop open on BLANK doc (0 words)", C_END, "B (twist, reveal)"),
]
def wrap(d, text, f, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) > maxw and cur: lines.append(cur); cur = w
        else: cur = t
    lines.append(cur); return lines
def caption(im, text):
    d = ImageDraw.Draw(im)
    for size in range(84, 50, -4):
        f = ImageFont.truetype(FONT, size); lines = wrap(d, text, f, 900)
        if len(lines) <= 4: break
    assert len(lines) <= 4, text
    lh = int(size * 1.18); H = lh * len(lines); y = 1495 - H   # block bottom at y=1495 (< 1540)
    for i, l in enumerate(lines):
        d.text((540, y + i * lh), l, font=f, fill="white", anchor="ma", stroke_width=max(8, size // 8), stroke_fill="black")
    return len(lines), y, y + H
rows = []
for name, tm, what, cap, note in SHOTS:
    im = Image.open(os.path.join(CL, name + ".png")).convert("RGB"); assert im.size == (1080, 1920), im.size
    n, y0, y1 = caption(im, cap); im.save(os.path.join(CP, name + ".png")); rows.append((name, tm, what, cap, note))
    assert not any(b in cap for b in ("DAMN", "HELL", "SHIT", "FUCK")), cap
    print(name, "caption lines", n, "y", y0, y1)
with open(os.path.join(R, "out", "shot_list.csv"), "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["file", "script time", "what it shows", "caption text used", "A/B note for the camera move"])
    w.writerow(["[AI-assisted] stills + captions drafted by Claude from Jacob's script", "", "", "", ""])
    for n, tm, what, cap, note in rows: w.writerow([n + ".png", tm, what, cap, note])
# contact sheet
tw, th = 270, 480; sh = Image.new("RGB", (7 * tw, 2 * (th + 30)), (20, 20, 28)); d = ImageDraw.Draw(sh); f = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf", 15)
for i, (name, *_ ) in enumerate(rows):
    x, y = (i % 7) * tw, (i // 7) * (th + 30); sh.paste(Image.open(os.path.join(CL, name + ".png")).resize((tw, th)), (x, y + 30)); d.text((x + 6, y + 6), name, font=f, fill="white")
sh.save(os.path.join(R, "out", "contact_sheet.png"))
# zip
Z = os.path.join(R, "2026-12-09_seniorcore_video2_stills.zip")
with zipfile.ZipFile(Z, "w", zipfile.ZIP_DEFLATED) as z:
    for sub in ("clean", "captioned"):
        for n, *_ in rows: z.write(os.path.join(R, "out", sub, n + ".png"), f"{sub}/{n}.png")
    z.write(os.path.join(R, "out", "contact_sheet.png"), "contact_sheet.png"); z.write(os.path.join(R, "SCRIPT.md"), "SCRIPT.md")
    z.write(os.path.join(R, "out", "shot_list.csv"), "shot_list.csv"); z.write(os.path.join(R, "README.txt"), "README.txt")
    for root_, _, fs in os.walk(os.path.join(R, "textures")):
        for fn in fs: z.write(os.path.join(root_, fn), "textures/" + fn)
    for root_, _, fs in os.walk(os.path.join(R, "src")):
        for fn in fs:
            if fn.endswith((".py", ".sh")): z.write(os.path.join(root_, fn), os.path.relpath(os.path.join(root_, fn), R))
print("ZIP", Z, round(os.path.getsize(Z) / 1e6, 1), "MB")
