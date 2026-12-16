#!/usr/bin/env python3
"""Test style: story-first mini case with a recurring detective ('퇴근 탐정'), numbered episodes and a
next-case teaser that gives a reason to follow. Scenes: title card -> 3 story beats over a night-office
scene -> suspects' statements -> question + choices -> '다음 사건' teaser. ~16 s.
Usage: python3 -I kit/style_story.py <abs dir with story.json>"""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fmt_common import *

WH = (245, 245, 240, 255); YEL = (255, 210, 90, 255); RED = (230, 60, 60, 255); BG = (12, 14, 22, 255)


def office(rng):
    im = Image.new('RGBA', (W, H), (16, 20, 34, 255)); d = ImageDraw.Draw(im)
    for y in range(H): c = int(18 * y / H); d.line([(0, y), (W, y)], fill=(16 + c, 20 + c, 38 + c, 255))
    for bx in range(-40, W, 230):   # city windows behind
        top = int(rng.integers(300, 700)); d.rectangle([bx, top, bx + 200, 1300], fill=(26, 32, 52, 255))
        for wy in range(top + 30, 1280, 70):
            for wx in range(bx + 20, bx + 190, 50):
                if rng.random() < 0.35: d.rectangle([wx, wy, wx + 28, wy + 38], fill=(255, 214, 120, 255))
    d.rectangle([0, 1300, W, H], fill=(30, 26, 30, 255))
    d.rectangle([120, 1180, 960, 1320], fill=(60, 48, 40, 255)); d.rectangle([150, 1320, 190, 1600], fill=(50, 40, 34, 255)); d.rectangle([890, 1320, 930, 1600], fill=(50, 40, 34, 255))
    d.rounded_rectangle([380, 1020, 700, 1190], 10, fill=(40, 44, 56, 255)); d.rectangle([400, 1040, 680, 1170], fill=(90, 160, 220, 255))
    d.polygon([(470, 1190), (610, 1190), (640, 1215), (440, 1215)], fill=(70, 74, 86, 255))
    return im


def detective():
    im = Image.new('RGBA', (300, 420)); d = ImageDraw.Draw(im)
    d.polygon([(60, 420), (240, 420), (220, 200), (80, 200)], fill=(150, 110, 70, 255))   # trench coat
    d.ellipse([95, 90, 205, 200], fill=(255, 214, 180, 255))
    d.ellipse([40, 70, 260, 120], fill=(70, 60, 50, 255)); d.rounded_rectangle([90, 10, 210, 95], 20, fill=(70, 60, 50, 255)); d.rectangle([90, 70, 210, 85], fill=(30, 30, 30, 255))
    d.ellipse([120, 130, 136, 146], fill=(20, 20, 20, 255)); d.ellipse([164, 130, 180, 146], fill=(20, 20, 20, 255))
    d.ellipse([170, 230, 260, 320], outline=(200, 200, 210, 255), width=10); d.line([(245, 305), (290, 370)], fill=(90, 70, 50, 255), width=14)
    return im


def build(ep):
    v = json.load(open(f'{ep}/story.json')); os.makedirs(f'{ep}/.build-loop', exist_ok=True)
    rng = np.random.default_rng(v.get('seed', 1)); LEN = float(v.get('len', 16)); F = S.F
    bg = office(rng); det = detective()
    beats = v['beats']; t_beat = [1.6 + k * 1.6 for k in range(len(beats))]; t_sus = t_beat[-1] + 1.8
    t_q = t_sus + 1.2 * len(v['statements']) + 0.6; t_next = LEN - 2.6

    def typed(s, t0, t, cps=18): return s[:max(0, int((t - t0) * cps))]

    def frame(t):
        if t < 1.6:   # title card
            fr = Image.new('RGBA', (W, H), BG); d = ImageDraw.Draw(fr)
            d.text((W / 2, 700), '퇴근 후 사건파일', font=F('Bold', 46), fill=(170, 170, 180), anchor='mm')
            d.text((W / 2, 820), f"퇴근 탐정 사건 #{v['ep']}", font=F('Black', 92), fill=YEL, anchor='mm')
            d.text((W / 2, 950), v['title'], font=F('ExtraBold', 70), fill=WH, anchor='mm')
            d.text((W / 2, 1150), v['hook'], font=F('Bold', 46), fill=RED, anchor='mm')
            return fr
        fr = bg.copy(); d = ImageDraw.Draw(fr)
        d.rounded_rectangle([30, 40, 500, 110], 16, fill=(0, 0, 0, 255)); d.text((55, 75), f"퇴근 탐정 사건 #{v['ep']} · {v['title']}", font=F('Bold', 32), fill=YEL, anchor='lm')
        if t < t_sus:   # story beats as subtitles, detective on the right
            fr.alpha_composite(det, (W - 340, 880 + int(6 * math.sin(t * 3))))
            for k, b in enumerate(beats):
                if t < t_beat[k]: break
                y = 220 + k * 150; s = typed(b, t_beat[k], t)
                d.rounded_rectangle([50, y, W - 50, y + 120], 22, fill=(0, 0, 0, 255)); d.text((90, y + 60), s, font=F('Bold', 46), fill=WH, anchor='lm')
            return fr
        # suspects + question
        sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle([0, 0, W, H], fill=(0, 0, 0, 170)); fr.alpha_composite(sh); d = ImageDraw.Draw(fr)
        d.text((W / 2, 210), v['hook'], font=F('Black', 62), fill=YEL, anchor='mm')
        for k, (who, said) in enumerate(v['statements']):
            t0 = t_sus + k * 1.2
            if t < t0: break
            y = 320 + k * 190
            d.ellipse([60, y, 190, y + 130], fill=(90, 110, 160, 255)); d.text((125, y + 65), who, font=F('Black', 64), fill=WH, anchor='mm')
            d.rounded_rectangle([220, y + 5, W - 50, y + 125], 28, fill=(245, 245, 240, 255)); d.text((250, y + 65), typed(f'“{said}”', t0, t, 30), font=F('Bold', 42), fill=(20, 20, 30), anchor='lm')
        y = 320 + len(v['statements']) * 190 + 40
        if t >= t_q:
            d.text((W / 2, y), v['question'], font=F('ExtraBold', 58), fill=WH, anchor='mm')
            for j, o in enumerate(v['options']):
                x = W / 2 + (j - (len(v['options']) - 1) / 2) * 300
                d.rounded_rectangle([x - 130, y + 70, x + 130, y + 190], 24, fill=(255, 210, 90, 255)); d.text((x, y + 130), f'{j + 1}  {o}', font=F('Black', 56), fill=(20, 20, 30), anchor='mm')
            d.text((W / 2, y + 290), v['cta'], font=F('Black', 64), fill=(120, 230, 200, 255), anchor='mm')
        if t >= t_next:   # next-case teaser
            p = min(1, (t - t_next) / 0.4); yy = int(H - 360 * p)
            d.rectangle([0, yy, W, yy + 360], fill=(230, 60, 60, 255))
            d.text((W / 2, yy + 80), f"다음 사건 #{v['ep'] + 1}", font=F('Black', 60), fill=WH, anchor='mm')
            d.text((W / 2, yy + 160), v['next'], font=F('Bold', 48), fill=WH, anchor='mm')
            d.text((W / 2, yy + 250), '팔로우하고 다음 사건 받기', font=F('ExtraBold', 50), fill=(255, 235, 140, 255), anchor='mm')
        return fr

    n = int(LEN * R.SR); m = R.bgm(LEN + 1.0, v.get('seed', 1)); mix = m[:n].copy() * 0.4
    L = int(0.02 * R.SR); click = 0.2 * rng.standard_normal(L) * np.exp(-np.arange(L) / (0.004 * R.SR))
    for t0 in t_beat + [t_sus + k * 1.2 for k in range(len(v['statements']))]:
        for q in np.arange(t0, t0 + 1.0, 0.07): a = int(q * R.SR); mix[a:a + L] += click
    Lh = int(0.6 * R.SR); tt = np.arange(Lh) / R.SR; hit = 0.7 * np.sin(2 * np.pi * 110 * tt) * np.exp(-tt / 0.2)
    for t0 in (0.05, t_q, t_next): a = int(t0 * R.SR); mix[a:a + Lh] += hit[:len(mix[a:a + Lh])]
    write_av(f'{ep}/loop.mp4', frame, LEN, norm(mix), {'start': 0.9, 'story': t_sus - 0.1, 'q': t_next - 0.2, 'end': LEN - 1 / FPS}, f'{ep}/.build-loop')
    print('story ok')


if __name__ == '__main__':
    build(sys.argv[1])
