# Flat screen/paper textures for "3 percent" (Pillow). python3 src/textures.py
# MOCK UI - carnile_page.png is a placeholder; replace with a real Carnile screenshot.
from PIL import Image, ImageDraw, ImageFont
import os, random
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tex'); os.makedirs(OUT, exist_ok=True)
F = lambda n, s: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{n}.otf', s)
def ctr(d, box, text, font, fill):
    w = d.textlength(text, font=font); d.text(((box[0]+box[2]-w)/2, box[1]), text, font=font, fill=fill)
def paper(mark=None, black=False, w=800, h=1100, doodles=True):
    if black:
        im = Image.new('RGB', (w, h), '#0b0b0e'); d = ImageDraw.Draw(im); d.rectangle((0, 0, w-1, h-1), outline='#2a2a30', width=10); return im
    im = Image.new('RGB', (w, h), '#fffef9'); d = ImageDraw.Draw(im); rnd = random.Random(5)
    d.text((70, 50), 'My Essay', font=F('Bold', 56), fill='#343a40')
    if doodles:
        for y in range(160, 900, 46): d.rounded_rectangle((70, y, 70+rnd.randint(520, 660), y+14), 7, fill='#ced4da')
    if mark: d.text((60, 640), mark, font=F('Bold', 460), fill='#e03131'); d.ellipse((470, 640, 760, 930), outline='#e03131', width=18) if False else None
    return im
def phone(w=900, h=1600, big='3%', note=True):
    im = Image.new('RGB', (w, h), '#0d1117'); d = ImageDraw.Draw(im)
    d.text((60, 90), '11:42', font=F('Bold', 150), fill='white'); d.text((70, 260), 'Thursday', font=F('Regular', 50), fill='#9aa4b2')
    d.rounded_rectangle((50, 420, w-50, 1180), 60, fill='#1f2630'); d.text((110, 470), 'GRADES  -  now', font=F('SemiBold', 44), fill='#9aa4b2')
    d.text((110, 550), 'Essay posted', font=F('SemiBold', 60), fill='white'); ctr(d, (50, 640, w-50, 1000), big, F('Bold', 420), '#ff3b30')
    return im
def carnile(answer=None, typing=False, w=1000, h=1500):
    im = Image.new('RGB', (w, h), 'white'); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, w, 150), fill='#14b8a6'); d.ellipse((40, 38, 114, 112), fill='white'); d.text((140, 40), 'Carnile', font=F('Bold', 72), fill='white')
    d.rounded_rectangle((40, 260, w-120, 640), 50, fill='#e6fcf5', outline='#14b8a6', width=5)
    d.text((80, 300), "What's something", font=F('SemiBold', 62), fill='#0f172a'); d.text((80, 385), 'you actually', font=F('SemiBold', 62), fill='#0f172a'); d.text((80, 470), 'know about?', font=F('SemiBold', 62), fill='#0f172a')
    if answer:
        d.rounded_rectangle((330, 760, w-40, 940), 50, fill='#14b8a6'); d.text((370, 805), answer, font=F('Bold', 80), fill='white')
    d.rounded_rectangle((40, h-230, w-40, h-100), 65, fill='#f1f5f9', outline='#cbd5e1', width=4); d.text((90, h-200), 'Answer...' if not typing else 'Sandwiches', font=F('Regular', 56), fill='#94a3b8' if not typing else '#0f172a')
    return im
def label(text='ORANGE JUICE', w=600, h=400):
    im = Image.new('RGB', (w, h), '#f59f00'); d = ImageDraw.Draw(im); d.rounded_rectangle((20, 20, w-20, h-20), 40, fill='white'); ctr(d, (0, 80, w, 0), 'ORANGE', F('Bold', 110), '#e8590c'); ctr(d, (0, 210, w, 0), 'JUICE', F('Bold', 110), '#e8590c'); return im
def grade(w=900, h=1200):
    im = paper(doodles=True, w=w, h=h); d = ImageDraw.Draw(im); d.text((90, 280), '61', font=F('Bold', 600), fill='#e03131'); d.arc((60, 240, 860, 1000), 20, 340, fill='#e03131', width=16); return im
if __name__ == '__main__':
    paper('3').save(f'{OUT}/paper_3.png'); paper('8').save(f'{OUT}/paper_8.png'); paper(black=True).save(f'{OUT}/paper_black.png'); paper().save(f'{OUT}/paper_plain.png')
    phone().save(f'{OUT}/phone_3pct.png'); phone(big='', note=False).save(f'{OUT}/phone_notif.png'); carnile().save(f'{OUT}/carnile_q.png'); carnile('Sandwiches.').save(f'{OUT}/carnile_page.png'); carnile(typing=True).save(f'{OUT}/carnile_typing.png')
    Image.new('RGB', (300, 200), '#ff3b30').save(f'{OUT}/stomach.png'); d = ImageDraw.Draw(Image.open(f'{OUT}/stomach.png'))
    im = Image.new('RGB', (300, 200), '#ff3b30'); dd = ImageDraw.Draw(im); ctr(dd, (0, 0, 300, 0), '3%', F('Bold', 190), 'white'); im.save(f'{OUT}/stomach.png')
    label().save(f'{OUT}/jug_label.png'); grade().save(f'{OUT}/grade_61.png')
