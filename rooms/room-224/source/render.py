"""ROOM 224 cards (주차장 후진) in the 3D style (kit/style3d.py), from the car-and-cones sprites made by scene3d.py, with
each plate's spin test written under it. All sprites are cropped to one shared box (q*/r*.png, with faint corner
pixels) so the boards keep their scale, also in the reel."""
import json, os, sys
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../kit')); sys.path.insert(0, HERE)
from style3d import *
from verify import BOARDS, GOOD
def STEER(st): return '핸들 그대로' if st == 0 else ('핸들 왼쪽' if st > 0 else '핸들 오른쪽') + (' 끝까지' if abs(st) == 30 else ' 살짝')
GEAR = {'D': '전진', 'R': '후진'}
B = os.path.join(HERE, '..', '.build-3d'); OUT = os.path.join(HERE, '..', 'cards')
ROOM, DATE = 224, '2026.12.29'
PROOF = json.load(open(os.path.join(HERE, '..', 'notes', 'proof.json')))
CODE = PROOF['unique_answer']
ims = {f'{s}{k}': Image.open(f'{B}/{s}{k}.png').convert('RGBA') for s in 'pa' for k in 'ABCD'}
bb = [im.getchannel('A').getbbox() for im in ims.values()]
BOX = (min(b[0] for b in bb) - 6, min(b[1] for b in bb) - 6, max(b[2] for b in bb) + 6, max(b[3] for b in bb) + 6)
for n, im in ims.items():
    c = im.crop(BOX); k = n[1]; out = Image.new('RGBA', (c.width, c.height + 100), (0, 0, 0, 0)); out.alpha_composite(c, (0, 0))
    g, st, _ = BOARDS[k]
    lines = ((f'{STEER(st)} · {GEAR[g]}', WHITE),) if n[0] == 'p' else ((f'{GEAR[g]} → {GOOD[k]}번 콘', MINT),)
    for j, (t, col) in enumerate(lines): put(out, text_layer(t, 64, col), c.width / 2, c.height + 52)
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


os.makedirs(OUT, exist_ok=True)
CTA4 = '4장까지 풀고 댓글에 암호를 남겨주세요'

fr = card(ROOM, DATE, 1, 7, '주차장 후진', '핸들을 꺾고 후진하면 어느 콘에?')
four(fr, 'q', 410)
cta(fr, '도전 → 4장까지  ·  정답 → 6~7장'); save(fr, 1)

fr = card(ROOM, DATE, 2, 7, '규칙', '위에서 본 자동차, 앞이 오른쪽')
fr.alpha_composite(panel(960, 330), (60, 290))
text_lines(fr, 100, 318, ['1. 노란 화살표 = 앞바퀴 방향 (운전석의 왼쪽 = 화면 위)', '2. 지붕 글자 D = 전진, R = 후진', '3. 그대로 움직이면 범퍼가 콘 하나에 닿아요',
                          '4. 닿는 콘에 붙은 번호는?', ('A~D 콘 번호가 각 자리 숫자', YEL)], 31)
one(fr, 'qA', 540, 900, 470, tag=False)
cta(fr, CTA4); save(fr, 2)

fr = card(ROOM, DATE, 3, 7, '암호 읽는 법', 'A B C D 순서로 닿는 콘 번호')
for n, k in enumerate('ABCD'):
    cx = 165 + n * 250; put(fr, pill(k, 40, INK, (244, 246, 250, 250), (26, 10)), cx, 470); put(fr, badge('?', 46), cx, 580)
fr.alpha_composite(panel(960, 300), (60, 700))
text_lines(fr, 540, 735, ['예: 3 · 9 · 1 · 4번 콘이라면', ('암호 3914', YEL), '', ('번호는 콘 왼쪽 동그라미', SOFT)], 36, center=True)
cta(fr, CTA4); save(fr, 3)

fr = card(ROOM, DATE, 4, 7, '네 자리 암호는?', '후진할 때 차 뒤는 어디로?')
four(fr, 'q', 410)
cta(fr, CTA4); save(fr, 4)

fr = card(ROOM, DATE, 5, 7, '힌트', '꺾이는 건 앞바퀴뿐이에요', CORAL)
fr.alpha_composite(panel(960, 270), (60, 300))
text_lines(fr, 100, 330, [('차는 꺾은 쪽의 한 점을 중심으로 돌아요', WHITE), '후진은 같은 원을 거꾸로 가는 것', '앞은 반대로, 뒤는 꺾은 쪽으로 가요',
                          ('후진하면 방향이 뒤집힌다? 함정', YEL)], 33)
one(fr, 'qD', 540, 900, 470, tag=False)
cta(fr, '다음 장부터 정답 · 먼저 멈춰서 풀어보세요', CORAL); save(fr, 5)

fr = card(ROOM, DATE, 6, 7, f'정답 공개 · {CODE}', '빨간 점 = 범퍼가 지나간 길')
four(fr, 'r', 410, vals=list(CODE))
cta(fr, '맞혔다면 댓글로 인증해 주세요'); save(fr, 6)

fr = card(ROOM, DATE, 7, 7, '탈출 성공', '핸들 꺾은 쪽으로 차 뒤가 가요')
one(fr, 'rA', 285, 560, 420, tag=False); one(fr, 'rC', 795, 560, 420, tag=False)
fr.alpha_composite(panel(960, 280), (60, 860))
text_lines(fr, 100, 885, ['A·D 왼쪽으로 꺾고 후진 → 뒤가 왼쪽 → 8, 6', 'B 오른쪽 살짝 전진 → 7 · C 오른쪽 후진 → 4', '함정: 후진이라 반대로 하면 6958'], 30)
put(fr, text_layer(' '.join(CODE), 90, MINT, glow=MINT), 540, 1100)
cta(fr, '맞혔다면 좋아요 · 다음 방은 팔로우!'); save(fr, 7)
print('cards ok')
