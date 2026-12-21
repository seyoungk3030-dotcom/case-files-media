#!/usr/bin/env python3
"""Test style 'beat': neon line-art grid of stamping hands on dark navy (ref: @blink.puzzle 'WHO MAKES THE SOUND?', SY 12/20).
Every cell stamps on its own rhythm; only ONE cell lands exactly on the audible beat. Answer = coordinate (e.g. E6).
style.json: seed, len, cols, rows, beat (s), answer [col_idx, row_idx], hook, sub, cta, share.
Usage: python3 -I kit/style_beat.py <abs dir with style.json>"""
import json, math, os, sys
import numpy as np
from PIL import ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fmt_common import *

BG = (10, 14, 34, 255)
NEON = [(70, 220, 255), (255, 90, 200), (255, 220, 70), (90, 255, 180), (170, 120, 255), (255, 150, 80)]


def F(w, s): return S.F(w, s)


def make_rhythms(v):
    """(period, phase) in seconds per cell; answer cell = (beat, 0). Distractors never land within MIN of any beat."""
    rng = np.random.default_rng(v['seed']); B = v['beat']; C, Rw = v['cols'], v['rows']; LEN = v['len']
    beats = np.arange(0, LEN + B, B); MIN = 0.17 * B; out = {}
    ac, ar = v['answer']
    for r in range(Rw):
        for c in range(C):
            if (c, r) == (ac, ar): out[(c, r)] = (B, 0.0); continue
            while True:
                P = B * float(rng.choice([1, 1, 1, 2, 0.75, 1.5, 4 / 3]))
                ph = float(rng.uniform(0, P))
                hits = np.arange(ph, LEN, P)
                if len(hits) and np.min(np.abs(hits[:, None] - beats[None, :])) > MIN:
                    out[(c, r)] = (P, ph); break
    return out


def press(t, P, ph):
    """0 = up, 1 = down on paper. hit at ph + kP; fast down 0.09 s, hold 0.04 s, up 0.22 s."""
    k = math.floor((t - ph) / P); dt = t - (ph + k * P)          # time since last hit (>=0)
    to_next = (ph + (k + 1) * P) - t
    if to_next < 0.09: return 1 - (to_next / 0.09) ** 2, None
    if dt < 0.04: return 1.0, dt
    if dt < 0.26: return 1 - ((dt - 0.04) / 0.22), dt
    return 0.0, dt


def build(ep):
    v = json.load(open(f'{ep}/style.json')); os.makedirs(f'{ep}/.build-loop', exist_ok=True)
    LEN = float(v['len']); C, Rw = v['cols'], v['rows']; rh = make_rhythms(v)
    gx0, gx1, gy0, gy1 = 120, W - 40, 610, 1580
    cw, chh = (gx1 - gx0) / C, (gy1 - gy0) / Rw
    base = Image.new('RGBA', (W, H), BG); d = ImageDraw.Draw(base)
    for k in range(0, H, 6): d.line([(0, k), (W, k)], fill=(14, 19, 44, 255), width=1)
    d.text((W / 2, 95), '퇴근 후 사건파일 · 소리 찾기', font=F('Bold', 34), fill=(150, 160, 200), anchor='mm')
    for c in range(C): d.text((gx0 + cw * (c + .5), gy0 - 30), 'ABCDEFGHI'[c], font=F('Bold', 38), fill=(150, 160, 200), anchor='mm')
    for r in range(Rw): d.text((gx0 - 50, gy0 + chh * (r + .5)), str(r + 1), font=F('Bold', 38), fill=(150, 160, 200), anchor='mm')
    title = Image.new('RGBA', (W, H), (0, 0, 0, 0)); td = ImageDraw.Draw(title)
    td.text((W / 2, 200), v['hook'][0], font=F('Black', 72), fill=(235, 240, 255), anchor='mm')
    td.text((W / 2, 290), v['hook'][1], font=F('Black', 80), fill=(70, 220, 255), anchor='mm')
    td.text((W / 2, 395), '소리 켜고 찾기', font=F('Black', 70), fill=(255, 90, 200), anchor='mm')
    td.text((W / 2, 470), v['sub'], font=F('Bold', 38), fill=(170, 180, 215), anchor='mm')
    glow = title.filter(ImageFilter.GaussianBlur(10)); base.alpha_composite(glow); base.alpha_composite(title)
    # speaker icon next to 소리 켜고 찾기
    sx, sy = W / 2 - 300, 395
    d.polygon([(sx - 22, sy - 14), (sx - 6, sy - 14), (sx + 14, sy - 32), (sx + 14, sy + 32), (sx - 6, sy + 14), (sx - 22, sy + 14)], fill=(255, 220, 70))
    for rr in (30, 50): d.arc([sx + 14 - rr, sy - rr, sx + 14 + rr, sy + rr], -45, 45, fill=(255, 220, 70), width=6)
    foot = Image.new('RGBA', (W, H), (0, 0, 0, 0)); fd = ImageDraw.Draw(foot)
    fd.rounded_rectangle([170, 1640, W - 170, 1740], 50, outline=(255, 90, 200), width=6)
    fd.text((W / 2, 1690), v['cta'], font=F('Black', 56), fill=(255, 255, 255), anchor='mm')
    fd.text((W / 2, 1800), v['share'], font=F('Bold', 40), fill=(255, 220, 70), anchor='mm')
    base.alpha_composite(foot.filter(ImageFilter.GaussianBlur(8))); base.alpha_composite(foot)

    def stamp(dr, cx, cy, p, col, ink_a):
        s = chh / 110.0; w = max(3, int(4.5 * s))
        py = cy + 38 * s                                     # paper line
        dr.line([(cx - 36 * s, py), (cx + 36 * s, py)], fill=col, width=w)
        if ink_a > 0:   # red seal left on paper
            a = int(255 * ink_a); dr.rectangle([cx - 14 * s, py - 6 * s, cx + 14 * s, py], fill=(255, 70, 70, a))
        lift = (1 - p) * 40 * s; top = py - 46 * s - lift
        dr.rounded_rectangle([cx - 9 * s, top, cx + 9 * s, top + 22 * s], int(6 * s), outline=col, width=w)          # handle knob
        dr.line([(cx, top + 22 * s), (cx, top + 34 * s)], fill=col, width=w)                                         # neck
        dr.rectangle([cx - 20 * s, top + 34 * s, cx + 20 * s, top + 46 * s - 0], outline=col, width=w)               # head
        dr.line([(cx + 9 * s, top + 8 * s), (cx + 34 * s, top - 2 * s)], fill=col, width=w)                    # forearm gripping knob

    def frame(t):
        fr = base.copy(); lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(lay)
        for r in range(Rw):
            for c in range(C):
                P, ph = rh[(c, r)]; p, since = press(t, P, ph)
                ink = 0.0 if since is None else max(0.0, 1 - since / 0.35)
                col = NEON[(c * 2 + r * 3) % len(NEON)] + (255,)
                stamp(dr, gx0 + cw * (c + .5), gy0 + chh * (r + .5) + 8, p, col, ink)
        fr.alpha_composite(lay.filter(ImageFilter.GaussianBlur(6))); fr.alpha_composite(lay)
        dd = ImageDraw.Draw(fr)   # progress bar
        dd.line([(300, 520), (W - 300, 520)], fill=(50, 60, 100), width=4)
        dd.ellipse([300 + (W - 600) * t / LEN - 8, 512, 300 + (W - 600) * t / LEN + 8, 528], fill=(235, 240, 255))
        return fr

    # audio: soft pad + 'thunk' of the stamp exactly on every beat
    SR = R.SR; n = int(LEN * SR); mix = R.bgm(LEN + 1.0, v['seed'])[:n].copy() * 0.18
    L = int(0.18 * SR); tt = np.arange(L) / SR
    thunk = (np.sin(2 * np.pi * 95 * tt) * np.exp(-tt * 28) * 0.9 + np.random.default_rng(5).normal(0, 1, L) * np.exp(-tt * 90) * 0.35)
    B = v['beat']
    for bt in np.arange(0, LEN, B):
        a = int(round(bt * SR)); seg = thunk[:max(0, n - a)]; mix[a:a + len(seg)] += seg
    write_av(f'{ep}/loop.mp4', frame, LEN, norm(mix), {'start': 0.0, 'mid': LEN / 2, 'end': LEN - 1 / FPS}, f'{ep}/.build-loop')
    print('beat ok', v['answer'])


if __name__ == '__main__':
    build(sys.argv[1])
