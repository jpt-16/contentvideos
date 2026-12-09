"""[AI-assisted] Generates every flat screen texture (Pillow only). Generic invented UI, no real brand logos.
Run: python src/make_textures.py   ->  textures/*.png
Carnile page is a PLACEHOLDER: replace textures/carnile_page.png with a real screenshot (same 1600x1000) and re-render."""
import os, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "textures")
os.makedirs(OUT, exist_ok=True)
FD = "/usr/share/fonts/opentype/inter/"
def F(sz, w="Regular"):
    for p in (FD + f"Inter-{w}.otf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
        if os.path.exists(p): return ImageFont.truetype(p, sz)
    return ImageFont.load_default()
TEAL = (74, 134, 245)   # real Carnile UI accent is blue (matches the screenshot)
BLUE = TEAL; INK = (74, 78, 90)
LW, LH = 1600, 1000   # laptop screen textures
PW, PH = 900, 1900    # phone screen textures

def rr(d, box, r, fill=None, outline=None, width=1): d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)
def save(im, name): im.convert("RGB").save(os.path.join(OUT, name))
def text_w(d, t, f): return d.textlength(t, font=f)

# ---------- documents ----------
def doodle_lines(d, x0, y0, x1, y1, rng, lh=34, para=3, color=(110, 118, 135)):
    y = y0
    while y < y1:
        n = rng.randint(3, 6)
        for i in range(n):
            if y > y1: break
            end = x1 if i < n - 1 else x0 + (x1 - x0) * rng.uniform(.3, .85)
            rr(d, (x0, y, end, y + 14), 7, fill=color)
            y += lh
        y += lh * 0.7

def document(name, words, filled, cursor, carnile_small=False):
    rng = random.Random(7)
    im = Image.new("RGB", (LW, LH), (226, 232, 244)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, LW, 70), fill=(255, 255, 255))
    d.text((40, 20), "Untitled essay", font=F(30, "SemiBold"), fill=(50, 60, 80))
    for i, lab in enumerate(["File", "Edit", "View", "Format"]):
        d.text((330 + i * 110, 24), lab, font=F(26), fill=(110, 120, 140))
    d.rectangle((0, 70, LW, 128), fill=(243, 246, 252))
    for i in range(9): rr(d, (40 + i * 70, 84, 90 + i * 70, 114), 8, fill=(214, 221, 235))
    px0, px1 = (260, 1180) if carnile_small else (330, 1270)
    d.rectangle((px0, 150, px1, LH), fill=(255, 255, 255))
    d.text((px0 + 80, 215), "Common App Essay", font=F(40, "Bold"), fill=(55, 62, 80))
    if filled:
        layer = Image.new("RGB", (LW, LH), (255, 255, 255)); ld = ImageDraw.Draw(layer)
        doodle_lines(ld, px0 + 80, 290, px1 - 80, LH, rng)
        layer = layer.filter(ImageFilter.GaussianBlur(1.6))
        mask = Image.new("L", (LW, LH), 0); ImageDraw.Draw(mask).rectangle((px0 + 40, 280, px1 - 40, LH), fill=255)
        im.paste(layer, (0, 0), mask); d = ImageDraw.Draw(im)
    if cursor:
        d.rectangle((px0 + 80, 300, px0 + 90, 380), fill=(30, 40, 60))
    # word counter
    rr(d, (LW - 300, LH - 76, LW - 24, LH - 20), 14, fill=(40, 48, 68))
    d.text((LW - 282, LH - 66), f"{words} words", font=F(32, "SemiBold"), fill=(255, 255, 255))
    if carnile_small:
        x0, y0 = 1210, 150
        rr(d, (x0, y0, LW - 20, y0 + 620), 18, fill=(255, 255, 255), outline=TEAL, width=4)
        d.rectangle((x0, y0 + 18, LW - 20, y0 + 84), fill=TEAL); rr(d, (x0, y0, LW - 20, y0 + 70), 18, fill=TEAL)
        d.text((x0 + 22, y0 + 14), "Carnile", font=F(34, "Bold"), fill="white")
        qs = ["Why did that stick\nwith you?", "What happened\nright after?"]
        y = y0 + 110
        for q in qs:
            rr(d, (x0 + 18, y, LW - 80, y + 110), 20, fill=(228, 238, 254)); d.multiline_text((x0 + 36, y + 14), q, font=F(26), fill=(40, 70, 140), spacing=6); y += 140
        rr(d, (x0 + 120, y, LW - 36, y + 70), 20, fill=(235, 238, 245)); d.text((x0 + 140, y + 18), "I froze up.", font=F(26), fill=(50, 60, 80))
    save(im, name)

document("doc_blank.png", 0, False, True)
document("doc_blank_nocursor.png", 0, False, False)
document("doc_48.png", 48, True, True)
document("doc_412.png", 412, True, False, carnile_small=True)
document("doc_done.png", 1186, True, False)
document("doc_wordcount_200.png", 200, True, True)

# ---------- generic search (no engine logo) ----------
def search(name, typed, results):
    im = Image.new("RGB", (LW, LH), (255, 255, 255)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, LW, 70), fill=(238, 241, 247))
    rr(d, (30, 14, 330, 56), 21, fill=(255, 255, 255)); d.text((52, 20), "search.example", font=F(22), fill=(120, 128, 145))
    # generic wordmark: three dots (not a real logo)
    for i, c in enumerate([(120, 130, 255), (255, 150, 120), (110, 210, 170)]): d.ellipse((60 + i * 54, 100, 100 + i * 54, 140), fill=c)
    rr(d, (300, 90, 1480, 160), 35, fill=(255, 255, 255), outline=(190, 196, 210), width=3)
    d.text((340, 106), typed, font=F(38), fill=(40, 46, 60))
    if results is None:
        d.rectangle((340 + text_w(d, typed, F(38)) + 4, 104, 345 + text_w(d, typed, F(38)) + 4, 146), fill=(40, 46, 60))
    else:
        d.text((300, 190), "About 41,200,000 results", font=F(24), fill=(120, 128, 145))
        y = 250
        for r in results:
            hl = r.get("hl")
            h = 190 if hl else 170
            if hl:
                rr(d, (280, y - 14, 1500, y + h - 20), 20, fill=(236, 243, 255), outline=TEAL, width=7)
            d.text((320, y), r["url"], font=F(22), fill=(60, 130, 90))
            d.text((320, y + 32), r["title"], font=F(36, "SemiBold"), fill=(TEAL[0] - 10, 120, 130) if hl else (50, 90, 200))
            d.text((320, y + 84), r["snip"], font=F(24), fill=(95, 102, 120))
            y += h + 24
    save(im, name)

search("search_typing.png", "how to write common app essay", None)
search("search_results.png", "how to write common app essay", [
    {"url": "collegetips.example  ›  essays", "title": "12 Common App Essay Tips From Admissions Officers", "snip": "Start early, pick a topic you care about, and revise, then revise again..."},
    {"url": "carnile.com", "title": "Carnile - a writing coach that asks you questions", "snip": "Answer a few questions and find the story that is already yours.", "hl": True},
    {"url": "applyguide.example  ›  prompts", "title": "Common App Prompts, Explained (Step by Step)", "snip": "Seven prompts, what each one really asks, and how to choose..."},
    {"url": "studentforum.example  ›  r/essays", "title": "How I wrote my Common App essay in a weekend", "snip": "Honestly the hardest part was just starting. Here is what worked..."},
])

# ---------- Carnile page: mimics the real 'Ask Carnile' side panel (blue avatar, 'Carnile asked', plain question text, answer chips)
def carnile_panel(d, x0, y0, x1, y1, convo, chips=True, typed=None):
    d.rectangle((x0, y0, x1, y1), fill="white"); d.line((x0, y0, x0, y1), fill=(226, 229, 238), width=2)
    d.ellipse((x0 + 34, y0 + 30, x0 + 82, y0 + 78), fill=BLUE); d.ellipse((x0 + 44, y0 + 38, x0 + 62, y0 + 56), fill=(150, 190, 255))
    d.text((x0 + 104, y0 + 28), "Ask Carnile", font=F(30, "SemiBold"), fill=(24, 28, 40)); d.text((x0 + 104, y0 + 68), "Find your way in", font=F(22), fill=(120, 126, 140))
    d.line((x1 - 62, y0 + 44, x1 - 38, y0 + 68), fill=(70, 74, 86), width=4); d.line((x1 - 38, y0 + 44, x1 - 62, y0 + 68), fill=(70, 74, 86), width=4)
    y = y0 + 140
    for who, t in convo:
        if who == "q":
            d.text((x0 + 34, y), "Carnile asked", font=F(20), fill=(120, 126, 140)); y += 40
            d.text((x0 + 34, y), t, font=F(34), fill=INK); y += 84
        else:
            w = text_w(d, t, F(30)) + 56
            rr(d, (x1 - 34 - w, y, x1 - 34, y + 72), 36, fill=(238, 240, 246)); d.text((x1 - 34 - w + 28, y + 18), t, font=F(30), fill=(40, 46, 60)); y += 96
    if chips:
        cy = y1 - 250; cx = x0 + 34
        for lab in ("I don't know yet", "Show me what you mean"):
            w = text_w(d, lab, F(26)) + 52; rr(d, (cx, cy, cx + w, cy + 62), 31, fill=(238, 240, 246)); d.text((cx + 26, cy + 15), lab, font=F(26, "Medium"), fill=(36, 40, 54)); cx += w + 16
    rr(d, (x0 + 28, y1 - 150, x1 - 28, y1 - 60), 45, fill=(240, 242, 248)); d.text((x0 + 62, y1 - 126), typed or "Answer, or ask anything about the page", font=F(28), fill=(60, 64, 80) if typed else (140, 146, 160))
    d.ellipse((x1 - 112, y1 - 138, x1 - 40, y1 - 72), fill=(160, 190, 250)); d.text((x1 - 90, y1 - 132), "\u2192", font=F(36), fill="white")

def carnile(name):
    im = Image.new("RGB", (LW, LH), (226, 228, 236)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, LW, 70), fill=(238, 241, 247)); rr(d, (30, 14, 330, 56), 21, fill=(255, 255, 255)); d.text((52, 20), "carnile.com", font=F(22), fill=(120, 128, 145))
    d.text((90, 300), "Sta", font=F(34), fill=(170, 174, 186)); rr(d, (60, 130, 700, 200), 20, fill=(214, 217, 228)); rr(d, (60, 230, 560, 270), 14, fill=(214, 217, 228))
    carnile_panel(d, 760, 70, LW, LH, [("q", "What's a moment you still think about?"), ("a", "When I quit the team."), ("q", "Why did that stick with you?"), ("a", "I felt like I let everyone down."), ("q", "What happened right after?")])
    save(im, name)
carnile("carnile_page.png")

# ---------- phone screens ----------
def phone(name, bubbles, typed=None, caret=False, header="Friend"):
    im = Image.new("RGB", (PW, PH), (246, 247, 251)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, PW, 230), fill=(255, 255, 255)); d.line((0, 230, PW, 230), fill=(224, 228, 238), width=3)
    d.ellipse((PW // 2 - 40, 60, PW // 2 + 40, 140), fill=(224, 167, 58)); d.text((PW // 2, 190), header, font=F(40, "SemiBold"), fill=(30, 36, 52), anchor="mm")
    d.text((60, 90), "9:41", font=F(34, "SemiBold"), fill=(30, 36, 52))
    y = 330
    for who, t, big in bubbles:
        f = F(66 if big else 48, "SemiBold" if big else "Regular")
        lines, cur = [], ""
        for w_ in t.split():
            tst = (cur + " " + w_).strip()
            if text_w(d, tst, f) > 560: lines.append(cur); cur = w_
            else: cur = tst
        lines.append(cur)
        lh = int(f.size * 1.3); h = lh * len(lines) + 70
        w = max(text_w(d, l, f) for l in lines) + 90
        if who == "them":
            rr(d, (50, y, 50 + w, y + h), 56, fill=(226, 230, 240)); col = (30, 36, 52); x = 95
        else:
            rr(d, (PW - 50 - w, y, PW - 50, y + h), 56, fill=(46, 132, 255)); col = "white"; x = PW - 50 - w + 45
        for i, l in enumerate(lines): d.text((x, y + 34 + i * lh), l, font=f, fill=col)
        y += h + 40
    d.rectangle((0, PH - 260, PW, PH), fill=(255, 255, 255)); d.line((0, PH - 260, PW, PH - 260), fill=(224, 228, 238), width=3)
    rr(d, (40, PH - 220, PW - 160, PH - 110), 55, fill=(244, 246, 250), outline=(205, 210, 225), width=3)
    if typed:
        f = F(44); d.text((80, PH - 196), typed, font=f, fill=(30, 36, 52))
        if caret: tw = text_w(d, typed, f); d.rectangle((80 + tw + 6, PH - 194, 84 + tw + 6, PH - 140), fill=(46, 132, 255))
    else: d.text((80, PH - 190), "Message", font=F(44), fill=(160, 166, 182))
    d.ellipse((PW - 140, PH - 220, PW - 40, PH - 120), fill=(46, 132, 255)); d.polygon([(PW - 108, PH - 150), (PW - 72, PH - 150), (PW - 90, PH - 195)], fill="white")
    save(im, name)

phone("phone_friend_text.png", [("them", "I spent 2 months on my essay", True)])
phone("phone_typing_reply.png", [("them", "I spent 2 months on my essay", False)], typed="how long did yours take?", caret=True)
phone("phone_reply.png", [("them", "I spent 2 months on my essay", False), ("me", "how long did yours take?", False), ("them", "two months. of thinking about starting.", True)])

# ---------- clock face (shot 6) ----------
def clock(name, hh, mm):
    import math
    S = 600; im = Image.new("RGB", (S, S), (250, 248, 240)); d = ImageDraw.Draw(im)
    d.ellipse((6, 6, S - 6, S - 6), fill=(252, 250, 244), outline=(60, 50, 44), width=14)
    for i in range(12):
        a = math.radians(i * 30); r0, r1 = (225, 262) if i % 3 == 0 else (240, 262)
        d.line((300 + r0 * math.sin(a), 300 - r0 * math.cos(a), 300 + r1 * math.sin(a), 300 - r1 * math.cos(a)), fill=(60, 50, 44), width=12 if i % 3 == 0 else 6)
    ah = math.radians((hh % 12 + mm / 60) * 30); am = math.radians(mm * 6)
    d.line((300, 300, 300 + 140 * math.sin(ah), 300 - 140 * math.cos(ah)), fill=(50, 42, 38), width=20)
    d.line((300, 300, 300 + 210 * math.sin(am), 300 - 210 * math.cos(am)), fill=(50, 42, 38), width=12)
    d.ellipse((284, 284, 316, 316), fill=(224, 90, 70)); save(im, name)
clock("clock_evening.png", 9, 40)
clock("clock_afternoon.png", 3, 20)

# ---------- poster / art (abstract, no text) ----------
im = Image.new("RGB", (400, 560), (236, 226, 214)); d = ImageDraw.Draw(im)
d.ellipse((90, 90, 310, 310), fill=(150, 160, 200)); d.rectangle((60, 340, 340, 380), fill=(224, 167, 58)); d.rectangle((60, 400, 240, 430), fill=(120, 170, 160)); save(im, "poster.png")
print("textures ok:", sorted(os.listdir(OUT)))
