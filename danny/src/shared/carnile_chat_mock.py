# MOCK UI - replace with real Carnile screenshot
"""Isolated Carnile chat component. Layout copied from the supplied 'Ask Carnile' panel screenshot (blue orb, 'Ask Carnile / Find your way in',
'Carnile asked', rounded input bar 'Answer, or ask anything about the page', round blue send button).
It ONLY shows Carnile's two questions and Danny's short answer: no essay text, no suggestions, no quick-reply pills, no 'write for me' button.
To swap in a real screenshot later, make draw_chat() return a PIL image of the same size (CARD_W x CARD_H) loaded from the screenshot.
Pure function of the frame number -> deterministic."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math

INTER = '/usr/share/fonts/opentype/inter/Inter-Regular.otf'
INTER_SB = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
CARD_W, CARD_H = 760, 740
BLUE, BLUE_L, GREY, INK = (59, 130, 246), (147, 197, 253), (107, 114, 128), (17, 24, 39)
_f = {}
def font(p, s):
    k = (p, s)
    if k not in _f: _f[k] = ImageFont.truetype(p, s)
    return _f[k]

def orb(d, x, y, r):
    for i in range(r, 0, -1):
        t = i / r
        c = tuple(int(BLUE[j] * (1 - 0.35 * (1 - t)) + 255 * 0.0 + (BLUE_L[j] - BLUE[j]) * 0.5 * (1 - t) * 0.6) for j in range(3))
        d.ellipse([x - i, y - i, x + i, y + i], fill=c)

def wrap(text, fnt, maxw, d):
    lines, cur = [], ''
    for w in text.split(' '):
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=fnt) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur)
    return lines

def bubble_left(img, y, text, scale=1.0):
    d = ImageDraw.Draw(img)
    fnt = font(INTER, 31)
    lines = wrap(text, fnt, 470, d)
    h = 28 + 42 * len(lines)
    d.text((60, y), 'Carnile asked', font=font(INTER, 22), fill=GREY)
    top = y + 34
    d.rounded_rectangle([54, top, 54 + 540, top + h], 28, fill=(241, 242, 247))
    for i, ln in enumerate(lines):
        d.text((82, top + 16 + 42 * i), ln, font=fnt, fill=(75, 85, 99))
    return top + h + 22

def bubble_right(img, y, text):
    d = ImageDraw.Draw(img)
    fnt = font(INTER_SB, 31)
    tw = d.textlength(text, font=fnt)
    w = int(tw + 56); x1 = CARD_W - 50
    d.rounded_rectangle([x1 - w, y, x1, y + 72], 30, fill=BLUE)
    d.text((x1 - w + 28, y + 18), text, font=fnt, fill=(255, 255, 255))
    return y + 72 + 22

def dots(img, y, k):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([54, y, 54 + 150, y + 72], 32, fill=(241, 242, 247))
    for i in range(3):
        a = 0.5 + 0.5 * math.sin(k * 0.45 - i * 0.9)
        c = int(190 - 70 * a)
        r = 8 + int(3 * a)
        d.ellipse([92 + i * 36 - r, y + 36 - r, 92 + i * 36 + r, y + 36 + r], fill=(c, c + 4, c + 12))
    return y + 94

def draw_chat(state):
    """state: dict(q1=bool, q2=bool, dots=None|1|2, typed=str, reply=str|None, tick=int)"""
    img = Image.new('RGB', (CARD_W, CARD_H), (253, 253, 254))
    d = ImageDraw.Draw(img)
    orb(d, 62, 60, 26)
    d.text((110, 28), 'Ask Carnile', font=font(INTER_SB, 31), fill=INK)
    d.text((110, 66), 'Find your way in', font=font(INTER, 24), fill=GREY)
    d.line([(CARD_W - 64, 46), (CARD_W - 40, 70)], fill=GREY, width=4); d.line([(CARD_W - 40, 46), (CARD_W - 64, 70)], fill=GREY, width=4)
    d.line([(0, 112), (CARD_W, 112)], fill=(229, 231, 235), width=2)
    y = 138
    if state.get('dots') == 1: y = dots(img, y, state['tick'])
    if state.get('q1'): y = bubble_left(img, y, "What's something you did this week that nobody asked you to do?")
    if state.get('reply'): y = bubble_right(img, y, state['reply'])
    if state.get('dots') == 2: y = dots(img, y, state['tick'])
    if state.get('q2'): y = bubble_left(img, y, 'Why did you do that?')
    # input bar
    d.line([(0, CARD_H - 160), (CARD_W, CARD_H - 160)], fill=(229, 231, 235), width=2)
    d.rounded_rectangle([34, CARD_H - 132, CARD_W - 34, CARD_H - 52], 40, fill=(240, 241, 247))
    typed = state.get('typed', '')
    if typed:
        d.text((66, CARD_H - 112), typed, font=font(INTER, 31), fill=INK)
        if (state['tick'] // 8) % 2 == 0:
            x = 66 + d.textlength(typed, font=font(INTER, 31)); d.line([(x + 3, CARD_H - 112), (x + 3, CARD_H - 72)], fill=BLUE, width=3)
    else:
        d.text((66, CARD_H - 112), 'Answer, or ask anything about the page', font=font(INTER, 29), fill=(156, 163, 175))
    d.ellipse([CARD_W - 130, CARD_H - 122, CARD_W - 54, CARD_H - 62], fill=BLUE if typed else BLUE_L)
    d.line([(CARD_W - 108, CARD_H - 92), (CARD_W - 76, CARD_H - 92)], fill='white', width=4)
    d.line([(CARD_W - 90, CARD_H - 106), (CARD_W - 74, CARD_H - 92), (CARD_W - 90, CARD_H - 78)], fill='white', width=4, joint='curve')
    return img

def rounded_mask(size, r):
    m = Image.new('L', size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, size[0] - 1, size[1] - 1], r, fill=255)
    return m
