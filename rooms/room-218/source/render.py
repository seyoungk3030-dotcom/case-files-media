"""ROOM 218 cards (계단 오르는 방법) in the 3D style (kit/style3d.py), from the staircase sprites made by
scene3d.py, with each board's steps and allowed strides written under it. All sprites are cropped to one shared box around the window frame
(q*/r*.png, with faint corner pixels) so every board keeps the same scale, also in the reel."""
import json, os, sys
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../kit')); sys.path.insert(0, HERE)
from style3d import *
from verify import BOARDS, GOOD, ladder
B = os.path.join(HERE, '..', '.build-3d'); OUT = os.path.join(HERE, '..', 'cards')
ROOM, DATE = 218, '2026.12.26'
PROOF = json.load(open(os.path.join(HERE, '..', 'notes', 'proof.json')))
CODE = PROOF['unique_answer']
f = lambda x: str(int(x)) if x.denominator == 1 else f'{float(x):g}'
ims = {f'{s}{k}': Image.open(f'{B}/{s}{k}.png').convert('RGBA') for s in 'pa' for k in 'ABCD'}
bb = [im.getchannel('A').getbbox() for im in ims.values()]
BOX = (min(b[0] for b in bb) - 6, min(b[1] for b in bb) - 6, max(b[2] for b in bb) + 6, max(b[3] for b in bb) + 6)
for n, im in ims.items():
    c = im.crop(BOX); k = n[1]; ns, st = BOARDS[k]; sts = '·'.join(map(str, st)); out = Image.new('RGBA', (c.width, c.height + 170), (0, 0, 0, 0)); out.alpha_composite(c, (0, 0))
    if n[0] == 'p': lines = ((f'{ns}칸 · 한 번에 {sts}칸씩', WHITE), ('오르는 방법은 몇 가지?', YEL))
    else: lines = ((f'{GOOD[k]}가지', MINT), (' → '.join(map(str, ladder(ns, st))), SOFT))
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

fr = card(ROOM, DATE, 1, 7, '계단 오르는 방법', '계단이 4칸이면 방법도 4가지?')
four(fr, 'q', 440)
cta(fr, '도전 → 4장까지  ·  정답 → 6~7장'); save(fr, 1)

fr = card(ROOM, DATE, 2, 7, '규칙', '아이가 맨 위 깃발 칸까지 올라가요')
fr.alpha_composite(panel(960, 300), (60, 290))
text_lines(fr, 100, 322, ['1. 한 걸음에 오르는 칸 수는 보드마다 정해져 있어요', '2. 맨 위 칸에 정확히 멈춰야 해요', '3. 1+2와 2+1은 다른 방법이에요',
                          '4. 오르는 방법은 모두 몇 가지?', ('A~D 방법의 수가 각 자리 숫자', YEL)], 31)
one(fr, 'qA', 540, 880, 600, tag=False)
cta(fr, CTA4); save(fr, 2)

fr = card(ROOM, DATE, 3, 7, '암호 읽는 법', 'A B C D 순서로 방법의 수')
for n, k in enumerate('ABCD'):
    cx = 165 + n * 250; put(fr, pill(k, 40, INK, (244, 246, 250, 250), (26, 10)), cx, 470); put(fr, badge('?', 46), cx, 580)
fr.alpha_composite(panel(960, 300), (60, 700))
text_lines(fr, 540, 735, ['예: 3 · 7 · 5 · 2가지라면', ('암호 3752', YEL), '', ('1+1+2, 1+2+1, 2+1+1 … 적어 보세요', SOFT)], 36, center=True)
cta(fr, CTA4); save(fr, 3)

fr = card(ROOM, DATE, 4, 7, '네 자리 암호는?', '깃발까지 오르는 방법은 몇 가지?')
four(fr, 'q', 440)
cta(fr, CTA4); save(fr, 4)

fr = card(ROOM, DATE, 5, 7, '힌트', '마지막 한 걸음이 어디서 왔는지 보세요', CORAL)
fr.alpha_composite(panel(960, 270), (60, 300))
text_lines(fr, 100, 330, [('한 칸씩 아래부터 방법 수를 적어요', WHITE), '각 칸 = 한 걸음에 올 수 있는 아래 칸들의 합', '1칸·2칸씩: 1, 2, 3, 5, 8 …',
                          ('계단 수 = 방법 수? 함정', YEL)], 33)
one(fr, 'qB', 540, 880, 600, tag=False)
cta(fr, '다음 장부터 정답 · 먼저 멈춰서 풀어보세요', CORAL); save(fr, 5)

fr = card(ROOM, DATE, 6, 7, f'정답 공개 · {CODE}', '각 칸의 숫자 = 그 칸에 서는 방법 수')
four(fr, 'r', 440, vals=list(CODE))
cta(fr, '맞혔다면 댓글로 인증해 주세요'); save(fr, 6)

fr = card(ROOM, DATE, 7, 7, '탈출 성공', '아래 칸들의 방법 수를 더해 올라가요')
one(fr, 'rD', 285, 560, 470, tag=False); one(fr, 'rC', 795, 560, 470, tag=False)
fr.alpha_composite(panel(960, 280), (60, 860))
text_lines(fr, 100, 885, ['A 4칸(1·2): 1, 2, 3, 5 → 5 · D 5칸: … 8', 'B 5칸(1·3): 1, 1, 2, 3, 4 → 4', 'C 3칸(1·2·3): 1, 2, 4 → 4'], 30)
put(fr, text_layer(' '.join(CODE), 90, MINT, glow=MINT), 540, 1100)
cta(fr, '맞혔다면 좋아요 · 다음 방은 팔로우!'); save(fr, 7)
print('cards ok')
