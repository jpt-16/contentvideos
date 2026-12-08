#!/usr/bin/env python3
"""Render animated captions (transparent PNG sequence, 1080x1920, 30 fps) and write overlay_text.json.
Narrator lines: y=1250 (5-7 words at a time). Key overlay captions (overlay_text.json): small slot above at y=1040."""
import json, os, sys, math, re
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT = '/home/user/contentvideos'
OUT = sys.argv[1] if len(sys.argv) > 1 else ROOT + '/danny/build/captions'
FPS = 30; W, H = 1920 and 1080, 1920; NF = 1230
FONT = '/usr/share/fonts/truetype/montserrat/Montserrat-ExtraBold.ttf'
YEL = (255, 212, 0); WHT = (255, 255, 255)
IMPACTS = [4.6, 19.2]
V = json.load(open(ROOT + '/audio/voice_timings.json'))

KEY = [  # text, start, end, shot, hint, highlight, render_text
 ("HE DOESN'T CARE", 0, 6, 1, 'slide-up pop', ['CARE'], None),
 ("650 WORDS", 6, 11, 2, 'slide-up pop', ['650'], None),
 ("DAY 3, 2 AM", 11, 16, 3, 'slide-up pop', ['2', 'AM'], None),
 ("4,000 SENIORS", 16, 21, 4, 'slide-up pop, small scale pop on 4,000 at 19.2s', ['4,000'], None),
 ("CARNILE: What's something you did this week that nobody asked you to do?", 21, 30, 5, 'fade in with the question bubble', ['nobody'], "NOBODY ASKED YOU"),
 ("650 / 650", 30, 35, 6, 'check-pop on 650 / 650 at 34.0s', ['650'], None)]
json.dump([dict(text=t, start=s, end=e, shot=sh, animation_hint=h, highlight_words=hl) for t, s, e, sh, h, hl, _ in KEY],
          open(ROOT + '/danny/overlay_text.json', 'w'), indent=1)

def chunks(text, maxw=6):
    ws = text.split(); n = len(ws)
    if n <= 7: return [ws]
    k = math.ceil(n / maxw); size = math.ceil(n / k)
    return [ws[i:i + size] for i in range(0, n, size)]
NARR_HL = {'SIX', 'TWO', 'THREE', 'DAY', 'DOESN\'T', 'CARE', 'NONE', 'FOUR', 'THOUSAND', '650', 'SUBMIT'}
items = []  # dict(words, start, end, y, size_max, hl)
for v in V:
    if v['speaker'] != 'narrator': continue
    cs = chunks(re.sub(r'[“”]', '', v['text']).upper())
    tot = sum(len(' '.join(c)) for c in cs); t = v['start']; span = v['end'] - v['start']
    for c in cs:
        d = span * len(' '.join(c)) / tot
        items.append(dict(words=c, start=t, end=t + d, y=1250, size=84, hl={w.strip('.,!?').upper() for w in c} & NARR_HL, key=False)); t += d
for text, s, e, sh, h, hl, rt in KEY:
    t = (rt or text).upper()
    items.append(dict(words=t.split(), start=s + 0.1, end=e - 0.1, y=1040, size=76, hl={w.upper() for w in (hl if not rt else ['nobody'])}, key=True))
# NARRATOR items win in time; key captions sit in a separate slot so no clash.

def layout(words, size):
    f = ImageFont.truetype(FONT, size)
    d = ImageDraw.Draw(Image.new('L', (4, 4)))
    sp = d.textlength(' ', font=f)
    lines = [[]]; wid = 0
    for w in words:
        lw = d.textlength(w, font=f)
        if lines[-1] and wid + sp + lw > 900: lines.append([]); wid = 0
        wid += (sp if lines[-1] else 0) + lw; lines[-1].append((w, lw))
    return f, sp, lines
def fit(words, size):
    while True:
        f, sp, lines = layout(words, size)
        if len(lines) <= 2 or size <= 56: return f, sp, lines, size
        size -= 2
cache = {}
def base(it, flash):
    key = (id(it), flash)
    if key in cache: return cache[key]
    f, sp, lines, size = fit(it['words'], it['size'])
    lh = int(size * 1.18); th = lh * len(lines)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    shadow = Image.new('L', (W, H), 0)
    y0 = it['y'] - th // 2
    sd = ImageDraw.Draw(shadow); d = ImageDraw.Draw(lay)
    for li, ln in enumerate(lines):
        tw = sum(w for _, w in ln) + sp * (len(ln) - 1); x = (W - tw) / 2; y = y0 + li * lh
        for w, lw in ln:
            col = YEL if (flash or w.strip('.,!?:').upper() in it['hl']) else WHT
            sd.text((x, y + 8), w, font=f, fill=150, stroke_width=6)
            d.text((x, y), w, font=f, fill=col, stroke_width=6, stroke_fill=(0, 0, 0))
            x += lw + sp
    sh = shadow.filter(ImageFilter.GaussianBlur(7))
    out = Image.new('RGBA', (W, H), (0, 0, 0, 0)); out.putalpha(sh)
    out = Image.alpha_composite(out, lay)
    cache[key] = out
    if len(cache) > 40: cache.pop(next(iter(cache)))
    return out

os.makedirs(OUT, exist_ok=True)
blank = Image.new('RGBA', (W, H), (0, 0, 0, 0)); blank.save(OUT + '/blank.png')
flash = {f for t in IMPACTS for f in range(round(t * FPS), round(t * FPS) + 3)}
for fr in range(NF):
    t = fr / FPS
    layers = []
    for it in items:
        a, b = it['start'] * FPS, it['end'] * FPS
        if a - 0.01 <= fr < b:
            k_in = min(1, (fr - a) / 4); k_out = min(1, (b - 1 - fr) / 4 + 0.0001) if b - fr <= 5 else 1
            k = max(0, min(k_in, k_out))
            e = 1 - (1 - k) ** 3
            layers.append((it, e))
    p = f'{OUT}/frame_{fr + 1:04d}.png'
    if os.path.lexists(p): os.remove(p)
    if not layers: os.symlink(OUT + '/blank.png', p); continue
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    for it, e in layers:
        im = base(it, fr in flash)
        if e < 1:
            im = im.copy(); al = im.getchannel('A').point(lambda v: int(v * e)); im.putalpha(al)
        img.alpha_composite(im, (0, int(round((1 - e) * 26))))
    img.save(p)
print('captions done', len(items))
