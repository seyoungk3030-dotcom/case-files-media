"""10 s answer-less FIND-THE-ODD-ONE grid reel (daily test slot, SY 2026-12-08; copies the @kinopistudio0506 /
@dailyvisualpuzzle format from growth/reference-accounts.md: one dense grid, one odd item, answer is a coordinate like C4,
so commenting costs nothing). Episode dir needs grid.json:
 {"seed": 1, "sprite": "<abs png>", "odd": "mirror" | "<abs png of the odd item>", "cols": 6, "rows": 7, "answer": "D5",
  "hook": "천재만 5초 안에 찾는다", "question": "혼자 반대쪽 보는 오리는?", "cta": "좌표만 댓글로! (예: A1)",
  "sub": "정답은 오늘 밤 9시 정답 모음에서", "share": "못 찾을 것 같은 친구 태그하기"}
Usage: python3 -I grid3d.py <abs episode_dir>  → <ep>/grid.mp4 and .build-grid/qa-*.png"""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fmt_common import *

LEN = 10.0


def build(ep):
    v = json.load(open(f'{ep}/grid.json')); T = f'{ep}/.build-grid'; os.makedirs(T, exist_ok=True)
    bg, bok = background(v.get('seed', 1))
    C, Rw = v.get('cols', 6), v.get('rows', 7); cell = min(860 // C, 1000 // Rw)
    base = trim(Image.open(v['sprite']).convert('RGBA'))
    odd = base.transpose(Image.FLIP_LEFT_RIGHT) if v.get('odd', 'mirror') == 'mirror' else trim(Image.open(v['odd']).convert('RGBA'))
    k = (cell - 22) / max(base.size)   # one scale for both, so the odd item never stands out by size
    def fit(im): return im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    base, odd = fit(base), fit(odd)
    col, row = ord(v['answer'][0].upper()) - 65, int(v['answer'][1:]) - 1
    gw, gh = C * cell, Rw * cell; gx = (W - gw) // 2 + 24; gy = 470
    grid = Image.new('RGBA', (W, gh + 70), (0, 0, 0, 0)); d = ImageDraw.Draw(grid)
    d.rounded_rectangle([gx - 14, 56, gx + gw + 14, 70 + gh + 14], 28, fill=(16, 28, 44, 215))
    lab = S.F('Bold', 38)
    for c in range(C):
        d.text((gx + c * cell + cell / 2, 26), chr(65 + c), font=lab, fill=S.YEL, anchor='mm')
    for r in range(Rw):
        d.text((gx - 46, 70 + r * cell + cell / 2), str(r + 1), font=lab, fill=S.YEL, anchor='mm')
        for c in range(C):
            im = odd if (c, r) == (col, row) else base
            grid.alpha_composite(im, (int(gx + c * cell + (cell - base.width) / 2), int(70 + r * cell + (cell - base.height) / 2) + base.height - im.height))
    hook = text_layer(v['hook'], 92, S.YEL, glow=S.YEL)
    ques = text_layer(v['question'], 62, S.WHITE)
    cta = text_layer(v.get('cta', '좌표만 댓글로!'), 74, S.MINT, glow=S.MINT)
    sub = text_layer(v['sub'], 42, (215, 225, 238), 'Bold') if v.get('sub') else None
    share = text_layer(v['share'], 40, (255, 214, 140), 'Bold') if v.get('share') else None
    brand = pill(v.get('brand', '퇴근 후 사건파일 · 두뇌퀴즈'), 30, (200, 212, 226), (16, 28, 44, 200))
    cy = gy + gh + 70 + 75

    def frame(t):
        ph = 2 * math.pi * t / LEN; fr = bg.copy()
        off = int((t / LEN) * 2 * 1920) % 1920; fr.alpha_composite(bok.crop((0, off, W, off + H)))
        put(fr, brand, W / 2, 80)
        put(fr, hook, W / 2, 200, 1 + 0.03 * math.sin(ph * 5))
        put(fr, ques, W / 2, 320)
        fr.alpha_composite(grid, (0, gy - 56 + 40))
        put(fr, cta, W / 2, cy, 1 + 0.04 * math.sin(ph * 5))
        if sub: put(fr, sub, W / 2, cy + 84)
        if share: put(fr, share, W / 2, cy + 142)
        d = ImageDraw.Draw(fr); x0, x1, y = 90, W - 90, H - 60
        d.rounded_rectangle([x0, y - 7, x1, y + 7], 7, fill=(255, 255, 255, 40))
        d.rounded_rectangle([x0, y - 7, x0 + (x1 - x0) * (t / LEN), y + 7], 7, fill=(*S.CORAL, 255) if t > LEN - 3 else (*S.MINT, 255))
        return fr

    n = int(LEN * R.SR); x = 1.0 * R.SR
    m = R.bgm(LEN + 1.0, v.get('seed', 1)); music = m[:n].copy(); fade = np.linspace(0, 1, int(x))
    music[:int(x)] = music[:int(x)] * fade + m[n:n + int(x)] * (1 - fade)
    L = int(0.04 * R.SR); tone = 0.22 * np.sin(2 * np.pi * 1800 * np.arange(L) / R.SR) * np.exp(-np.arange(L) / (0.008 * R.SR))
    mix = music * 0.5
    for s in range(1, 10): a = int(s * R.SR); mix[a:a + L] += tone * (1.7 if s >= 7 else 0.8)
    write_av(f'{ep}/grid.mp4', frame, LEN, norm(mix), {'start': 0.0, 'mid': 5.0, 'end': LEN - 1 / FPS}, T)
    print('grid ok')


if __name__ == '__main__':
    build(sys.argv[1])
