#!/usr/bin/env python3
"""Test style 'pov': second-person suspense story in flat cartoon panels with big word-chunk captions
(ref: @stickmotion.anim top reels, SY 12/20). The A/B choice bar is visible from frame 0; the story plays
in short panels; one panel holds a hidden clue that makes one choice right. Ends on the A/B card.
style.json: seed, hook, choices [A, B], beats [{panel, cap, key, sec, ...}], cta, sub, share.
Panels: phone (time, sender, text), calendar (title, text), door (peephole figure), app (title, text).
Usage: python3 -I kit/style_pov.py <abs dir with style.json>"""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fmt_common import *

BG = (18, 22, 40, 255); INK = (235, 238, 250); KEY = (255, 205, 60); PINK = (255, 95, 150); CYAN = (90, 210, 255)


def F(w, s): return S.F(w, s)


def panel(kind, b, t):
    im = Image.new('RGBA', (W, 1000), (34, 40, 70, 255)); d = ImageDraw.Draw(im)
    if kind == 'phone':
        d.rounded_rectangle([290, 40, 790, 960], 60, fill=(20, 20, 26, 255)); d.rounded_rectangle([310, 60, 770, 940], 46, fill=(60, 80, 140, 255))
        d.text((540, 200), b['time'], font=F('Bold', 110), fill=(255, 255, 255), anchor='mm')
        y = 360 + max(0, 30 - t * 120)
        d.rounded_rectangle([330, y, 750, y + 190], 30, fill=(245, 245, 250, 255))
        d.text((360, y + 40), b['sender'], font=F('Bold', 34), fill=(40, 40, 50), anchor='lm')
        for k, ln_ in enumerate(b['text']): d.text((360, y + 95 + k * 46), ln_, font=F('Medium', 34), fill=(60, 60, 70), anchor='lm')
    elif kind == 'calendar':
        d.rounded_rectangle([170, 80, 910, 920], 30, fill=(250, 248, 240, 255)); d.rectangle([170, 80, 910, 210], fill=(230, 70, 70, 255))
        d.text((540, 145), b['title'], font=F('Black', 60), fill=(255, 255, 255), anchor='mm')
        for r in range(5):
            for c in range(7):
                x, y = 200 + c * 100, 240 + r * 130; d.rectangle([x, y, x + 90, y + 120], outline=(220, 215, 205, 255), width=3)
                n = r * 7 + c + 1
                if n <= 31: d.text((x + 12, y + 10), str(n), font=F('Bold', 28), fill=(120, 120, 120))
        d.rounded_rectangle([200 + 0 * 100, 240 + 3 * 130 + 60, 200 + 5 * 100 - 10, 240 + 3 * 130 + 110], 20, fill=(90, 170, 255, 255))
        d.text((440, 240 + 3 * 130 + 85), b['text'], font=F('Black', 34), fill=(255, 255, 255), anchor='mm')
    elif kind == 'door':
        d.rectangle([0, 0, W, 1000], fill=(30, 30, 40, 255)); d.ellipse([190, 150, 890, 850], fill=(10, 10, 14, 255))
        d.ellipse([230, 190, 850, 810], fill=(60, 66, 80, 255))
        sway = 6 * math.sin(t * 3)
        d.ellipse([480 + sway, 300, 600 + sway, 420], fill=(14, 14, 18, 255)); d.rounded_rectangle([430 + sway, 410, 650 + sway, 760], 60, fill=(14, 14, 18, 255))
        d.rectangle([470 + sway, 560, 610 + sway, 680], fill=(150, 110, 70, 255)); d.line([(470 + sway, 600), (610 + sway, 600)], fill=(110, 80, 50, 255), width=6)
        d.text((540, 900), '(현관 렌즈)', font=F('Bold', 34), fill=(150, 150, 160), anchor='mm')
    elif kind == 'app':
        d.rounded_rectangle([290, 40, 790, 960], 60, fill=(20, 20, 26, 255)); d.rounded_rectangle([310, 60, 770, 940], 46, fill=(250, 250, 252, 255))
        d.rectangle([310, 100, 770, 200], fill=(255, 210, 60, 255)); d.text((540, 150), b['title'], font=F('Black', 44), fill=(30, 30, 30), anchor='mm')
        d.rectangle([380, 330, 700, 560], outline=(190, 190, 200, 255), width=8); d.line([(380, 330), (540, 420), (700, 330)], fill=(190, 190, 200, 255), width=8)
        for k, ln_ in enumerate(b['text']): d.text((540, 650 + k * 60), ln_, font=F('Bold', 44), fill=(60, 60, 70), anchor='mm')
    return im


def build(ep):
    v = json.load(open(f'{ep}/style.json')); os.makedirs(f'{ep}/.build-loop', exist_ok=True)
    beats = v['beats']; END = float(v.get('end_sec', 4.0))
    starts = np.cumsum([0] + [b['sec'] for b in beats]); LEN = float(starts[-1] + END)
    base = Image.new('RGBA', (W, H), BG); d = ImageDraw.Draw(base)
    d.text((W / 2, 70), '퇴근 후 사건파일 · 너라면?', font=F('Bold', 32), fill=(150, 160, 200), anchor='mm')
    d.text((W / 2, 150), v['hook'], font=F('Black', 66), fill=INK, anchor='mm')
    def choices(dr, y, big=False):
        for k, (lab, txt) in enumerate(zip('AB', v['choices'])):
            col = CYAN if k == 0 else PINK; h = 110 if big else 84; yy = y + k * (h + 22)
            dr.rounded_rectangle([110, yy, W - 110, yy + h], h // 2, fill=(20, 26, 50, 255), outline=col, width=6)
            dr.rounded_rectangle([130, yy + 12, 130 + h - 24, yy + h - 12], (h - 24) // 2, fill=col)
            dr.text((130 + (h - 24) / 2, yy + h / 2), lab, font=F('Black', 46 if big else 38), fill=(20, 20, 30), anchor='mm')
            dr.text((150 + h, yy + h / 2), txt, font=F('Black', 50 if big else 42), fill=(255, 255, 255), anchor='lm')
    choices(d, 220)

    def frame(t):
        fr = base.copy(); d = ImageDraw.Draw(fr)
        i = int(np.searchsorted(starts, t, side='right') - 1)
        if i < len(beats):
            b = beats[i]; lt = t - starts[i]
            fr.alpha_composite(panel(b['panel'], b, lt), (0, 440))
            words = b['cap'].split(' '); key = b.get('key', '')
            fnt = F('Black', 78); tw = sum(d.textlength(w + ' ', font=fnt) for w in words); x = (W - tw) / 2; y = 1540
            for w in words:
                c = KEY if key and key in w else (255, 255, 255)
                d.text((x, y), w, font=fnt, fill=c, anchor='lm', stroke_width=8, stroke_fill=(0, 0, 0)); x += d.textlength(w + ' ', font=fnt)
        else:
            d.rectangle([0, 440, W, 1440], fill=(10, 12, 24, 255))
            d.text((W / 2, 560), '여러분이라면?', font=F('Black', 90), fill=KEY, anchor='mm')
            choices(d, 700, big=True)
            d.text((W / 2, 1040), v['cta'], font=F('Black', 66), fill=(255, 255, 255), anchor='mm')
            d.text((W / 2, 1130), v['sub'], font=F('Medium', 38), fill=(170, 180, 210), anchor='mm')
            d.text((W / 2, 1210), v['share'], font=F('Bold', 40), fill=KEY, anchor='mm')
        dd = ImageDraw.Draw(fr); dd.rectangle([0, H - 14, W * t / LEN, H], fill=PINK)
        return fr

    SR = R.SR; n = int(LEN * SR); mix = R.bgm(LEN + 1.0, v.get('seed', 1))[:n].copy() * 0.35
    L = int(0.12 * SR); tt = np.arange(L) / SR; ping = np.sin(2 * np.pi * 880 * tt) * np.exp(-tt * 30) * 0.5
    for st in starts[:-1]:
        a = int(st * SR); mix[a:a + L] += ping[:max(0, n - a)]
    write_av(f'{ep}/loop.mp4', frame, LEN, norm(mix), {'start': 0.0, 'b2': float(starts[2]) + 0.8, 'end': LEN - 0.5}, f'{ep}/.build-loop')
    print('pov ok', round(LEN, 1))


if __name__ == '__main__':
    build(sys.argv[1])
