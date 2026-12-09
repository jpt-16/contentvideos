"""All flat textures (screens, UI, documents, doodles, decor) made with Pillow -> ../../textures/*.png"""
import os, random, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "textures")
os.makedirs(OUT, exist_ok=True)
F = "/usr/share/fonts/opentype/inter/Inter-%s.otf"
def font(sz, w="Regular"): return ImageFont.truetype(F % w, sz)
def save(im, name): im.save(os.path.join(OUT, name))

def orb(d, cx, cy, r):
    for i in range(r, 0, -1):
        k = i / r; c = (int(30 + 60 * k), int(100 + 80 * k), int(235 - 20 * (1 - k)))
        d.ellipse((cx - i, cy - i, cx + i, cy + i), fill=c)
    d.ellipse((cx - r * .5, cy - r * .7, cx - r * .05, cy - r * .25), fill=(150, 200, 255))

def wrap(d, text, f, w):
    words, lines, cur = text.split(), [], ""
    for x in words:
        t = (cur + " " + x).strip()
        if d.textlength(t, font=f) > w: lines.append(cur); cur = x
        else: cur = t
    lines.append(cur); return lines

def carnile(name, question, answered=None, typed=None):
    """the real 'Ask Carnile' panel (copied from the user's screenshot): only QUESTIONS from Carnile."""
    im = Image.new("RGB", (620, 1100), (255, 255, 255)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 620, 90), fill=(250, 250, 252)); orb(d, 52, 48, 22)
    d.text((92, 24), "Ask Carnile", font=font(30, "SemiBold"), fill=(25, 25, 30)); d.text((92, 60), "Find your way in", font=font(21), fill=(110, 112, 120))
    d.text((560, 30), "x", font=font(34), fill=(110, 112, 120)); d.line((0, 92, 620, 92), fill=(232, 232, 236), width=2)
    y = 130
    if answered:
        d.text((34, y), "You answered", font=font(21), fill=(110, 112, 120)); y += 36
        d.rounded_rectangle((34, y, 34 + d.textlength(answered, font=font(30, "Medium")) + 44, y + 64), 24, fill=(222, 236, 255))
        d.text((56, y + 14), answered, font=font(30, "Medium"), fill=(25, 60, 130)); y += 110
    d.text((34, y), "Carnile asked", font=font(21), fill=(110, 112, 120)); y += 40
    for ln in wrap(d, question, font(36, "Medium"), 540):
        d.text((34, y), ln, font=font(36, "Medium"), fill=(70, 72, 82)); y += 50
    by = 790
    for t in ("I don't know yet", "Show me what you mean"):
        w = d.textlength(t, font=font(26, "Medium")) + 50
        d.rounded_rectangle((34, by, 34 + w, by + 62), 30, fill=(236, 238, 244)); d.text((59, by + 15), t, font=font(26, "Medium"), fill=(30, 30, 36)); by += 80
    d.rounded_rectangle((30, 980, 590, 1060), 40, fill=(238, 240, 246))
    d.text((60, 1004), typed if typed else "Answer, or ask anything about the page", font=font(26, "Medium" if typed else "Regular"), fill=(25, 25, 30) if typed else (120, 124, 134))
    d.ellipse((520, 992, 576, 1048), fill=(150, 185, 245)); d.text((537, 1000), ">", font=font(30, "Bold"), fill=(255, 255, 255))
    save(im, name)

def search(name="search_page.png"):
    im = Image.new("RGB", (1000, 640), (252, 252, 253)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((60, 30, 940, 100), 36, fill=(255, 255, 255), outline=(205, 208, 215), width=3)
    d.text((100, 47), "help me write my essay", font=font(30), fill=(40, 40, 46))
    rows = [("essayhelpnow.example", "Essay writing help - done for you in minutes", False), ("studytips.example", "10 tips to start a blank page", False), ("carnile.com", "Carnile - Find your way in", True)]
    y = 150
    for dom, title, hl in rows:
        if hl:
            d.rounded_rectangle((50, y - 14, 950, y + 130), 24, fill=(232, 241, 255)); orb(d, 100, y + 38, 22)
            d.text((140, y), dom, font=font(22), fill=(70, 80, 100)); d.text((140, y + 32), title, font=font(34, "SemiBold"), fill=(25, 70, 170))
            d.text((140, y + 84), "It only asks you questions.", font=font(24), fill=(70, 74, 86))
        else:
            d.text((90, y), dom, font=font(22), fill=(70, 80, 100)); d.text((90, y + 32), title, font=font(32, "Medium"), fill=(100, 70, 160)); d.text((90, y + 80), "...", font=font(24), fill=(120, 124, 134))
        y += 170
    save(im, name)

def doodle_lines(d, x0, y0, w, n, rng, col=(90, 94, 104), lh=34):
    for i in range(n):
        ww = w * (0.55 + 0.45 * rng.random()) if i % 6 != 5 else w * 0.4
        d.rounded_rectangle((x0, y0 + i * lh, x0 + ww, y0 + i * lh + 12), 6, fill=col)

def doc(name, words, lines, title=True):
    im = Image.new("RGB", (800, 1000), (250, 250, 248)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 800, 70), fill=(236, 240, 247)); d.text((30, 18), "Essay  -  Something You Love", font=font(26, "SemiBold"), fill=(50, 56, 70))
    d.text((590, 20), f"{words} words", font=font(28, "Bold"), fill=(25, 110, 200))
    if title: d.text((60, 120), "Mama's Chicken Curry" if lines else "", font=font(44, "Bold"), fill=(25, 25, 30))
    rng = random.Random(3); doodle_lines(d, 60, 200, 680, lines, rng)
    if lines == 0: d.rectangle((60, 120, 66, 170), fill=(25, 110, 200))
    save(im, name)

def paper(name, grade):
    im = Image.new("RGB", (800, 1040), (252, 250, 244)); d = ImageDraw.Draw(im)
    d.text((70, 70), "Mama's Chicken Curry", font=font(54, "Bold"), fill=(30, 30, 38))
    d.text((70, 140), "Vishnu  -  English", font=font(28), fill=(110, 112, 120))
    rng = random.Random(8); doodle_lines(d, 70, 220, 660, 17, rng, (120, 124, 134), 44)
    if grade:
        d.ellipse((470, 40, 740, 230), outline=(220, 30, 40), width=12); d.text((505, 55), "96", font=font(140, "Black"), fill=(220, 30, 40))
        d.text((70, 960), "Wow. You can taste this.", font=font(34, "Medium"), fill=(220, 30, 40))
    save(im, name)

def marker(im, pts, col, w=10):
    d = ImageDraw.Draw(im); d.line(pts, fill=col, width=w, joint="curve")
    for p in (pts[0], pts[-1]): d.ellipse((p[0] - w // 2, p[1] - w // 2, p[0] + w // 2, p[1] + w // 2), fill=col)

def doodles():
    ink = (30, 30, 40, 255)
    im = Image.new("RGBA", (400, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(im)   # naan
    d.ellipse((40, 60, 360, 250), fill=(255, 241, 205, 255), outline=ink, width=9); marker(im, [(120, 130), (150, 120), (180, 135)], ink, 7); marker(im, [(220, 170), (250, 160), (280, 175)], ink, 7); save(im, "doodle_naan.png")
    im = Image.new("RGBA", (400, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(im)   # bowl
    d.pieslice((50, 40, 350, 300), 0, 180, fill=(255, 214, 160, 255), outline=ink, width=9); d.line((50, 170, 350, 170), fill=ink, width=9)
    for x in (140, 200, 260): marker(im, [(x, 20), (x + 14, 0), (x - 8, -10)], ink, 6)
    save(im, "doodle_bowl.png")
    im = Image.new("RGBA", (400, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(im)   # samosa
    d.polygon([(200, 30), (360, 260), (40, 260)], fill=(255, 220, 140, 255), outline=ink, width=9); marker(im, [(120, 200), (200, 140), (280, 200)], ink, 6); save(im, "doodle_samosa.png")
    im = Image.new("RGBA", (400, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(im)   # thought: bowl
    d.pieslice((60, 60, 340, 300), 0, 180, fill=(235, 150, 50, 255), outline=ink, width=8); d.ellipse((60, 130, 340, 190), fill=(235, 150, 50, 255), outline=ink, width=8)
    for x in (130, 200, 270): d.ellipse((x - 12, 150, x + 12, 174), fill=(255, 200, 110, 255), outline=ink, width=4)
    save(im, "tb_bowl.png")
    im = Image.new("RGBA", (400, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(im)   # 94 circled
    d.text((200, 150), "94", font=font(190, "Black"), fill=ink, anchor="mm"); d.ellipse((40, 20, 360, 280), outline=(225, 30, 40, 255), width=14); save(im, "tb_94.png")
    im = Image.new("RGBA", (300, 340), (0, 0, 0, 0)); d = ImageDraw.Draw(im)   # trash body
    d.polygon([(40, 60), (260, 60), (235, 330), (65, 330)], fill=(170, 176, 188, 255), outline=ink, width=8)
    for x in (110, 150, 190): d.line((x, 90, x, 300), fill=ink, width=6)
    save(im, "tb_trash_body.png")
    im = Image.new("RGBA", (340, 80), (0, 0, 0, 0)); d = ImageDraw.Draw(im)   # lid
    d.rounded_rectangle((10, 30, 330, 72), 14, fill=(150, 156, 170, 255), outline=ink, width=8); d.rounded_rectangle((120, 6, 220, 34), 10, fill=(150, 156, 170, 255), outline=ink, width=8); save(im, "tb_trash_lid.png")

def decor():
    im = Image.new("RGB", (800, 520), (255, 255, 255)); d = ImageDraw.Draw(im)    # flag
    for i in range(13): d.rectangle((0, i * 40, 800, i * 40 + 40), fill=(190, 30, 50) if i % 2 == 0 else (250, 250, 250))
    d.rectangle((0, 0, 320, 280), fill=(40, 60, 130))
    for r in range(5):
        for c in range(6): d.ellipse((24 + c * 50, 20 + r * 50, 38 + c * 50, 34 + r * 50), fill=(250, 250, 250))
    save(im, "flag.png")
    im = Image.new("RGB", (800, 600), (150, 205, 235)); d = ImageDraw.Draw(im)    # street through window
    d.rectangle((0, 380, 800, 600), fill=(120, 170, 100)); d.rectangle((0, 470, 800, 540), fill=(90, 94, 104))
    for x, c in ((60, (230, 200, 170)), (330, (200, 150, 130)), (590, (190, 205, 220))):
        d.rectangle((x, 250, x + 200, 400), fill=c); d.polygon([(x - 10, 250), (x + 100, 170), (x + 210, 250)], fill=(130, 70, 60)); d.rectangle((x + 80, 320, x + 120, 400), fill=(90, 60, 50))
    d.ellipse((650, 40, 740, 130), fill=(255, 235, 150)); save(im, "street.png")
    im = Image.new("RGB", (800, 600), (20, 24, 52)); d = ImageDraw.Draw(im); rng = random.Random(5)   # night window
    for _ in range(50): x, y = rng.randint(0, 800), rng.randint(0, 400); d.ellipse((x, y, x + 4, y + 4), fill=(255, 250, 220))
    d.ellipse((560, 60, 680, 180), fill=(250, 245, 215)); d.rectangle((0, 470, 800, 600), fill=(15, 18, 36))
    for x in range(30, 800, 120): d.rectangle((x, 400, x + 70, 470), fill=(30, 36, 70)); d.rectangle((x + 20, 420, x + 36, 436), fill=(250, 210, 120))
    save(im, "night.png")
    for n, cols in (("poster1.png", ((240, 120, 80), (250, 200, 90), (80, 160, 200))), ("poster2.png", ((90, 190, 160), (240, 240, 230), (230, 100, 120)))):
        im = Image.new("RGB", (400, 560), cols[1]); d = ImageDraw.Draw(im); d.ellipse((60, 60, 340, 340), fill=cols[0]); d.polygon([(0, 560), (200, 300), (400, 560)], fill=cols[2]); d.rectangle((0, 520, 400, 560), fill=cols[0]); save(im, n)
    im = Image.new("RGB", (400, 300), (245, 238, 225)); d = ImageDraw.Draw(im)       # family photo
    d.rectangle((0, 200, 400, 300), fill=(150, 190, 130)); d.rectangle((0, 0, 400, 200), fill=(170, 210, 235))
    for x, c, h in ((110, (95, 143, 106), 120), (200, (232, 131, 58), 90), (290, (59, 111, 182), 125)):
        d.rectangle((x - 30, 280 - h, x + 30, 280), fill=c); d.rectangle((x - 22, 280 - h - 55, x + 22, 280 - h), fill=(170, 115, 80))
    save(im, "family_photo.png")
    im = Image.new("RGB", (300, 420), (250, 245, 235)); d = ImageDraw.Draw(im)       # patterned dish towel
    for i in range(0, 420, 60): d.rectangle((0, i, 300, i + 30), fill=(215, 110, 70))
    for i in range(0, 300, 60): d.rectangle((i, 0, i + 20, 420), fill=(60, 120, 150))
    save(im, "towel.png")
    im = Image.new("RGB", (900, 560), (46, 94, 76)); save(im, "board.png")
    im = Image.new("RGB", (400, 300), (255, 250, 235)); d = ImageDraw.Draw(im)       # tiffin label etc.
    save(im, "blank.png")

def build_all():
    carnile("carnile_page.png", "What's something you love?")
    carnile("carnile_typed.png", "What's something you love?", typed="Mama's chicken curry.")
    carnile("carnile_q2.png", "What does it smell like when she cooks it?", answered="Mama's chicken curry.")
    carnile("carnile_q3.png", "Who taught her the recipe?", answered="Like cardamom and home.")
    search(); doc("doc_blank.png", 0, 0, False); doc("doc_48.png", 48, 4); doc("doc_212.png", 212, 11); doc("doc_412.png", 412, 18)
    paper("paper_grade.png", True); paper("paper_plain.png", False); doodles(); decor()
if __name__ == "__main__": build_all(); print(sorted(os.listdir(OUT)))
