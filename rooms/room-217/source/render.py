"""ROOM 217 cards (회전목마 바깥 말) in the 3D style (kit/style3d.py), from the carousel sprites made by
scene3d.py, with each board's horse radii and speed written under it. All sprites are cropped to one shared box around the window frame
(q*/r*.png, with faint corner pixels) so every board keeps the same scale, also in the reel."""
import json, os, sys
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../kit')); sys.path.insert(0, HERE)
from style3d import *
from verify import BOARDS, GOOD
B = os.path.join(HERE, '..', '.build-3d'); OUT = os.path.join(HERE, '..', 'cards')
ROOM, DATE = 217, '2026.12.26'
PROOF = json.load(open(os.path.join(HERE, '..', 'notes', 'proof.json')))
CODE = PROOF['unique_answer']
f = lambda x: str(int(x)) if x.denominator == 1 else f'{float(x):g}'
ims = {f'{s}{k}': Image.open(f'{B}/{s}{k}.png').convert('RGBA') for s in 'pa' for k in 'ABCD'}
bb = [im.getchannel('A').getbbox() for im in ims.values()]
BOX = (min(b[0] for b in bb) - 6, min(b[1] for b in bb) - 6, max(b[2] for b in bb) + 6, max(b[3] for b in bb) + 6)
for n, im in ims.items():
    c = im.crop(BOX); k = n[1]; r1, v1, r2 = BOARDS[k]; out = Image.new('RGBA', (c.width, c.height + 170), (0, 0, 0, 0)); out.alpha_composite(c, (0, 0))
    if n[0] == 'p': lines = ((f'흰 말 {r1} m · 초속 {v1} m', WHITE), (f'노란 말 {r2} m → 초속?', YEL))
    else: lines = ((f'노란 말 초속 {GOOD[k]} m', MINT), (f'{v1} × {r2}/{r1} = {GOOD[k]}', SOFT))
    for j, (t, col) in enumerate(lines): put(out, text_layer(t, 66 if j == 0 else 60, col), c.width / 2, c.height + 46 + j * 80)
    out.putpixel((0, 0), (255, 255, 255, 44)); out.putpixel((out.width - 1, out.height - 1), (255, 255, 255, 44))
    out.save(f'{B}/{"q" if n[0] == "p" else "r"}{n[1]}.png')


def one(fr, name, cx, cy, w, tag=True, val=None):
    im = Image.open(f'{B}/{name}.png'); sc = w / im.width; im = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS)
    x0, y0 = cx - im.width / 2, cy - im.height / 2; fr.alpha_composite(im, (int(x0), int(y0)))
    if tag: put(fr, pill(name[1], 36, INK, (244, 246, 250, 245), (18, 6)), x0 + 30, y0 + 30)
    if val: put(fr, badge(val, 46), x0 + im.width - 50, y0 + 44)


POS = [(285, 505), (795, 505), (285, 945), (795, 945)]


def four(fr, pre, w=500, vals=None):
    for i, k in enumerate('ABCD'): one(fr, pre + k, POS[i][0], POS[i][1], w, val=vals[i] if vals else None)


def save(fr, n): fr.convert('RGB').save(f'{OUT}/card-{n:02d}.png')


CTA4 = '4장까지 풀고 댓글에 암호를 남겨주세요'

fr = card(ROOM, DATE, 1, 7, '회전목마 바깥 말', '같이 도는데 속도도 같을까요?')
four(fr, 'q', 440)
cta(fr, '도전 → 4장까지  ·  정답 → 6~7장'); save(fr, 1)

fr = card(ROOM, DATE, 2, 7, '규칙', '회전목마가 일정하게 돌고 있어요')
fr.alpha_composite(panel(960, 300), (60, 290))
text_lines(fr, 100, 322, ['1. 원판의 원은 중심에서 1 m마다 그렸어요', '2. 흰 말의 거리와 속도를 알려 드려요', '3. 노란 말은 초속 몇 m로 움직일까요?',
                          '4. 두 말은 같은 원판에 붙어 있어요', ('A~D 노란 말 초속(m)이 각 자리 숫자', YEL)], 32)
one(fr, 'qA', 540, 880, 600, tag=False)
cta(fr, CTA4); save(fr, 2)

fr = card(ROOM, DATE, 3, 7, '암호 읽는 법', 'A B C D 순서로 노란 말 초속(m)')
for n, k in enumerate('ABCD'):
    cx = 165 + n * 250; put(fr, pill(k, 40, INK, (244, 246, 250, 250), (26, 10)), cx, 470); put(fr, badge('?', 46), cx, 580)
fr.alpha_composite(panel(960, 300), (60, 700))
text_lines(fr, 540, 735, ['예: 초속 3 · 7 · 5 · 2 m라면', ('암호 3752', YEL), '', ('한 바퀴 도는 시간은 누구나 같아요', SOFT)], 36, center=True)
cta(fr, CTA4); save(fr, 3)

fr = card(ROOM, DATE, 4, 7, '네 자리 암호는?', '노란 말은 초속 몇 m?')
four(fr, 'q', 440)
cta(fr, CTA4); save(fr, 4)

fr = card(ROOM, DATE, 5, 7, '힌트', '바깥 말은 더 큰 원을 같은 시간에 돌아요', CORAL)
fr.alpha_composite(panel(960, 270), (60, 300))
text_lines(fr, 100, 330, [('원의 둘레는 반지름에 비례해요', WHITE), '중심에서 2배 멀면 2배 빨라요', '절반 거리면 절반 속도',
                          ('같이 도니까 같은 속도? 함정', YEL)], 34)
one(fr, 'qC', 540, 880, 600, tag=False)
cta(fr, '다음 장부터 정답 · 먼저 멈춰서 풀어보세요', CORAL); save(fr, 5)

fr = card(ROOM, DATE, 6, 7, f'정답 공개 · {CODE}', '민트 원 = 노란 말이 한 바퀴에 도는 길')
four(fr, 'r', 440, vals=list(CODE))
cta(fr, '맞혔다면 댓글로 인증해 주세요'); save(fr, 6)

fr = card(ROOM, DATE, 7, 7, '탈출 성공', '속도는 중심에서 거리에 비례해요')
one(fr, 'rA', 285, 560, 470, tag=False); one(fr, 'rC', 795, 560, 470, tag=False)
fr.alpha_composite(panel(960, 280), (60, 860))
text_lines(fr, 100, 885, ['A: 2 m에서 초속 1 m → 6 m는 3배 → 3', 'C: 6 m에서 초속 3 m → 2 m는 1/3 → 1', 'B 3 → 6 m: 2배 → 2 · D 4 → 6 m: 1.5배 → 3'], 30)
put(fr, text_layer(' '.join(CODE), 90, MINT, glow=MINT), 540, 1100)
cta(fr, '맞혔다면 좋아요 · 다음 방은 팔로우!'); save(fr, 7)
print('cards ok')
