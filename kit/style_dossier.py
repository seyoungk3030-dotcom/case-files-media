#!/usr/bin/env python3
"""Test style: detective case dossier. A manila folder on a desk with a typed statement sheet; suspect
statements type in one by one, a red stamp slams down, answer by number in comments. 10 s.
Usage: python3 -I kit/style_dossier.py <abs dir with dossier.json>"""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fmt_common import *
from PIL import ImageFilter

INK = (38, 34, 30); RED = (196, 40, 36); PAPER = (247, 242, 228); MAN = (216, 178, 112); MAN_D = (190, 150, 88)
LEN = 10.0


def wrap(d, s, font, w):
    out, cur = [], ''
    for ch in s:
        if d.textlength(cur + ch, font=font) > w and ch != ' ':
            k = cur.rfind(' '); out.append(cur[:k] if k > 0 else cur); cur = (cur[k + 1:] if k > 0 else '') + ch
        else: cur += ch
    return out + [cur] if cur else out


def build(ep):
    v = json.load(open(f'{ep}/dossier.json')); os.makedirs(f'{ep}/.build-loop', exist_ok=True)
    rng = np.random.default_rng(v.get('seed', 1))
    # static desk + folder + paper
    base = Image.new('RGBA', (W, H), (70, 46, 30, 255)); d = ImageDraw.Draw(base)
    for y in range(0, H, 6):
        c = int(8 * math.sin(y / 37) + 6 * rng.standard_normal()); d.line([(0, y), (W, y)], fill=(74 + c, 48 + c // 2, 31 + c // 3, 255), width=6)
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([70, 250, 1030, 1800], 24, fill=(0, 0, 0, 140))
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
    d.rounded_rectangle([60, 240, 1020, 1780], 18, fill=MAN)
    d.rounded_rectangle([60, 170, 560, 262], 20, fill=MAN_D)
    d.text((90, 216), f"CASE No.{v['case']} · 퇴근 후 사건파일", font=S.F('Bold', 34), fill=INK, anchor='lm')
    d.rectangle([100, 300, 980, 1740], fill=PAPER)
    for y in range(300, 1740, 4): d.line([(100, y), (980, y)], fill=(242 - (y % 8 == 0) * 3,) * 3 + (255,))
    d.text((140, 350), '용의자 진술서', font=S.F('ExtraBold', 58), fill=INK, anchor='lm')
    d.text((940, 350), v['date'], font=S.F('Medium', 34), fill=(110, 100, 90), anchor='rm')
    d.line([(140, 400), (940, 400)], fill=INK, width=3)
    for k, line in enumerate(v['brief']): d.text((140, 445 + k * 48), line, font=S.F('Medium', 38), fill=(80, 72, 64), anchor='lm')
    clip = Image.new('RGBA', (W, H), (0, 0, 0, 0)); cd = ImageDraw.Draw(clip)
    cd.rounded_rectangle([470, 270, 610, 330], 10, fill=(150, 155, 165)); base.alpha_composite(clip)
    hook = text_layer(v['hook'], 74, (255, 255, 255), glow=(0, 0, 0))
    if hook.width > 1000: hook = text_layer(v['hook'], int(74 * 1000 / hook.width), (255, 255, 255), glow=(0, 0, 0))
    fq = S.F('Medium', 42); fn = S.F('Black', 56)
    st = v['statements']; y0 = 445 + len(v['brief']) * 48 + 40
    rows = []
    for k, (who, said) in enumerate(st):
        lines = wrap(d, f'“{said}”', fq, 680); rows.append((who, lines, y0)); y0 += max(150, 70 + 52 * len(lines)) + 20
    qy = y0 + 20
    t0s = [0.3 + k * 1.7 for k in range(len(st))]

    def frame(t):
        fr = base.copy(); d = ImageDraw.Draw(fr)
        put(fr, hook, W / 2, 110, 1 + 0.03 * math.sin(t * 4))
        for k, (who, lines, y) in enumerate(rows):
            if t < t0s[k]: continue
            # mugshot card
            d.rectangle([140, y, 260, y + 130], fill=(225, 222, 214), outline=INK, width=3)
            d.text((200, y + 62), who, font=fn, fill=INK, anchor='mm')
            total = sum(len(l) for l in lines); shown = int(total * min(1, (t - t0s[k]) / 1.3)); c = 0
            for j, l in enumerate(lines):
                s = l[:max(0, shown - c)]; c += len(l)
                d.text((290, y + 30 + j * 52), s, font=fq, fill=INK, anchor='lm')
        if t >= 5.4:
            d.text((140, qy + 20), v['question'], font=S.F('ExtraBold', 54), fill=INK, anchor='lm')
            for j, o in enumerate(v['options']):
                x = 180 + j * 270; yy = qy + 120
                d.ellipse([x - 38, yy - 38, x + 38, yy + 38], outline=RED, width=5)
                d.text((x, yy), str(j + 1), font=S.F('Bold', 46), fill=RED, anchor='mm')
                d.text((x + 55, yy), o, font=S.F('Bold', 46), fill=INK, anchor='lm')
        if t >= 6.3:   # stamp slam
            p = min(1, (t - 6.3) / 0.25); sc = 1.5 - 0.7 * p
            stamp = Image.new('RGBA', (520, 170), (0, 0, 0, 0)); sd = ImageDraw.Draw(stamp)
            sd.rounded_rectangle([6, 6, 514, 164], 16, outline=RED + (int(230 * p),), width=10)
            sd.text((260, 86), v['stamp'], font=S.F('Black', 84), fill=RED + (int(230 * p),), anchor='mm')
            stamp = stamp.resize((int(520 * sc), int(170 * sc))).rotate(-12, expand=True, resample=Image.BICUBIC)
            fr.alpha_composite(stamp, (int(W / 2 - stamp.width / 2), int(qy + 250 - stamp.height / 2)))
        d.text((W / 2, 1610), v['cta'], font=S.F('Black', 64), fill=RED, anchor='mm')
        d.text((W / 2, 1672), v['sub'], font=S.F('Medium', 38), fill=(90, 82, 74), anchor='mm')
        d.text((W / 2, 1830), v['share'], font=S.F('Bold', 40), fill=(255, 225, 160), anchor='mm')
        # red pen timer underline
        x0, x1 = 140, 940; d.line([(x0, 1716), (x0 + (x1 - x0) * (t / LEN), 1716)], fill=RED, width=8)
        return fr

    n = int(LEN * R.SR); x = int(1.0 * R.SR)
    m = R.bgm(LEN + 1.0, v.get('seed', 1)); music = m[:n].copy(); fade = np.linspace(0, 1, x)
    music[:x] = music[:x] * fade + m[n:n + x] * (1 - fade)
    mix = music * 0.45; L = int(0.03 * R.SR); env = np.exp(-np.arange(L) / (0.004 * R.SR))
    click = 0.25 * rng.standard_normal(L) * env
    for k, (who, lines, y) in enumerate(rows):   # typewriter clicks
        for q in np.arange(t0s[k], t0s[k] + 1.3, 0.09): a = int(q * R.SR); mix[a:a + L] += click
    a = int(6.45 * R.SR); Lb = int(0.25 * R.SR); mix[a:a + Lb] += 0.9 * np.sin(2 * np.pi * 70 * np.arange(Lb) / R.SR) * np.exp(-np.arange(Lb) / (0.05 * R.SR))
    write_av(f'{ep}/loop.mp4', frame, LEN, norm(mix), {'start': 0.0, 'mid': 5.0, 'end': LEN - 1 / FPS}, f'{ep}/.build-loop')
    print('dossier ok')


if __name__ == '__main__':
    build(sys.argv[1])
