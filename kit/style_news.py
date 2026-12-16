#!/usr/bin/env python3
"""Test style: breaking-news screen. '사건파일 뉴스' studio graphics: LIVE badge, red 속보 banner that wipes in,
headline lower-third, scrolling ticker with the CTA, clock. Question + numbered choices on a news board.
Usage: python3 -I kit/style_news.py <abs dir with style.json>"""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fmt_common import *

RED = (214, 28, 40, 255); NAVY = (14, 24, 52, 255); WH = (255, 255, 255, 255); GOLD = (255, 200, 60, 255)


def build(ep):
    v = json.load(open(f'{ep}/style.json')); os.makedirs(f'{ep}/.build-loop', exist_ok=True)
    LEN = float(v.get('len', 10)); F = S.F
    spr = trim(Image.open(v['sprite']).convert('RGBA')); w = v.get('sprite_w', 760); spr = spr.resize((w, round(spr.height * w / spr.width)), Image.LANCZOS)
    base = Image.new('RGBA', (W, H), NAVY); d = ImageDraw.Draw(base)
    for y in range(H):   # studio gradient
        c = int(30 * (1 - abs(y - 700) / 1200)); d.line([(0, y), (W, y)], fill=(14 + c, 24 + c, 52 + 2 * c, 255))
    for k in range(9): d.line([(k * 140 - 200, 1300), (k * 140 + 300, 0)], fill=(40, 60, 110, 255), width=2)
    d.rectangle([0, 0, W, 150], fill=(8, 14, 32, 255))
    d.rounded_rectangle([40, 45, 170, 105], 10, fill=RED); d.text((105, 75), 'LIVE', font=F('Black', 38), fill=WH, anchor='mm')
    d.text((195, 75), '사건파일 뉴스', font=F('ExtraBold', 44), fill=WH, anchor='lm')
    d.text((W - 40, 75), f"CASE No.{v['case']}", font=F('Bold', 32), fill=GOLD, anchor='rm')
    board_y = 240; d.rounded_rectangle([60, board_y, W - 60, board_y + spr.height + 40], 24, fill=(230, 236, 248, 255)); base.alpha_composite(spr, (int(W / 2 - spr.width / 2), board_y + 20))
    ly = board_y + spr.height + 70
    tick_txt = ('   ●   '.join(v['ticker']) + '   ●   ') * 3; ft = F('Bold', 40); tw = ImageDraw.Draw(base).textlength(('   ●   '.join(v['ticker']) + '   ●   '), font=ft)

    def frame(t):
        fr = base.copy(); d = ImageDraw.Draw(fr)
        # 속보 banner wipes in
        p = min(1, t / 0.5); bx = int(-W + W * ease(p)) if p < 1 else 0
        d.rectangle([bx, ly, bx + 260, ly + 100], fill=RED); d.text((bx + 130, ly + 50), '속보', font=F('Black', 62), fill=WH, anchor='mm')
        d.rectangle([bx + 260, ly, bx + W, ly + 100], fill=WH)
        f = F('ExtraBold', 50 if len(v['hook']) <= 16 else 42); d.text((bx + 290, ly + 50), v['hook'], font=f, fill=(15, 15, 25), anchor='lm')
        y = ly + 150
        if True:
            for k, q in enumerate(v['question']): d.text((W / 2, y + k * 70), q, font=F('Bold', 54), fill=WH, anchor='mm')
        y += len(v['question']) * 70 + 40
        for j, o in enumerate(v['options']):
            if t < 0.2 + j * 0.25: continue
            yy = y + j * 120; d.rounded_rectangle([90, yy, W - 90, yy + 100], 14, fill=(36, 52, 98, 255), outline=(110, 130, 185, 255), width=2)
            d.rectangle([90, yy, 190, yy + 100], fill=GOLD); d.text((140, yy + 50), str(j + 1), font=F('Black', 56), fill=(15, 15, 25), anchor='mm')
            d.text((220, yy + 50), o, font=F('Bold', 48), fill=WH, anchor='lm')
        y += len(v['options']) * 120 + 30
        d.text((W / 2, y + 30), v['cta'], font=F('Black', 66), fill=GOLD, anchor='mm')
        d.text((W / 2, y + 105), v['sub'], font=F('Medium', 38), fill=(200, 210, 230), anchor='mm')
        # ticker
        d.rectangle([0, H - 170, W, H - 90], fill=(255, 255, 255, 255)); d.rectangle([0, H - 170, 200, H - 90], fill=RED)
        off = (t * 160) % tw; d.text((220 - off, H - 130), tick_txt, font=ft, fill=(15, 15, 25), anchor='lm')
        d.rectangle([0, H - 170, 200, H - 90], fill=RED); d.text((100, H - 130), 'NEWS', font=F('Black', 44), fill=WH, anchor='mm')
        d.rectangle([0, H - 90, W, H], fill=(8, 14, 32, 255)); d.text((40, H - 45), v['share'], font=F('Bold', 36), fill=GOLD, anchor='lm')
        sec = max(0, math.ceil(LEN - t)); d.text((W - 40, H - 45), f'00:{sec:02d}', font=F('Black', 44), fill=RED if sec <= 3 else WH, anchor='rm')
        return fr

    n = int(LEN * R.SR); x = int(1.0 * R.SR)
    m = R.bgm(LEN + 1.0, v.get('seed', 1)); music = m[:n].copy(); fade = np.linspace(0, 1, x)
    music[:x] = music[:x] * fade + m[n:n + x] * (1 - fade); mix = music * 0.45
    L = int(0.35 * R.SR); tt = np.arange(L) / R.SR
    sting = 0.5 * (np.sin(2 * np.pi * 523 * tt) + np.sin(2 * np.pi * 784 * tt)) * np.exp(-tt / 0.12)
    mix[:L] += sting; a = int(0.25 * R.SR); mix[a:a + L] += 0.8 * np.sin(2 * np.pi * 1046 * tt) * np.exp(-tt / 0.1)
    Lt = int(0.04 * R.SR); tone = 0.2 * np.sin(2 * np.pi * 1500 * np.arange(Lt) / R.SR) * np.exp(-np.arange(Lt) / (0.01 * R.SR))
    for s in range(1, int(LEN)): a = int(s * R.SR); mix[a:a + Lt] += tone * (1.6 if s >= LEN - 3 else 0.8)
    write_av(f'{ep}/loop.mp4', frame, LEN, norm(mix), {'start': 0.3, 'mid': LEN / 2, 'end': LEN - 1 / FPS}, f'{ep}/.build-loop')
    print('news ok')


if __name__ == '__main__':
    build(sys.argv[1])
