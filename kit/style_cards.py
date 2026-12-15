#!/usr/bin/env python3
"""Test styles that drop the dark-navy loop look. One script, several themes chosen by "theme" in style.json:
  chalk - classroom chalkboard, chalk text, figure drawn line by line, sticky-note case tag
  chat  - group-chat screen, question arrives as message bubbles, typing dots
  sheet - exam paper (모의고사) on a desk, numbered question, choices ①②③, red pen
Usage: python3 -I kit/style_cards.py <abs dir with style.json>  -> loop.mp4 + .build-loop/qa-*.png"""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fmt_common import *
from PIL import ImageFilter

CIRC = '①②③④'


def F(w, s): return S.F(w, s)


def chalky(img, rng):
    a = np.array(img); m = rng.random(a.shape[:2]) < 0.18; a[..., 3][m] = (a[..., 3][m] * 0.35).astype(np.uint8); return Image.fromarray(a)


def ctext(d, xy, s, f, fill, anchor='mm'): d.text(xy, s, font=f, fill=fill, anchor=anchor)


def build(ep):
    v = json.load(open(f'{ep}/style.json')); os.makedirs(f'{ep}/.build-loop', exist_ok=True)
    LEN = float(v.get('len', 10)); th = v['theme']; rng = np.random.default_rng(v.get('seed', 1))
    spr = None
    if v.get('sprite'):
        spr = trim(Image.open(v['sprite']).convert('RGBA')); w = v.get('sprite_w', 600); spr = spr.resize((w, round(spr.height * w / spr.width)), Image.LANCZOS)
    tag = f"CASE No.{v['case']} · 퇴근 후 사건파일"
    opts = v.get('options', [])

    if th == 'chalk':
        base = Image.new('RGBA', (W, H), (92, 60, 36, 255)); d = ImageDraw.Draw(base)
        d.rounded_rectangle([30, 120, W - 30, H - 120], 20, fill=(34, 74, 58, 255))
        for k in range(2500):
            x, y = rng.integers(40, W - 40), rng.integers(130, H - 130); d.point((x, y), fill=(60, 100, 82, 255))
        d.rectangle([30, H - 150, W - 30, H - 120], fill=(120, 84, 52, 255))
        for x in (200, 260): d.rounded_rectangle([x, H - 168, x + 46, H - 150], 6, fill=(245, 245, 235, 255))
        note = Image.new('RGBA', (420, 120), (255, 226, 92, 255)); ImageDraw.Draw(note).text((210, 60), tag, font=F('Bold', 26), fill=(60, 50, 20), anchor='mm')
        note = note.rotate(4, expand=True, resample=Image.BICUBIC); base.alpha_composite(note, (W - 480, 40))
        CH = (240, 240, 230, 255)

        def body(fr, t):
            d = ImageDraw.Draw(fr); lay = Image.new('RGBA', (W, H)); ld = ImageDraw.Draw(lay)
            ctext(ld, (W / 2, 260), v['hook'], F('ExtraBold', 70 if len(v['hook']) < 14 else 58), (255, 236, 140, 255))
            for k, q in enumerate(v['question']): ctext(ld, (W / 2, 380 + k * 74), q, F('Bold', 60), CH)
            if v.get('grid'):   # chalk 3x3 window drawn line by line
                n = 3; s = 420; x0, y0 = W / 2 - s / 2, 560; segs = []
                for i in range(n + 1): segs += [((x0, y0 + i * s / n), (x0 + s, y0 + i * s / n)), ((x0 + i * s / n, y0), (x0 + i * s / n, y0 + s))]
                p = min(1, t / 2.0) * len(segs)
                for j, (a, b) in enumerate(segs):
                    f = min(1, max(0, p - j))
                    if f > 0: ld.line([a, (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)], fill=CH, width=9)
                oy = y0 + s + 90
            else: oy = 600
            if spr is not None: lay.alpha_composite(spr, (int(W / 2 - spr.width / 2), 560)); oy = 560 + spr.height + 60
            for j, o in enumerate(opts):
                cx = W / 2 - 230 + (j % 2) * 460 if len(opts) == 4 else W / 2; cy = oy + (j // 2) * 120 if len(opts) == 4 else oy + j * 110
                ctext(ld, (cx, cy), f'{CIRC[j]} {o}', F('Bold', 64), CH)
            fr.alpha_composite(chalky(lay, rng))
            return oy + (2 if len(opts) == 4 else len(opts)) * 115

        def foot(fr, t, y):
            d = ImageDraw.Draw(fr)
            ctext(d, (W / 2, y + 60), v['cta'], F('Black', 72), (255, 150, 150, 255))
            ctext(d, (W / 2, y + 140), v['sub'], F('Medium', 40), (210, 225, 215, 255))
            ctext(d, (W / 2, y + 200), v['share'], F('Bold', 40), (255, 236, 140, 255))
            d.line([(90, H - 205), (90 + (W - 180) * t / LEN, H - 205)], fill=(255, 150, 150, 255), width=8)

    elif th == 'chat':
        base = Image.new('RGBA', (W, H), (178, 197, 214, 255)); d = ImageDraw.Draw(base)
        d.rectangle([0, 0, W, 210], fill=(160, 180, 198, 255))
        ctext(d, (W / 2, 120), f"퇴근 후 사건파일 단톡방  3", F('Bold', 46), (30, 36, 44, 255))
        ctext(d, (70, 120), '‹', F('Bold', 80), (30, 36, 44, 255))
        ctext(d, (W / 2, 175), tag, F('Medium', 26), (70, 80, 92, 255))
        msgs = v['messages']; T0 = [0.4 + k * 1.1 for k in range(len(msgs))]

        def bubble(d, x, y, text, me, big=False):
            f = F('Black', 150) if big else F('Medium', 46); tw = d.textlength(text, font=f); bh = 210 if big else 92
            if me: d.rounded_rectangle([W - 60 - tw - 60, y, W - 60, y + bh], 30, fill=(150, 225, 190, 255)); d.text((W - 90, y + bh / 2), text, font=f, fill=(25, 25, 25), anchor='rm')
            else:
                d.rounded_rectangle([x, y, x + tw + 60, y + bh], 30, fill=(255, 255, 255, 255)); d.text((x + 30, y + bh / 2), text, font=f, fill=(25, 25, 25), anchor='lm')
            return bh

        def body(fr, t):
            d = ImageDraw.Draw(fr); y = 280
            ctext(d, (W / 2, y), v['hook'], F('ExtraBold', 58), (20, 30, 50, 255)); y += 90
            for k, (who, text) in enumerate(msgs):
                if t < T0[k]: break
                me = who == 'me'; big = text.startswith('#')
                if not me:
                    d.ellipse([50, y, 140, y + 90], fill=(120, 150, 200, 255) if who == '탐정' else (230, 150, 120, 255))
                    ctext(d, (95, y + 45), who[0], F('Bold', 40), (255, 255, 255, 255)); ctext(d, (165, y + 14), who, F('Medium', 30), (60, 70, 80, 255), 'lm')
                    y += 40
                bh = bubble(d, 165, y, text.lstrip('#'), me, big); y += bh + 34
            if t > T0[-1] + 0.6:   # typing dots on my side
                for i in range(3):
                    a = 0.5 + 0.5 * math.sin(t * 8 - i); d.ellipse([W - 230 + i * 50, y + 20, W - 200 + i * 50, y + 50], fill=(80, 80, 80, int(120 + 120 * a)))
                y += 90
            return max(y, 1350)

        def foot(fr, t, y):
            d = ImageDraw.Draw(fr); y = 1450
            d.rounded_rectangle([140, y, W - 140, y + 120], 60, fill=(30, 36, 44, 230)); ctext(d, (W / 2, y + 60), v['cta'], F('Black', 60), (150, 225, 190, 255))
            ctext(d, (W / 2, y + 190), v['sub'], F('Medium', 40), (40, 50, 60, 255)); ctext(d, (W / 2, y + 250), v['share'], F('Bold', 40), (40, 50, 60, 255))
            d.rectangle([0, H - 130, W, H], fill=(245, 245, 245, 255)); d.rounded_rectangle([40, H - 105, W - 180, H - 25], 40, fill=(255, 255, 255, 255), outline=(210, 210, 210, 255), width=2)
            d.text((80, H - 65), '정답 입력...', font=F('Medium', 36), fill=(160, 160, 160), anchor='lm')
            d.rounded_rectangle([W - 160, H - 105, W - 40, H - 25], 40, fill=(150, 225, 190, 255))
            d.rectangle([0, H - 135, W * t / LEN, H - 129], fill=(60, 170, 120, 255))

    else:  # sheet
        base = Image.new('RGBA', (W, H), (120, 92, 66, 255)); d = ImageDraw.Draw(base)
        sh = Image.new('RGBA', (W, H)); ImageDraw.Draw(sh).rectangle([70, 150, W - 50, H - 90], fill=(0, 0, 0, 150)); base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
        d.rectangle([55, 130, W - 65, H - 110], fill=(252, 250, 243, 255))
        d.rectangle([55, 130, W - 65, 330], fill=(252, 250, 243, 255)); d.line([(95, 330), (W - 105, 330)], fill=(30, 30, 30, 255), width=4); d.line([(95, 340), (W - 105, 340)], fill=(30, 30, 30, 255), width=2)
        ctext(d, (W / 2 - 5, 218), '퇴근 후 사건파일 모의고사', F('Black', 56), (25, 25, 25, 255))
        ctext(d, (W / 2 - 5, 282), f"제 {v['period']}교시  상식 영역   ·   CASE No.{v['case']}", F('Medium', 32), (60, 60, 60, 255))
        d.text((W - 110, 140), '이름: ________', font=F('Medium', 28), fill=(90, 90, 90), anchor='ra')
        RED = (214, 40, 40, 255)

        def body(fr, t):
            d = ImageDraw.Draw(fr)
            hk = text_layer(v['hook'], 62, (214, 40, 40), glow=None) if False else None
            d.text((110, 400), f"{v['qnum']}.", font=F('Black', 56), fill=(25, 25, 25), anchor='lm')
            for k, q in enumerate(v['question']): d.text((185, 400 + k * 70), q, font=F('SemiBold', 48), fill=(25, 25, 25), anchor='lm')
            y = 400 + len(v['question']) * 70 + 20
            if spr is not None:
                d.rectangle([W / 2 - spr.width / 2 - 20, y, W / 2 + spr.width / 2 + 20, y + spr.height + 40], outline=(40, 40, 40), width=3)
                fr.alpha_composite(spr, (int(W / 2 - spr.width / 2), y + 20)); y += spr.height + 80
            for j, o in enumerate(opts):
                d.text((150, y + j * 95), f'{CIRC[j]} {o}', font=F('Medium', 50), fill=(25, 25, 25), anchor='lm')
            y += len(opts) * 95
            # red pen hovering between choices (never lands on the answer)
            j = (t * 1.1) % len(opts); px, py = 110, y - len(opts) * 95 + j * 95
            d.line([(px - 30, py - 50), (px + 6, py - 4)], fill=RED, width=10); d.ellipse([px - 4, py - 14, px + 12, py + 2], fill=RED)
            return y

        def foot(fr, t, y):
            d = ImageDraw.Draw(fr)
            st = Image.new('RGBA', (560, 130)); sd = ImageDraw.Draw(st); sd.rounded_rectangle([4, 4, 556, 126], 14, outline=RED, width=8)
            sd.text((280, 66), v['hook'], font=F('Black', 44 if len(v['hook']) < 15 else 36), fill=RED, anchor='mm'); st = st.rotate(-6, expand=True, resample=Image.BICUBIC)
            fr.alpha_composite(st, (int(W - 90 - st.width), 20)) if False else None
            ctext(d, (W / 2, y + 70), v['cta'], F('Black', 66), RED)
            ctext(d, (W / 2, y + 145), v['sub'], F('Medium', 38), (90, 90, 90, 255))
            ctext(d, (W / 2, H - 55), v['share'], F('Bold', 40), (255, 230, 170, 255))
            ctext(d, (W - 110, H - 170), f"남은 시간 {max(0, math.ceil(LEN - t))}초", F('Bold', 34), RED, 'rm')

    def frame(t):
        fr = base.copy()
        if th == 'sheet':   # hook on a red tape above the paper
            d = ImageDraw.Draw(fr); f = F('Black', 56 if len(v['hook']) < 16 else 46); tw = d.textlength(v['hook'], font=f)
            d.rectangle([W / 2 - tw / 2 - 30, 40, W / 2 + tw / 2 + 30, 120], fill=(214, 40, 40, 255)); ctext(d, (W / 2, 80), v['hook'], f, (255, 255, 255, 255))
        y = body(fr, t); foot(fr, t, y); return fr

    n = int(LEN * R.SR); x = int(1.0 * R.SR)
    m = R.bgm(LEN + 1.0, v.get('seed', 1)); music = m[:n].copy(); fade = np.linspace(0, 1, x)
    music[:x] = music[:x] * fade + m[n:n + x] * (1 - fade); mix = music * 0.5
    L = int(0.04 * R.SR); tone = 0.22 * np.sin(2 * np.pi * (900 if th == 'chat' else 1800) * np.arange(L) / R.SR) * np.exp(-np.arange(L) / (0.01 * R.SR))
    ticks = [0.4 + k * 1.1 for k in range(len(v.get('messages', [])))] if th == 'chat' else list(range(1, int(LEN)))
    for s in ticks: a = int(s * R.SR); mix[a:a + L] += tone * (1.6 if s >= LEN - 3 else 0.9)
    write_av(f'{ep}/loop.mp4', frame, LEN, norm(mix), {'start': 0.0, 'mid': LEN / 2, 'end': LEN - 1 / FPS}, f'{ep}/.build-loop')
    print(th, 'ok')


if __name__ == '__main__':
    build(sys.argv[1])
