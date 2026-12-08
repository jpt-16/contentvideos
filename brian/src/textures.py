# Flat UI textures (Pillow). Run with system python3:  python3 src/textures.py
# MOCK UI - Carnile panel is a placeholder built from the screenshot; replace with a real Carnile screenshot.
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
OUT = os.path.join(os.path.dirname(__file__), 'tex'); os.makedirs(OUT, exist_ok=True)
F = lambda n, s: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{n}.otf', s)
B, SB, R = 'Bold', 'SemiBold', 'Regular'

def rr(d, box, r, fill, outline=None, w=1): d.rounded_rectangle(box, r, fill=fill, outline=outline, width=w)

def doc(words=9, w=1600, h=1000):
    im = Image.new('RGB', (w, h), '#e9edf3'); d = ImageDraw.Draw(im)
    rr(d, (0, 0, w, 90), 0, '#3b5bdb'); d.text((40, 24), 'Wordly Docs', font=F(B, 40), fill='white')
    for i, t in enumerate(('File', 'Edit', 'View', 'Insert')): d.text((420+i*130, 30), t, font=F(R, 32), fill='#dbe4ff')
    rr(d, (0, 90, w, 170), 0, '#f8f9fb')
    for i in range(9): rr(d, (40+i*95, 105, 110+i*95, 155), 10, '#dfe3ea')
    rr(d, (220, 210, w-220, h-30), 12, 'white', '#cfd6e0', 3)
    d.text((290, 280), 'Describe a challenge', font=F(SB, 84), fill='#1d2433'); d.text((290, 390), 'you overcame (650 words)', font=F(SB, 84), fill='#1d2433')
    d.rectangle((1260, 392, 1268, 480), fill='#2f6fed')
    for y in (560, 620, 680): d.rounded_rectangle((300, y, w-300, y+14), 7, fill='#eef0f4')
    rr(d, (w-520, h-120, w-40, h-40), 20, '#1d2433'); d.text((w-490, h-102), f'{words} words', font=F(SB, 40), fill='white')
    return im

def search(w=1600, h=1000):
    im = Image.new('RGB', (w, h), '#ffffff'); d = ImageDraw.Draw(im)
    d.text((60, 40), 'Seekr', font=F(B, 56), fill='#e8590c')
    rr(d, (360, 36, w-80, 120), 42, '#f1f3f5', '#ced4da', 3); d.text((410, 56), 'how to write an essay', font=F(R, 44), fill='#212529')
    titles = ['How to Write an Essay in 10 Steps', 'Essay Writing Guide for Students', 'Essay Structure: Intro, Body, Conclusion',
              'Thesis Statements Explained', '5-Paragraph Essay Template', 'Top Tips for Better Essays']
    y = 170
    for t in titles:
        rr(d, (60, y, w-60, y+125), 18, '#f8f9fa', '#e9ecef', 2)
        d.text((100, y+14), t, font=F(SB, 38), fill='#1a0dab'); d.rounded_rectangle((100, y+70, w-200, y+82), 6, fill='#ced4da'); d.rounded_rectangle((100, y+96, w-420, y+106), 5, fill='#dee2e6')
        y += 140
    return im

def carnile(question, w=900, h=1500, answered=None, typing=False):
    im = Image.new('RGB', (w, h), 'white'); d = ImageDraw.Draw(im)
    d.ellipse((40, 40, 110, 110), fill='#3b82f6'); d.ellipse((52, 52, 88, 88), fill='#7db1ff')
    d.text((135, 38), 'Ask Carnile', font=F(SB, 38), fill='#111'); d.text((135, 86), 'Find your way in', font=F(R, 30), fill='#6b7280')
    d.line((0, 150, w, 150), fill='#e5e7eb', width=3)
    d.text((40, 190), 'Carnile asked', font=F(R, 30), fill='#6b7280')
    words, line, y = question.split(), '', 245
    for wd in words:
        t = (line+' '+wd).strip()
        if d.textlength(t, font=F(R, 40)) > w-80: d.text((40, y), line, font=F(R, 40), fill='#4b5563'); y += 62; line = wd
        else: line = t
    d.text((40, y), line, font=F(R, 40), fill='#4b5563')
    if answered:
        d.text((40, 760), 'You answered', font=F(R, 30), fill='#6b7280'); d.text((40, 810), answered, font=F(R, 38), fill='#111')
    x = 40
    for t in ("I don't know yet", 'Show me what you mean'):
        tw = d.textlength(t, font=F(R, 32)); rr(d, (x, h-330, x+tw+50, h-262), 34, '#eef0f3'); d.text((x+25, h-316), t, font=F(R, 32), fill='#111'); x += tw+70
    rr(d, (40, h-220, w-170, h-120), 50, '#eef0f3'); d.text((80, h-192), 'Answer, or ask anything about the page', font=F(R, 30), fill='#9ca3af')
    d.ellipse((w-150, h-220, w-50, h-120), fill='#93b8ff'); d.text((w-120, h-206), '→', font=F(B, 56), fill='white')
    return im

def calendar(w=1000, h=700):
    im = Image.new('RGB', (w, h), '#fbfbfb'); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, w-1, h-1), outline='#adb5bd', width=14)
    d.text((60, 40), 'DECEMBER', font=F(B, 60), fill='#868e96')
    for i in range(7): d.text((70+i*130, 150), 'SMTWTFS'[i], font=F(SB, 40), fill='#adb5bd')
    for r in range(3):
        for c in range(7): d.text((62+c*130, 215+r*95), str(9+r*7+c), font=F(R, 40), fill='#868e96')
    d.text((60, 520), 'ESSAY', font=F(B, 120), fill='#e5484d'); d.text((560, 556), 'TOMORROW', font=F(B, 70), fill='#212529')
    d.ellipse((30, 480, 520, 680), outline='#e5484d', width=14)
    return im

def draft(count='650 / 650', w=900, h=1100):
    im = Image.new('RGB', (w, h), '#ffffff'); d = ImageDraw.Draw(im)
    d.text((50, 40), 'Your draft', font=F(B, 50), fill='#212529')
    import random; rnd = random.Random(3)
    for y in range(140, 820, 52): d.rounded_rectangle((50, y, 50+rnd.randint(500, 800), y+18), 9, fill='#dee2e6')
    rr(d, (50, 900, w-50, 1040), 30, '#e6fcf5', '#14b8a6', 6); d.text((100, 925), count, font=F(B, 80), fill='#0f766e')
    return im

def essay(w=800, h=1100):
    im = Image.new('RGB', (w, h), '#fffef9'); d = ImageDraw.Draw(im); import random; rnd = random.Random(5)
    d.text((70, 50), 'The Warehouse', font=F(B, 56), fill='#343a40')
    for y in range(160, 1000, 46): d.rounded_rectangle((70, y, 70+rnd.randint(520, 660), y+14), 7, fill='#ced4da')
    d.text((420, 800), '94', font=F(B, 300), fill='#e03131')
    return im

def cart(w=700, h=700):
    im = Image.new('RGBA', (w, h), '#fff9db'); d = ImageDraw.Draw(im)
    d.line((90, 140, 190, 140, 250, 460, 560, 460), fill='#343a40', width=22, joint='curve'); d.line((190, 200, 600, 200, 540, 400, 270, 400), fill='#343a40', width=18, joint='curve')
    d.ellipse((260, 510, 340, 590), outline='#343a40', width=18); d.ellipse((470, 510, 550, 590), outline='#343a40', width=18)
    return im

def clock(w=500, h=250):
    im = Image.new('RGB', (w, h), '#101418'); d = ImageDraw.Draw(im); d.text((40, 50), '11:40 PM', font=F(B, 110), fill='#ff6b6b'); return im

def screen_chat():
    bg = doc(9).convert('RGBA'); ov = Image.new('RGBA', bg.size, (0, 0, 0, 120)); bg = Image.alpha_composite(bg, ov)
    q = carnile("What's something that went wrong for you this year?").convert('RGBA'); q = q.resize((int(900*0.62), int(1500*0.62)))
    sh = Image.new('RGBA', bg.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((520, 40, 520+q.width+30, 40+q.height+30), 30, fill=(0, 0, 0, 120))
    bg = Image.alpha_composite(bg, sh.filter(ImageFilter.GaussianBlur(16))); bg.paste(q, (535, 35), q); return bg.convert('RGB')

if __name__ == '__main__':
    doc(9).save(f'{OUT}/doc_9.png'); doc(650).save(f'{OUT}/doc_650.png'); search().save(f'{OUT}/search.png')
    q1 = "What's something that went wrong for you this year?"
    carnile(q1).save(f'{OUT}/carnile_q1.png')
    carnile('What did you do next?', answered='I got lost in a giant warehouse store for forty minutes.').save(f'{OUT}/carnile_q2.png')
    screen_chat().save(f'{OUT}/screen_chat.png'); clock().save(f'{OUT}/clock.png'); calendar().save(f'{OUT}/calendar.png'); draft().save(f'{OUT}/draft.png'); essay().save(f'{OUT}/essay.png'); cart().save(f'{OUT}/cart.png')
