"""ROOM 221 cards (책 정리) in the 3D style (kit/style3d.py), from the bookshelf sprites made by scene3d.py, with each
board's book count written under it. All sprites are cropped to one shared box (q*/r*.png, with faint corner
pixels) so the boards keep their scale, also in the reel."""
import json, os, sys
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../kit')); sys.path.insert(0, HERE)
from style3d import *
from verify import BOARDS, GOOD, MIS, loops
B = os.path.join(HERE, '..', '.build-3d'); OUT = os.path.join(HERE, '..', 'cards')
ROOM, DATE = 221, '2026.12.27'
PROOF = json.load(open(os.path.join(HERE, '..', 'notes', 'proof.json')))
CODE = PROOF['unique_answer']
ims = {f'{s}{k}': Image.open(f'{B}/{s}{k}.png').convert('RGBA') for s in 'pa' for k in 'ABCD'}
bb = [im.getchannel('A').getbbox() for im in ims.values()]
BOX = (min(b[0] for b in bb) - 6, min(b[1] for b in bb) - 6, max(b[2] for b in bb) + 6, max(b[3] for b in bb) + 6)
for n, im in ims.items():
    c = im.crop(BOX); k = n[1]; out = Image.new('RGBA', (c.width, c.height + 170), (0, 0, 0, 0)); out.alpha_composite(c, (0, 0))
    if n[0] == 'p': lines = ((f'책 {len(BOARDS[k])}권 · 1부터 차례로', WHITE), ('최소 몇 번 맞바꿀까?', YEL))
    else: lines = ((f'{GOOD[k]}번', MINT), (f'제자리 아닌 {MIS[k]}권 − 고리 {len(loops(BOARDS[k]))}개', SOFT))
    for j, (t, col) in enumerate(lines): put(out, text_layer(t, 60, col), c.width / 2, c.height + 46 + j * 80)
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

fr = card(ROOM, DATE, 1, 7, '책 정리', '섞인 책 6권, 6번 바꿔야 할까?')
four(fr, 'q', 440)
cta(fr, '도전 → 4장까지  ·  정답 → 6~7장'); save(fr, 1)

fr = card(ROOM, DATE, 2, 7, '규칙', '책을 왼쪽부터 1, 2, 3 … 순서로 꽂아요')
fr.alpha_composite(panel(960, 330), (60, 290))
text_lines(fr, 100, 318, ['1. 한 번에 아무 책 두 권의 자리를 맞바꿔요', '2. 붙어 있지 않은 책끼리도 바꿀 수 있어요',
                          '3. 다른 방법(빼서 밀어 넣기)은 없어요', '4. 다 정리하려면 최소 몇 번?', ('A~D 최소 횟수가 각 자리 숫자', YEL)], 31)
one(fr, 'qB', 540, 880, 600, tag=False)
cta(fr, CTA4); save(fr, 2)

fr = card(ROOM, DATE, 3, 7, '암호 읽는 법', 'A B C D 순서로 최소 횟수')
for n, k in enumerate('ABCD'):
    cx = 165 + n * 250; put(fr, pill(k, 40, INK, (244, 246, 250, 250), (26, 10)), cx, 470); put(fr, badge('?', 46), cx, 580)
fr.alpha_composite(panel(960, 300), (60, 700))
text_lines(fr, 540, 735, ['예: 1 · 6 · 3 · 2번이라면', ('암호 1632', YEL), '', ('한 번에 두 권이 다 제자리로 갈 때도 있어요', SOFT)], 36, center=True)
cta(fr, CTA4); save(fr, 3)

fr = card(ROOM, DATE, 4, 7, '네 자리 암호는?', '최소 몇 번 맞바꾸면 정리될까?')
four(fr, 'q', 440)
cta(fr, CTA4); save(fr, 4)

fr = card(ROOM, DATE, 5, 7, '힌트', '서로 자리를 물고 도는 고리를 찾아요', CORAL)
fr.alpha_composite(panel(960, 270), (60, 300))
text_lines(fr, 100, 330, [('1번 자리에 있는 책의 제자리로, 또 그 자리 책의 제자리로', WHITE), '출발점으로 돌아오면 고리 하나', '책 k권짜리 고리는 k−1번이면 정리돼요',
                          ('틀린 책 수 = 횟수? 함정', YEL)], 31)
one(fr, 'qC', 540, 880, 600, tag=False)
cta(fr, '다음 장부터 정답 · 먼저 멈춰서 풀어보세요', CORAL); save(fr, 5)

fr = card(ROOM, DATE, 6, 7, f'정답 공개 · {CODE}', '정리된 모습 · 최소 맞바꾸기 횟수')
four(fr, 'r', 440, vals=list(CODE))
cta(fr, '맞혔다면 댓글로 인증해 주세요'); save(fr, 6)

fr = card(ROOM, DATE, 7, 7, '탈출 성공', '고리 하나는 (권수 − 1)번이면 끝나요')
one(fr, 'qD', 285, 560, 470, tag=False); one(fr, 'rD', 795, 560, 470, tag=False)
fr.alpha_composite(panel(960, 280), (60, 860))
text_lines(fr, 100, 885, ['A 2→3→1 고리 3권 = 2번 · B 3권 고리 + 2권 고리 = 2 + 1', 'C 6권이 한 고리 = 5번 · D 1↔4, 2↔3, 5→7→6 = 1 + 1 + 2', '틀린 책 수(3 · 5 · 6 · 7)보다 항상 적어요'], 29)
put(fr, text_layer(' '.join(CODE), 90, MINT, glow=MINT), 540, 1100)
cta(fr, '맞혔다면 좋아요 · 다음 방은 팔로우!'); save(fr, 7)
print('cards ok')
