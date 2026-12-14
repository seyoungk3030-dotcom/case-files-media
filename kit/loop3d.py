"""10 s answer-less LOOP reel (format test SY approved 2026-12-01, from reference research growth/reference-accounts.md):
the whole question is on screen from frame 0, nothing enters or leaves, so the last frame flows into the first and
the reel replays. One question, options 1/2/3, CTA "번호만 댓글로". No narration; looped BGM + soft ticks.
Episode dir needs loop.json:
 {"seed": 1, "sprite": "<abs png>", "sprite_w": 820, "hook": "상위 1%만 맞히는 문제", "question": ["line 1", "line 2"],
  "caption": "under sprite", "options": ["...", "...", "..."], "answer": 2, "cta": "번호만 댓글로!", "sub": "정답은 오늘 밤 ROOM에서",
  "brand": "퇴근 후 사건파일", "share": "틀릴 것 같은 친구한테 보내기 (optional, algorithm-playbook: sends)"}
Usage: python3 -I loop3d.py <abs episode_dir>  → <ep>/loop.mp4 and .build-loop/qa-*.png"""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fmt_common import *

LEN = 10.0


def build(ep):
    v = json.load(open(f'{ep}/loop.json')); T = f'{ep}/.build-loop'; os.makedirs(T, exist_ok=True)
    global LEN; LEN = float(v.get('len', 10.0))   # optional shorter loop, e.g. 6 s (test slot)
    bg, bok = background(v.get('seed', 1))
    spr = trim(Image.open(v['sprite']).convert('RGBA')); sw = v.get('sprite_w', 820)
    spr = spr.resize((sw, round(spr.height * sw / spr.width)), Image.LANCZOS)
    if spr.height > 600: spr = spr.resize((round(spr.width * 600 / spr.height), 600), Image.LANCZOS)
    hook = text_layer(v['hook'], 100, S.YEL, glow=S.YEL)
    if hook.width > 1010: hook = text_layer(v['hook'], int(100 * 1010 / hook.width), S.YEL, glow=S.YEL)   # long hooks shrink to fit
    ques = [text_layer(s, 64, S.WHITE) for s in v['question']]
    cap = text_layer(v['caption'], 44, (205, 216, 232), 'Bold') if v.get('caption') else None
    rows = [option_row(i, s) for i, s in enumerate(v['options'])]
    cta = text_layer(v.get('cta', '번호만 댓글로!'), 78, S.MINT, glow=S.MINT)
    sub = text_layer(v.get('sub', ''), 44, (215, 225, 238), 'Bold') if v.get('sub') else None
    share = text_layer(v['share'], 40, (255, 214, 140), 'Bold') if v.get('share') else None
    brand = pill(v.get('brand', '퇴근 후 사건파일 · 상식퀴즈'), 30, (200, 212, 226), (16, 28, 44, 200))
    SY = 450 + spr.height / 2 + 10 + max(0, (600 - spr.height) * 0.6)
    oy0 = SY + spr.height / 2 + (90 if cap else 40) + 60
    over = oy0 + len(rows) * 140 + 10 + 150 - (H - 110)   # keep the share line above the timer bar (4-option layouts)
    if over > 0: SY -= over; oy0 -= over

    def frame(t):
        ph = 2 * math.pi * t / LEN; fr = bg.copy()
        off = int((t / LEN) * 2 * 1920) % 1920; fr.alpha_composite(bok.crop((0, off, W, off + H)))  # one full bokeh cycle per loop
        put(fr, brand, W / 2, 80)
        put(fr, hook, W / 2, 205, 1 + 0.03 * math.sin(ph * 5))
        for j, lay in enumerate(ques): put(fr, lay, W / 2, 330 + j * 84)
        put(fr, spr, W / 2, SY + 10 * math.sin(ph * 2))
        if cap: put(fr, cap, W / 2, SY + spr.height / 2 + 45)
        for j, lay in enumerate(rows): put(fr, lay, W / 2, oy0 + j * 140, 1 + 0.025 * max(0, math.sin(ph * 5 - j * 1.2)))
        cy = oy0 + len(rows) * 140 + 10
        put(fr, cta, W / 2, cy, 1 + 0.04 * math.sin(ph * 5)); 
        if sub: put(fr, sub, W / 2, cy + 88)
        if share: put(fr, share, W / 2, cy + 150)
        d = ImageDraw.Draw(fr); x0, x1, y = 90, W - 90, H - 60   # loop timer bar (resets with the replay)
        d.rounded_rectangle([x0, y - 7, x1, y + 7], 7, fill=(255, 255, 255, 40))
        d.rounded_rectangle([x0, y - 7, x0 + (x1 - x0) * (t / LEN), y + 7], 7, fill=(*S.CORAL, 255) if t > LEN - 3 else (*S.MINT, 255))
        return fr

    n = int(LEN * R.SR); x = 1.0 * R.SR
    m = R.bgm(LEN + 1.0, v.get('seed', 1)); music = m[:n].copy(); fade = np.linspace(0, 1, int(x))
    music[:int(x)] = music[:int(x)] * fade + m[n:n + int(x)] * (1 - fade)   # crossfade tail into head = seamless loop
    L = int(0.04 * R.SR); tone = 0.22 * np.sin(2 * np.pi * 1800 * np.arange(L) / R.SR) * np.exp(-np.arange(L) / (0.008 * R.SR))
    mix = music * 0.5
    for s in range(1, int(LEN)): a = int(s * R.SR); mix[a:a + L] += tone * (1.7 if s >= LEN - 3 else 0.8)
    write_av(f'{ep}/loop.mp4', frame, LEN, norm(mix), {'start': 0.0, 'mid': LEN / 2, 'end': LEN - 1 / FPS}, T)
    print('loop ok')


if __name__ == '__main__':
    build(sys.argv[1])
