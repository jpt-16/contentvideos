# In-scene textures for videos 01-03 (Pillow). python3 src/textures3.py
from PIL import Image, ImageDraw, ImageFont
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tex'); os.makedirs(OUT, exist_ok=True)
F = lambda n, s: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{n}.otf', s)
def ctr(d, y, text, font, fill, w):
    tw = d.textlength(text, font=font); d.text(((w-tw)/2, y), text, font=font, fill=fill)
def wrap(d, text, font, w, maxw):
    out, cur = [], ''
    for t in text.split():
        if d.textlength((cur+' '+t).strip(), font=font) <= maxw: cur = (cur+' '+t).strip()
        else: out.append(cur); cur = t
    out.append(cur); return out
def paper_grade(num, w=900, h=1200, circle=True):
    im = Image.new('RGB', (w, h), '#fffef9'); d = ImageDraw.Draw(im); d.text((70, 50), 'Final Exam', font=F('Bold', 56), fill='#343a40')
    for y in range(160, 520, 46): d.rounded_rectangle((70, y, 70+(520 if y % 92 else 640), y+14), 7, fill='#ced4da')
    ctr(d, 300, num, F('Bold', 560), '#e03131', w)
    if circle: d.arc((60, 280, 840, 1060), 20, 340, fill='#e03131', width=16)
    return im
def chat(w=900, h=1600):
    im = Image.new('RGB', (w, h), '#101418'); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, w, 170), fill='#1f2630'); d.text((60, 55), 'GROUP PROJECT', font=F('Bold', 64), fill='white')
    d.rounded_rectangle((60, 300, 840, 560), 60, fill='#2a3441'); d.text((100, 330), 'Chad', font=F('SemiBold', 40), fill='#8ab4ff')
    d.text((100, 400), 'lol u got this bro', font=F('Bold', 72), fill='white')
    return im
def chest(text, w=900, h=600, color='#37ff8b', size=64, bg='#031a0c', big=False):
    im = Image.new('RGB', (w, h), bg); d = ImageDraw.Draw(im); d.rectangle((6, 6, w-7, h-7), outline=color, width=8)
    f = F('Bold', size); lines = wrap(d, text, f, w, w-90); y = (h - len(lines)*(size+16))//2
    for l in lines: ctr(d, y, l, f, color, w); y += size+16
    return im
def slides(w=1400, h=900):
    im = Image.new('RGB', (w, h), '#f4f4f6'); d = ImageDraw.Draw(im); cols = ['#ff6b6b', '#ffd23f', '#4ecdc4', '#5b8def', '#c77dff']
    n = 0
    for r in range(5):
        for c in range(8):
            x, y = 20+c*172, 20+r*174; d.rounded_rectangle((x, y, x+156, y+110), 10, fill='white', outline='#cbd5e1', width=3)
            d.rectangle((x+10, y+12, x+90, y+30), fill=cols[(r+c) % 5]); d.rectangle((x+10, y+44, x+140, y+52), fill='#ced4da'); d.rectangle((x+10, y+62, x+120, y+70), fill='#ced4da')
            n += 1; d.text((x+120, y+82), str(n), font=F('Bold', 20), fill='#94a3b8')
    return im
def taco(w=1200, h=800):
    im = Image.new('RGB', (w, h), '#cfeaff'); d = ImageDraw.Draw(im); d.rectangle((0, 520, w, h), fill='#2f7fd6')
    for x in range(0, w, 60): d.arc((x, 500, x+60, 560), 180, 360, fill='white', width=5)
    d.rounded_rectangle((120, 260, 640, 520), 30, fill='#ffd23f', outline='#222', width=8); d.rectangle((140, 290, 330, 400), fill='#9ad0ff', outline='#222', width=6)
    for x in (230, 520): d.ellipse((x-60, 480, x+60, 600), fill='#222'); d.ellipse((x-25, 515, x+25, 565), fill='#999')
    d.polygon([(700, 520), (900, 520), (850, 460), (750, 460)], fill='#8a5a2b'); d.text((660, 330), 'TACOS', font=F('Bold', 90), fill='#e8590c')
    for i, (x, y) in enumerate([(820, 300), (960, 360), (1060, 270), (900, 190)]):
        d.pieslice((x-70, y-70, x+70, y+70), 180, 360, fill='#ffd23f', outline='#e8590c', width=6); d.rectangle((x-60, y-20, x+60, y), fill='#6bd16b')
    return im
def slot(w=500, h=500):
    im = Image.new('RGB', (w, h), '#101010'); d = ImageDraw.Draw(im); d.ellipse((10, 10, w-10, h-10), fill='#fffbe6', outline='#ffd23f', width=14)
    ctr(d, 110, '7', F('Bold', 300), '#e03131', w); return im
def slip(w=900, h=500):
    im = Image.new('RGB', (w, h), '#ffe066'); d = ImageDraw.Draw(im); d.rectangle((14, 14, w-15, h-15), outline='#c92a2a', width=10)
    ctr(d, 60, 'DETENTION', F('Bold', 150), '#c92a2a', w); ctr(d, 270, 'UNAUTHORIZED AIRCRAFT', F('SemiBold', 50), '#343a40', w); ctr(d, 340, 'BOARDING', F('SemiBold', 50), '#343a40', w); return im
def board(w=1600, h=900):
    im = Image.new('RGB', (w, h), '#f8f9fa'); d = ImageDraw.Draw(im); d.rectangle((6, 6, w-7, h-7), outline='#adb5bd', width=10)
    d.text((100, 80), 'GROUP:', font=F('Bold', 150), fill='#2b8a3e'); d.text((900, 40), 'A', font=F('Bold', 330), fill='#2b8a3e')
    d.text((100, 440), 'BRIAN:', font=F('Bold', 150), fill='#c92a2a'); d.text((900, 400), '0', font=F('Bold', 330), fill='#c92a2a')
    d.rounded_rectangle((300, 720, 1300, 840), 20, outline='#c92a2a', width=10); ctr(d, 735, 'UNAUTHORIZED AIRCRAFT BOARDING', F('Bold', 60), '#c92a2a', w); return im
def tag(w=1080, h=1920):
    im = Image.new('RGB', (w, h), '#101820'); d = ImageDraw.Draw(im); ctr(d, 720, 'BARELY', F('ExtraBold', 230), '#ffffff', w); ctr(d, 960, 'PASSING', F('ExtraBold', 230), '#ffd23f', w); return im
def phone_brick(w=600, h=1000):
    im = Image.new('RGB', (w, h), '#3a3f44'); d = ImageDraw.Draw(im); d.ellipse((120, 300, 480, 700), fill='#6b6b3a'); d.text((200, 450), '~~~', font=F('Bold', 120), fill='#8a8a50'); return im
def phone_notif(w=900, h=1600): return Image.new('RGB', (w, h), '#0d1117')
if __name__ == '__main__':
    paper_grade('62').save(f'{OUT}/grade_62.png'); paper_grade('61').save(f'{OUT}/grade_61.png'); chat().save(f'{OUT}/chat_lol.png')
    chest('EXPLAIN THE AMERICAN REVOLUTION. FIVE PARAGRAPHS. TWO SECONDS.', size=62).save(f'{OUT}/chest_revolution.png')
    chest('ERROR: TOO DELICIOUS', color='#ff5a5a', bg='#1a0303', size=90).save(f'{OUT}/chest_error.png')
    chest('61', color='#37ff8b', size=330, h=600).save(f'{OUT}/chest_61.png'); slides().save(f'{OUT}/slides.png'); taco().save(f'{OUT}/taco_truck.png')
    slot().save(f'{OUT}/slot7.png'); slip().save(f'{OUT}/detention.png'); board().save(f'{OUT}/gradeboard.png'); tag().save(f'{OUT}/tag_barely_passing.png'); phone_brick().save(f'{OUT}/phone_brick.png')
    Image.new('RGB', (900, 1200), '#fffef9').save(f'{OUT}/paper_plain.png')
    im = Image.new('RGB', (900, 1200), '#fffef9'); d = ImageDraw.Draw(im); d.text((70, 50), 'Boston Taco Party', font=F('Bold', 70), fill='#343a40'); im.save(f'{OUT}/paper_taco.png')
    print('ok')
