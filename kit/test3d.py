"""5-question score TEST reel (format test SY approved 2026-12-01): "일상 물리 테스트 N탄". Question 1 is on screen from
frame 0; each question gets a 3 s countdown, then the right option lights up with a one-line reason; score dots fill
along the top; the end card asks for the score in the comments and a follow for the next 탄. No narration.
Episode dir needs test.json:
 {"seed": 2, "series": "일상 물리 테스트", "no": 1, "promise": "5문제 다 맞히면 상위 1%",
  "qs": [{"sprite": "<abs png>", "q": ["line 1", "line 2"], "options": ["..", "..", ".."], "answer": 3, "why": "one line"}, ...]}
Usage: python3 -I test3d.py <abs episode_dir>  → <ep>/test.mp4 and .build-test/qa-*.png"""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fmt_common import *

IN, COUNT, SHOW, END = 0.5, 3.0, 2.4, 3.6


def build(ep):
    v = json.load(open(f'{ep}/test.json')); T = f'{ep}/.build-test'; os.makedirs(T, exist_ok=True)
    qs = v['qs']; N = len(qs); SEG = IN + COUNT + SHOW; total = N * SEG + END
    bg, bok = background(v.get('seed', 2))
    title = text_layer(f"{v['series']} {v['no']}탄", 76, S.YEL, glow=S.YEL)
    prom = text_layer(v['promise'], 44, S.WHITE, 'Bold')
    brand = pill(v.get('brand', '퇴근 후 사건파일 · 상식퀴즈'), 28, (200, 212, 226), (16, 28, 44, 200))
    Q = []
    for i, q in enumerate(qs):
        spr = trim(Image.open(q['sprite']).convert('RGBA')); h = 520
        spr = spr.resize((round(spr.width * h / spr.height), h), Image.LANCZOS)
        if spr.width > 860: spr = spr.resize((860, round(spr.height * 860 / spr.width)), Image.LANCZOS)
        Q.append(dict(spr=spr, tag=pill(f'Q{i + 1}', 40, (16, 28, 44), (*S.MINT, 255), (24, 8)),
                      lines=[text_layer(s, 58, S.WHITE) for s in q['q']],
                      rows={st: [option_row(j, s, state=('idle' if st == 'idle' else ('right' if j + 1 == q['answer'] else 'wrong')))
                                 for j, s in enumerate(q['options'])] for st in ('idle', 'shown')},
                      why=text_layer(q['why'], 44, S.YEL, 'Bold')))
    nums = {n: text_layer(str(n), 110, S.WHITE) for n in range(4)}
    endl = [text_layer('몇 개 맞혔나요?', 96, S.YEL, glow=S.YEL), text_layer('점수를 댓글로! (예: 4개)', 62, S.MINT, glow=S.MINT),
            text_layer(f"{v['no'] + 1}탄은 팔로우하고 보기", 54, S.WHITE, 'Bold')]

    def frame(t):
        fr = bg.copy(); off = int(t * 22) % H; fr.alpha_composite(bok.crop((0, off, W, off + H)))
        put(fr, brand, W / 2, 60); put(fr, title, W / 2, 150); put(fr, prom, W / 2, 240)
        k = min(N - 1, int(t // SEG)); lt = t - k * SEG; done = min(N, int((t + 0) // SEG) + (1 if lt >= IN + COUNT else 0)) if t < N * SEG else N
        d = ImageDraw.Draw(fr)
        for j in range(N):   # score dots
            cx = W / 2 + (j - (N - 1) / 2) * 70; col = S.MINT if j < done else ((*S.YEL,) if j == k and t < N * SEG else (60, 74, 96))
            d.ellipse([cx - 16, 300 - 16, cx + 16, 300 + 16], fill=(*col[:3], 255))
        if t >= N * SEG:
            et = t - N * SEG
            for j, lay in enumerate(endl): put(fr, lay, W / 2, 820 + j * 150, ease_out_back((et - 0.15 * j) / 0.45))
            return fr
        q = Q[k]; a = ease_out_back(lt / IN) if k > 0 else 1.0; dx = (1 - a) * 300; al = min(1, lt / 0.25) if k > 0 else 1
        put(fr, q['tag'], W / 2, 390, 1, al)
        for j, lay in enumerate(q['lines']): put(fr, lay, W / 2 + dx, 470 + j * 74, 1, al)
        put(fr, q['spr'], W / 2 + dx, 900 + 6 * math.sin(t * 2), 1, al)
        shown = lt >= IN + COUNT
        for j, lay in enumerate(q['rows']['shown' if shown else 'idle']):
            put(fr, lay, W / 2 + dx, 1270 + j * 148, ease_out_back((lt - IN - COUNT) / 0.35) if shown and j + 1 == qs[k]['answer'] else 1, al)
        if not shown and lt >= IN:
            pt = lt - IN; left = COUNT - pt; r = 50; cx, cyy = W - 100, 390
            d.ellipse([cx - r, cyy - r, cx + r, cyy + r], fill=(16, 28, 44, 210), outline=(255, 255, 255, 50), width=10)
            d.arc([cx - r, cyy - r, cx + r, cyy + r], -90, -90 + 360 * max(0, left / COUNT), fill=S.CORAL if left < 1.5 else S.MINT, width=10)
            put(fr, nums[max(0, math.ceil(left - 1e-6))], cx, cyy, 0.52)
        if shown: put(fr, q['why'], W / 2, 1720, 1, min(1, (lt - IN - COUNT) / 0.3))
        return fr

    n = int(total * R.SR) + R.SR; mix = np.zeros(n)
    def add(s, at): s0 = int(at * R.SR); mix[s0:s0 + len(s)] += s[:max(0, n - s0)]
    L = int(0.04 * R.SR); tone = 0.25 * np.sin(2 * np.pi * 1800 * np.arange(L) / R.SR) * np.exp(-np.arange(L) / (0.008 * R.SR))
    for k in range(N):
        t0 = k * SEG
        if k: add(sfx(0.25, 'pop'), t0)
        for s in range(3): add(tone, t0 + IN + s)
        add(sfx(1.6, 'chime'), t0 + IN + COUNT)
    add(sfx(0.3, 'thud'), N * SEG)
    music = R.bgm(n / R.SR, v.get('seed', 2)); mix = (mix + music[:n] * 0.22)[:int(total * R.SR)]
    f = int(0.8 * R.SR); mix[-f:] *= np.linspace(1, 0, f)
    qa = {f'q{k + 1}': k * SEG + IN + 1.0 for k in range(N)} | {f'a{k + 1}': k * SEG + IN + COUNT + 1.2 for k in range(N)} | {'end': total - 0.5}
    write_av(f'{ep}/test.mp4', frame, total, norm(mix), qa, T)
    print(f'test ok {total:.1f}s')


if __name__ == '__main__':
    build(sys.argv[1])
