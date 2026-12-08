"""All flat UI textures (laptop screens, calendar, clock, badges, vignette) drawn with Pillow as PNG sequences.
Every frame is a pure function of the frame number. All UIs are made-up and generic (no real brands)."""
import os, math, random, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from . import carnile_chat_mock as CM

MONT_XB = '/usr/share/fonts/truetype/montserrat/Montserrat-ExtraBold.ttf'
MONT_B = '/usr/share/fonts/truetype/montserrat/Montserrat-Bold.ttf'
INTER = CM.INTER; INTER_SB = CM.INTER_SB
SW, SH = 1280, 800
font = CM.font
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TIMINGS = json.load(open(os.path.join(os.path.dirname(ROOT), 'audio', 'voice_timings.json')))

def write_seq(build, name, nframes, fn):
    d = os.path.join(build, 'tex', name)
    os.makedirs(d, exist_ok=True)
    cache = {}
    for f in range(1, nframes + 1):
        p = os.path.join(d, 'f_%04d.png' % f)
        if os.path.exists(p):
            continue
        im = fn(f)
        im.save(p)
    return os.path.join(d, 'f_0001.png')

def write_still(build, name, im):
    d = os.path.join(build, 'tex'); os.makedirs(d, exist_ok=True)
    p = os.path.join(d, name + '.png'); im.save(p); return p

def ease(t): t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)
def t_of(f): return (f - 1) / 30.0

def doodle(d, x, y, w, rows, seed, color=(160, 165, 178), lh=34, th=7):
    """unreadable scribble lines standing in for body text"""
    rnd = random.Random(seed)
    for r in range(rows):
        xx, yy = x, y + r * lh
        end = x + w * (rnd.uniform(0.55, 1.0) if r < rows - 1 else rnd.uniform(0.25, 0.6))
        pts = []
        while xx < end:
            pts.append((xx, yy + rnd.uniform(-th / 2, th / 2))); xx += rnd.uniform(6, 14)
        if len(pts) > 1: d.line(pts, fill=color, width=4, joint='curve')

# ---------------------------------------------------------------- generic apps
def chrome(d, title, W=SW, bar=(238, 240, 246)):
    d.rectangle([0, 0, W, 64], fill=bar)
    for i, c in enumerate(((255, 96, 92), (255, 189, 68), (0, 202, 78))):
        d.ellipse([22 + i * 30, 22, 40 + i * 30, 40], fill=c)
    d.text((140, 18), title, font=font(INTER_SB, 26), fill=(80, 86, 100))

def doc_base(title='Untitled document'):
    im = Image.new('RGB', (SW, SH), (226, 230, 240)); d = ImageDraw.Draw(im)
    chrome(d, title)
    d.rectangle([0, 64, SW, 118], fill=(246, 247, 251))
    for i, w in enumerate((90, 70, 110, 80, 60)):
        d.rounded_rectangle([30 + sum((90, 70, 110, 80, 60)[:i]) + i * 14, 78, 30 + sum((90, 70, 110, 80, 60)[:i]) + i * 14 + w, 104], 10, fill=(228, 231, 240))
    d.rectangle([150, 140, SW - 150, SH], fill=(255, 255, 255))
    return im, d

def screen_shot2(f):
    im, d = doc_base('Untitled document')
    d.text((230, 230), 'Ever since', font=font(INTER, 54), fill=(30, 34, 46))
    x = 230 + d.textlength('Ever since', font=font(INTER, 54)) + 6
    if (f // 15) % 2 == 0:
        d.rectangle([x, 232, x + 4, 296], fill=(20, 24, 36))
    return im

TABS = ['best essay topics', 'essay about nothing', 'how to sound deep', 'college essay tips', 'sample essays', 'am i behind?']
def screen_shot3(f):
    im = Image.new('RGB', (SW, SH), (245, 246, 250)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, SW, 76], fill=(52, 56, 70))
    for i, name in enumerate(TABS):
        f0 = 1 + int((1.0 + 0.2 * i) * 30)
        a = ease((f - f0) / 4.0)
        if a <= 0: continue
        x = 12 + i * 205; y = 14 + int((1 - a) * 18)
        col = tuple(int(52 + (c - 52) * a) for c in ((255, 255, 255) if i == 5 else (96, 102, 120)))
        d.rounded_rectangle([x, y, x + 198, 76], 14, fill=col)
        d.text((x + 12, y + 16), name, font=font(INTER_SB, 17), fill=(30, 34, 46) if i == 5 else (235, 238, 245))
    d.rectangle([0, 76, SW, 140], fill=(255, 255, 255))
    d.rounded_rectangle([140, 90, SW - 140, 126], 18, fill=(236, 238, 245))
    d.rounded_rectangle([320, 250, SW - 320, 320], 36, fill=(255, 255, 255), outline=(210, 214, 226), width=3)
    d.text((360, 268), 'search', font=font(INTER, 30), fill=(160, 166, 180))
    for r in range(3):
        d.rounded_rectangle([320, 380 + r * 110, SW - 320, 470 + r * 110], 18, fill=(232, 235, 244))
        doodle(d, 350, 405 + r * 110, 480, 2, 40 + r, lh=30)
    return im

def screen_shot4(f):
    im, d = doc_base('Sample essay')
    d.text((230, 190), 'How Soccer Taught Me Leadership', font=font(MONT_B, 40), fill=(28, 32, 44))
    doodle(d, 230, 270, 780, 9, 11, lh=44)
    t = t_of(f)
    if 0.3 <= t < 1.6:                                    # selection of the opening lines, then copy
        w = int(780 * ease((t - 0.3) / 0.5))
        ov = Image.new('RGBA', (SW, SH), (0, 0, 0, 0)); o = ImageDraw.Draw(ov)
        o.rectangle([226, 255, 226 + w, 255 + 44 * 3 - 8], fill=(80, 140, 255, 90))
        im = Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB'); d = ImageDraw.Draw(im)
    if 1.0 <= t < 2.4:
        d.rounded_rectangle([SW - 330, SH - 120, SW - 60, SH - 60], 26, fill=(40, 44, 58))
        d.text((SW - 305, SH - 108), 'Copied', font=font(INTER_SB, 28), fill='white')
    return im

# ---- shot 5: browser + bookmark click + Carnile chat
def cursor(im, x, y):
    d = ImageDraw.Draw(im)
    d.polygon([(x, y), (x, y + 38), (x + 10, y + 29), (x + 18, y + 46), (x + 26, y + 42), (x + 18, y + 26), (x + 31, y + 26)], fill=(255, 255, 255), outline=(20, 20, 30))

def avatar_face(size, mouth_open):
    im = Image.new('RGB', (size, size), (205, 214, 240)); d = ImageDraw.Draw(im); s = size / 200
    d.rounded_rectangle([40 * s, 36 * s, 160 * s, 170 * s], 26 * s, fill=(214, 167, 122))
    d.rounded_rectangle([34 * s, 20 * s, 166 * s, 70 * s], 14 * s, fill=(91, 58, 36))
    d.polygon([(104 * s, 20 * s), (112 * s, -2 * s), (124 * s, 22 * s)], fill=(91, 58, 36))
    for x in (74, 126):
        d.rounded_rectangle([(x - 7) * s, 96 * s, (x + 7) * s, 114 * s], 4 * s, fill=(42, 42, 53))
        d.rounded_rectangle([(x - 14) * s, 120 * s, (x + 14) * s, 126 * s], 3 * s, fill=(180, 135, 95))
    d.rounded_rectangle([86 * s, 130 * s, 114 * s, 140 * s], 4 * s, fill=(195, 148, 106))
    mh = (6 + 16 * mouth_open) * s
    d.rounded_rectangle([80 * s, 150 * s, 120 * s, 150 * s + mh], 4 * s, fill=(124, 59, 59))
    d.rounded_rectangle([34 * s, 150 * s + 20 * s, 166 * s, 200 * s], 10 * s, fill=(47, 62, 107))
    return im

def danny_talk_frames():
    return [(int(l['start'] * 30) - 21 * 30 + 1, int(l['end'] * 30) - 21 * 30 + 1) for l in TIMINGS if l['id'] == 7]

def screen_shot5(f):
    t = t_of(f)
    im = Image.new('RGB', (SW, SH), (226, 230, 240)); d = ImageDraw.Draw(im)
    chrome(d, 'Sample essay')
    d.rectangle([0, 64, SW, 112], fill=(246, 247, 251))
    for i, (name, x) in enumerate((('Mail', 30), ('Maps', 150), ('Notes', 270), ('Carnile', 400))):
        if name == 'Carnile':
            CM.orb(d, 420, 88, 13); d.text((444, 74), name, font=font(INTER_SB, 24), fill=(40, 46, 60))
        else:
            d.rounded_rectangle([x, 76, x + 22, 100], 6, fill=(190, 196, 214)); d.text((x + 30, 74), name, font=font(INTER, 24), fill=(90, 96, 110))
    d.rectangle([150, 140, SW - 150, SH], fill=(255, 255, 255)); d.text((230, 190), 'How Soccer Taught Me Leadership', font=font(MONT_B, 36), fill=(28, 32, 44))
    doodle(d, 230, 260, 780, 8, 11, lh=44)
    # cursor travels to the Carnile bookmark, clicks at 1.2 s
    if t < 1.7:
        k = ease((t - 0.35) / 0.85)
        cx, cy = 900 + (440 - 900) * k, 520 + (92 - 520) * k
        if 1.2 <= t < 1.5:
            r = int(10 + 60 * (t - 1.2) / 0.3); d.ellipse([440 - r, 92 - r, 440 + r, 92 + r], outline=(59, 130, 246), width=4)
        cursor(im, cx, cy)
    if t >= 1.5:
        k = (t - 1.5) / (8 / 30.0)
        sc = 0.85 + 0.15 * ease(k)
        if k < 0.6: sc = 0.85 + 0.2 * ease(k / 0.6)
        elif k < 1: sc = 1.05 - 0.05 * ease((k - 0.6) / 0.4)
        else: sc = 1.0
        ts = int(t * 22 * 0)  # placeholder to keep names readable
        st = dict(tick=f, typed='', reply=None, q1=False, q2=False, dots=None)
        if 2.5 <= t < 3.5: st['dots'] = 1
        if t >= 3.5: st['q1'] = True
        reply_full = "I fixed my little brother's bike."
        if 4.6 <= t < 6.2:
            st['typed'] = reply_full[:int((t - 4.6) * 22)]
        if t >= 6.2: st['reply'] = reply_full
        if 6.5 <= t < 7.0: st['dots'] = 2
        if t >= 7.0: st['q2'] = True
        card = CM.draw_chat(st)
        if t >= 3.5 and t < 3.5 + 6 / 30.0:                  # first question lands with a tiny pop
            pass
        w, h = int(CM.CARD_W * sc * 0.92), int(CM.CARD_H * sc * 0.92)
        card = card.resize((w, h), Image.LANCZOS)
        m = CM.rounded_mask(card.size, 26)
        sh = Image.new('RGBA', (w + 60, h + 60), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([30, 36, w + 30, h + 36], 30, fill=(0, 0, 0, 70))
        sh = sh.filter(ImageFilter.GaussianBlur(14))
        px, py = (SW - w) // 2, (SH - h) // 2 + 38
        im.paste(sh, (px - 30, py - 30), sh); im.paste(card, (px, py), m)
        if t >= 4.6 and t < 7.0:                              # inset of Danny's face, top right, mouth only moves during his line
            a, b = danny_talk_frames()[0]
            mo = 0.0
            if a <= f < b: mo = 1.0 if ((f - a) // 3) % 2 == 0 else 0.25
            fc = avatar_face(190, mo); fm = CM.rounded_mask(fc.size, 28)
            im.paste(Image.new('RGB', (206, 206), (255, 255, 255)), (SW - 236, 112), CM.rounded_mask((206, 206), 34))
            im.paste(fc, (SW - 228, 120), fm)
    return im

# ---- shot 6: doc fills up + floating "Your draft" counter panel
def screen_shot6(f):
    im, d = doc_base('My essay')
    k = ease((t_of(f) - 0.3) / 3.7)
    n = int(k * 14)
    d.text((230, 180), 'Fixing things', font=font(MONT_B, 40), fill=(28, 32, 44))
    rnd = random.Random(5)
    for r in range(n):
        ln = 780 * (rnd.uniform(0.7, 1.0) if r < 13 else 0.4)
        sub = min(1.0, k * 14 - r)
        doodle(d, 230, 260 + r * 38, ln * max(0.05, sub), 1, 100 + r, lh=38, color=(70, 78, 98))
    if (f // 6) % 2 == 0: d.rectangle([230 + 80, 262 + min(n, 13) * 38, 234 + 80, 296 + min(n, 13) * 38], fill=(20, 24, 36))
    return im

def panel_shot6(f):
    W_, H_ = 600, 740
    im = Image.new('RGB', (W_, H_), (253, 253, 254)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, W_ - 1, 90], 0, fill=(243, 245, 250))
    d.text((34, 24), 'Your draft', font=font(MONT_B, 38), fill=(30, 34, 46))
    doodle(d, 40, 130, 520, 11, 77, lh=46, color=(176, 182, 196))
    t = t_of(f)
    cnt = int(650 * ease((t - 0.5) / 3.5))
    d.rounded_rectangle([34, H_ - 120, W_ - 34, H_ - 34], 24, fill=(236, 240, 252))
    txt = '%d / 650' % cnt
    d.text((64, H_ - 106), txt, font=font(MONT_XB, 46), fill=(40, 70, 160) if cnt < 650 else (22, 140, 100))
    if t >= 4.0:
        k = ease((t - 4.0) / 0.25)
        r = int(34 * k); cx, cy = W_ - 90, H_ - 77
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(34, 160, 110))
        if k > 0.7:
            d.line([(cx - 14, cy + 1), (cx - 4, cy + 12), (cx + 16, cy - 12)], fill='white', width=7, joint='curve')
    return im

# ---- shot 7: generic application page, cursor hovers over Submit (never clicks it)
def screen_shot7(f):
    t = t_of(f)
    im = Image.new('RGB', (SW, SH), (243, 245, 250)); d = ImageDraw.Draw(im)
    chrome(d, 'Application Portal - Review')
    d.rectangle([0, 64, SW, 130], fill=(255, 255, 255))
    d.text((60, 82), 'Review and submit', font=font(MONT_B, 32), fill=(30, 34, 46))
    for i, nm in enumerate(('Profile', 'Activities', 'Essay', 'Review')):
        x = 640 + i * 150
        d.ellipse([x, 84, x + 26, 110], fill=(34, 160, 110) if i < 3 else (59, 130, 246))
        d.text((x + 34, 84), nm, font=font(INTER, 20), fill=(90, 96, 110))
    d.rounded_rectangle([60, 170, SW - 60, 560], 26, fill=(255, 255, 255))
    d.text((100, 200), 'Your essay', font=font(INTER_SB, 30), fill=(30, 34, 46))
    doodle(d, 100, 270, 1000, 7, 31, lh=38, color=(176, 182, 196))
    hov = t >= 1.3
    bx = [SW - 400, 620, SW - 70, 710]
    d.rounded_rectangle(bx, 20, fill=(37, 99, 235) if hov else (59, 130, 246))
    d.text((bx[0] + 78, 641), 'Submit', font=font(MONT_B, 34), fill='white')
    k = ease((t - 0.2) / 1.2)
    cx, cy = 560 + (bx[0] + 130 - 560) * k, 440 + (668 - 440) * k
    if hov and t < 1.6:
        pass
    cursor(im, cx, cy)
    return im

# ---------------------------------------------------------------- static decals
def calendar_png():
    im = Image.new('RGB', (520, 600), (252, 250, 245)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 520, 110], fill=(229, 72, 77)); d.text((30, 26), 'DEC', font=font(MONT_XB, 56), fill='white')
    for i, c in enumerate('SMTWTFS'): d.text((38 + i * 66, 130), c, font=font(MONT_B, 26), fill=(120, 120, 130))
    for dn in range(1, 32):
        i = dn + 1; col, row = i % 7, i // 7
        d.text((34 + col * 66, 180 + row * 70), str(dn), font=font(MONT_B, 30), fill=(60, 62, 74))
    col, row = (14 + 1) % 7, (14 + 1) // 7
    cx, cy = 34 + col * 66 + 18, 180 + row * 70 + 20
    d.ellipse([cx - 32, cy - 32, cx + 32, cy + 32], outline=(229, 72, 77), width=7)
    return im

def badge_png(txt='6'):
    im = Image.new('RGBA', (256, 256), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([8, 8, 248, 248], fill=(229, 72, 77, 255), outline=(255, 255, 255, 255), width=10)
    fnt = font(MONT_XB, 150); w = d.textlength(txt, font=fnt)
    d.text((128 - w / 2, 128 - 92), txt, font=fnt, fill='white')
    return im

def clock_png():
    im = Image.new('RGB', (512, 512), (250, 247, 240)); d = ImageDraw.Draw(im)
    d.ellipse([6, 6, 506, 506], fill=(250, 247, 240), outline=(60, 62, 74), width=10)
    for i in range(12):
        a = math.radians(i * 30); r0, r1 = 210, 240 if i % 3 == 0 else 226
        d.line([(256 + r0 * math.sin(a), 256 - r0 * math.cos(a)), (256 + r1 * math.sin(a), 256 - r1 * math.cos(a))], fill=(60, 62, 74), width=10 if i % 3 == 0 else 5)
    return im

def vignette_png():
    W_, H_ = 256, 512
    im = Image.new('L', (W_, H_)); px = im.load()
    for y in range(H_):
        for x in range(W_):
            dx, dy = (x - W_ / 2) / (W_ / 2), (y - H_ / 2) / (H_ / 2)
            r = math.sqrt(dx * dx + dy * dy) / 1.2
            px[x, y] = int(255 * max(0.0, min(1.0, (r - 0.45) / 0.7)) ** 1.5)
    return im.convert('RGB')

def sample_essay_page_png(seed):
    im = Image.new('RGB', (420, 560), (250, 250, 252)); d = ImageDraw.Draw(im)
    d.text((34, 34), 'How Soccer Taught Me Leadership', font=font(MONT_B, 24), fill=(40, 44, 58))
    doodle(d, 34, 110, 350, 12, seed, lh=36)
    return im.filter(ImageFilter.GaussianBlur(0.8))
