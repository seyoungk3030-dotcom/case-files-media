#!/usr/bin/env python3
"""Test style 'stick': hand-drawn stickman animation on white paper (ref: stickman-animation reels SY sent 12/20).
A short physical scene plays, freezes right before the outcome with '?', question + options stay on screen from frame 0.
Scenes (style.json "scene"): car_brake_balloon. 10 s, two identical 5 s cycles so it loops.
Usage: python3 -I kit/style_stick.py <abs dir with style.json>"""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fmt_common import *

INK = (24, 24, 28, 255); RED = (225, 50, 50, 255); BLUE = (40, 110, 220, 255); PAPER = (250, 248, 242, 255)
CIRC = '①②③④'


def F(w, s): return S.F(w, s)


def ln(d, a, b, w=10, c=INK): d.line([a, b], fill=c, width=w); [d.ellipse([p[0] - w / 2, p[1] - w / 2, p[0] + w / 2, p[1] + w / 2], fill=c) for p in (a, b)]


def stickman(d, x, y, lean=0.0, seated=True, arm_to=None):
    """hip at (x, y); lean in radians (+ = forward/right)."""
    L = 120; sx, sy = x + L * math.sin(lean), y - L * math.cos(lean)        # shoulder
    hx, hy = x + (L + 55) * math.sin(lean), y - (L + 55) * math.cos(lean)  # head centre
    ln(d, (x, y), (sx, sy)); d.ellipse([hx - 42, hy - 42, hx + 42, hy + 42], outline=INK, width=10)
    d.ellipse([hx + 12, hy - 10, hx + 22, hy], fill=INK)
    if seated: ln(d, (x, y), (x + 85, y)); ln(d, (x + 85, y), (x + 85, y + 80))
    ln(d, (sx, sy + 20), (sx + 70, sy + 60))   # arm on wheel
    if arm_to: ln(d, (sx, sy + 20), arm_to)
    return sx, sy


def build(ep):
    v = json.load(open(f'{ep}/style.json')); os.makedirs(f'{ep}/.build-loop', exist_ok=True)
    LEN = float(v.get('len', 10)); CYC = LEN / 2; opts = v['options']
    base = Image.new('RGBA', (W, H), PAPER); d = ImageDraw.Draw(base)
    for y in range(0, H, 64): d.line([(0, y), (W, y)], fill=(232, 236, 244, 255), width=2)   # notebook lines
    d.line([(110, 0), (110, H)], fill=(245, 180, 180, 255), width=3)
    tag = f"퇴근 후 사건파일 · 스틱맨 실험실"
    d.text((W / 2, 70), tag, font=F('Bold', 32), fill=(120, 120, 130), anchor='mm')

    def scene(fr, t):
        d = ImageDraw.Draw(fr); c = t % CYC
        brake = 2.4; stop = 3.0
        if c < brake: off = c * 700; lurch = 0.0; dx = 0
        elif c < stop:
            k = (c - brake) / (stop - brake); off = brake * 700 + 420 * (1 - (1 - k) ** 2) * 0.6; lurch = 0.45 * math.sin(k * math.pi); dx = 0
        else: off = brake * 700 + 252; lurch = 0.0; dx = 0
        # road
        y0 = 1120; d.line([(130, y0), (W - 40, y0)], fill=INK, width=8)
        for k in range(8):
            x = (k * 200 - off) % 1600 - 200; d.line([(x, y0 + 40), (x + 90, y0 + 40)], fill=INK, width=6)
        if brake <= c < stop + 0.6:
            for k in range(3): d.line([(330 - k * 60, y0 - 6), (230 - k * 60, y0 - 6)], fill=(90, 90, 90, 255), width=5)
            d.text((830, 560), '끼이익!', font=F('Black', 64), fill=RED, anchor='mm')
        # car body (side view outline)
        cx = 560 + dx; top = 700
        d.rounded_rectangle([cx - 380, 880, cx + 380, 1060], 40, outline=INK, width=10)
        d.polygon([(cx - 260, 880), (cx - 170, top), (cx + 170, top), (cx + 290, 880)], outline=INK, width=10)
        d.line([(cx - 40, top), (cx - 40, 880)], fill=INK, width=8)
        for wx in (cx - 230, cx + 230):
            d.ellipse([wx - 75, 990, wx + 75, 1140], fill=PAPER, outline=INK, width=10)
            a = off / 60; d.line([(wx, 1065), (wx + 50 * math.cos(a), 1065 + 50 * math.sin(a))], fill=INK, width=6)
        d.text((cx + 330, 830), '→', font=F('Black', 60), fill=INK, anchor='mm')
        # driver
        sx, sy = stickman(d, cx + 60, 965, lean=lurch)
        # balloon on a string tied at the seat (centre), stays upright; freezes as '?'
        bx, by = cx - 150, 760
        d.line([(cx - 150, 880), (bx, by + 70)], fill=INK, width=4)
        frozen = c >= stop
        if not frozen:
            d.ellipse([bx - 55, by - 70, bx + 55, by + 70], fill=(255, 120, 120, 255), outline=INK, width=8)
        else:
            d.ellipse([bx - 55, by - 70, bx + 55, by + 70], fill=(255, 225, 225, 255), outline=INK, width=8)
            d.text((bx, by), '?', font=F('Black', 90), fill=RED, anchor='mm')
            p = 0.5 + 0.5 * math.sin(t * 6)
            d.text((bx - 130 - 10 * p, by + 20), '←?', font=F('Black', 56), fill=BLUE, anchor='mm')
            d.text((bx + 125 + 10 * p, by + 20), '?→', font=F('Black', 56), fill=BLUE, anchor='mm')

    def bike(fr, t):
        d = ImageDraw.Draw(fr); c = t % CYC; pull = min(1.0, c / 2.2); frozen = c >= 2.6
        y0 = 1130; d.line([(130, y0), (W - 40, y0)], fill=INK, width=8)
        bx = 640; r = 115; w1, w2 = bx - 230, bx + 230; hub = y0 - r
        for wx in (w1, w2):
            d.ellipse([wx - r, hub - r, wx + r, hub + r], outline=INK, width=10)
            for a in range(0, 180, 45):
                ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a)); d.line([(wx - r * ca, hub - r * sa), (wx + r * ca, hub + r * sa)], fill=(150, 150, 150, 255), width=3)
        cx, cy = bx - 20, hub + 10                        # crank centre
        seat = (bx - 80, hub - 190); head = (bx + 190, hub - 200)
        for a, b in ((( w1, hub), cx and (cx, cy)), ((cx, cy), seat), (seat, head), (head, (w2, hub)), ((cx, cy), (bx + 170, hub - 190)), ((w1, hub), seat)):
            ln(d, a, b, 9)
        ln(d, (seat[0] - 50, seat[1] - 12), (seat[0] + 40, seat[1] - 12), 14); ln(d, head, (head[0] - 30, head[1] - 60), 9); ln(d, (head[0] - 60, head[1] - 60), (head[0], head[1] - 60), 12)
        d.ellipse([cx - 40, cy - 40, cx + 40, cy + 40], outline=INK, width=8)
        top, bot = (cx, cy - 75), (cx, cy + 75)
        ln(d, (cx, cy), top, 8); ln(d, (cx, cy), bot, 8)
        for p in (top, bot): d.rounded_rectangle([p[0] - 34, p[1] - 9, p[0] + 34, p[1] + 9], 6, fill=BLUE)
        hx = 250 - 30 * pull; hand = (hx + 70, bot[1] - 10)
        d.line([bot, hand], fill=RED, width=5)                                         # string to the LOWER pedal, pulled backward
        lean = -0.25 * pull
        L = 130; hip = (hx, y0 - 170); sh = (hip[0] + L * math.sin(lean), hip[1] - L * math.cos(lean)); hd = (hip[0] + (L + 55) * math.sin(lean), hip[1] - (L + 55) * math.cos(lean))
        ln(d, hip, sh); d.ellipse([hd[0] - 42, hd[1] - 42, hd[0] + 42, hd[1] + 42], outline=INK, width=10); d.ellipse([hd[0] + 12, hd[1] - 10, hd[0] + 22, hd[1]], fill=INK)
        ln(d, hip, (hip[0] - 40, y0)); ln(d, hip, (hip[0] + 45, y0)); ln(d, (sh[0], sh[1] + 25), hand)
        if c < 2.6: d.text((hx + 40, 690), '영차!', font=F('Black', 56), fill=RED, anchor='mm')
        d.text((bx + 330, 900), '→ 앞', font=F('Black', 44), fill=INK, anchor='mm')
        if frozen:
            p = 0.5 + 0.5 * math.sin(t * 6)
            d.text((bx, 820), '?', font=F('Black', 120), fill=RED, anchor='mm')
            d.text((bx - 150 - 10 * p, 830), '←?', font=F('Black', 56), fill=BLUE, anchor='mm'); d.text((bx + 150 + 10 * p, 830), '?→', font=F('Black', 56), fill=BLUE, anchor='mm')

    if v.get('scene') == 'bike_pedal_pull': scene = bike

    def frame(t):
        fr = base.copy(); d = ImageDraw.Draw(fr)
        d.text((W / 2, 190), v['hook'], font=F('Black', 74 if len(v['hook']) < 14 else 62), fill=INK, anchor='mm')
        for k, q in enumerate(v['question']): d.text((W / 2, 300 + k * 72), q, font=F('Bold', 54), fill=(60, 60, 70), anchor='mm')
        scene(fr, t); d = ImageDraw.Draw(fr)
        for j, o in enumerate(opts):
            y = 1250 + j * 120; d.rounded_rectangle([200, y, W - 200, y + 96], 48, outline=INK, width=6, fill=(255, 255, 255, 255))
            d.text((W / 2, y + 48), f'{CIRC[j]} {o}', font=F('Bold', 54), fill=INK, anchor='mm')
        y = 1250 + len(opts) * 120 + 60
        d.text((W / 2, y), v['cta'], font=F('Black', 70), fill=RED, anchor='mm')
        d.text((W / 2, y + 80), v['sub'], font=F('Medium', 38), fill=(110, 110, 120), anchor='mm')
        d.text((W / 2, y + 140), v['share'], font=F('Bold', 40), fill=BLUE, anchor='mm')
        return fr

    n = int(LEN * R.SR); m = R.bgm(LEN + 1.0, v.get('seed', 1)); mix = m[:n].copy() * 0.45
    for c0 in ((0, CYC) if v.get('scene', 'car_brake_balloon') == 'car_brake_balloon' else ()):   # screech: filtered noise burst at the brake
        a = int((c0 + 2.4) * R.SR); L = int(0.6 * R.SR); rng = np.random.default_rng(3)
        sq = 0.25 * np.sin(2 * np.pi * 2300 * np.arange(L) / R.SR) * (0.6 + 0.4 * rng.random(L)) * np.linspace(1, 0, L)
        mix[a:a + L] += sq[:max(0, n - a)]
    write_av(f'{ep}/loop.mp4', frame, LEN, norm(mix), {'start': 0.0, 'drive': 1.2, 'brake': 2.7, 'freeze': 4.0, 'end': LEN - 1 / FPS}, f'{ep}/.build-loop')
    print('stick ok')


if __name__ == '__main__':
    build(sys.argv[1])
