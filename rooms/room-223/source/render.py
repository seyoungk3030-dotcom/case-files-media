"""ROOM 223 cards (잔디 스프링클러) in the 3D style (kit/style3d.py), from the sprinkler sprites made by scene3d.py, with
each plate's spin test written under it. All sprites are cropped to one shared box (q*/r*.png, with faint corner
pixels) so the boards keep their scale, also in the reel."""
import json, os, sys
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../kit')); sys.path.insert(0, HERE)
from style3d import *
from verify import BOARDS, GOOD
STEP = {1: '한 칸', 2: '두 칸', 3: '세 칸'}
B = os.path.join(HERE, '..', '.build-3d'); OUT = os.path.join(HERE, '..', 'cards')
ROOM, DATE = 223, '2026.12.28'
PROOF = json.load(open(os.path.join(HERE, '..', 'notes', 'proof.json')))
CODE = PROOF['unique_answer']
ims = {f'{s}{k}': Image.open(f'{B}/{s}{k}.png').convert('RGBA') for s in 'pa' for k in 'ABCD'}
bb = [im.getchannel('A').getbbox() for im in ims.values()]
BOX = (min(b[0] for b in bb) - 6, min(b[1] for b in bb) - 6, max(b[2] for b in bb) + 6, max(b[3] for b in bb) + 6)
for n, im in ims.items():
    c = im.crop(BOX); k = n[1]; out = Image.new('RGBA', (c.width, c.height + 100), (0, 0, 0, 0)); out.alpha_composite(c, (0, 0))
    lines = ((f'물을 틀면 {STEP[BOARDS[k][2]]} 회전', WHITE),) if n[0] == 'p' else ((f'{STEP[BOARDS[k][2]]} 회전 → {GOOD[k]}번', MINT),)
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

fr = card(ROOM, DATE, 1, 7, '잔디 스프링클러', '물을 틀면 어느 쪽으로 돌까?')
four(fr, 'q', 410)
cta(fr, '도전 → 4장까지  ·  정답 → 6~7장'); save(fr, 1)

fr = card(ROOM, DATE, 2, 7, '규칙', '위에서 본 잔디 스프링클러')
fr.alpha_composite(panel(960, 330), (60, 290))
text_lines(fr, 100, 318, ['1. 말뚝 번호는 맨 위 1번부터 시계 방향', '2. 파란 점 = 노즐에서 뿜어지는 물줄기', '3. 물을 틀면 적힌 칸 수만큼 돌아요',
                          '4. 돈 뒤 빨간 팔이 가리키는 말뚝은?', ('A~D 말뚝 번호가 각 자리 숫자', YEL)], 31)
one(fr, 'qA', 540, 900, 500, tag=False)
cta(fr, CTA4); save(fr, 2)

fr = card(ROOM, DATE, 3, 7, '암호 읽는 법', 'A B C D 순서로 말뚝 번호')
for n, k in enumerate('ABCD'):
    cx = 165 + n * 250; put(fr, pill(k, 40, INK, (244, 246, 250, 250), (26, 10)), cx, 470); put(fr, badge('?', 46), cx, 580)
fr.alpha_composite(panel(960, 300), (60, 700))
text_lines(fr, 540, 735, ['예: 4 · 1 · 8 · 3번 말뚝이라면', ('암호 4183', YEL), '', ('한 칸 = 말뚝 하나 (45도)', SOFT)], 36, center=True)
cta(fr, CTA4); save(fr, 3)

fr = card(ROOM, DATE, 4, 7, '네 자리 암호는?', '물줄기 방향을 잘 보세요')
four(fr, 'q', 410)
cta(fr, CTA4); save(fr, 4)

fr = card(ROOM, DATE, 5, 7, '힌트', '물을 밀어내면 나도 밀려요', CORAL)
fr.alpha_composite(panel(960, 270), (60, 300))
text_lines(fr, 100, 330, [('노즐이 물을 한쪽으로 밀어내면', WHITE), '그 반작용으로 노즐은 반대쪽으로 밀려요', '로켓이 나는 것과 같은 원리',
                          ('물 뿜는 쪽으로 돈다? 함정', YEL)], 33)
one(fr, 'qB', 540, 900, 500, tag=False)
cta(fr, '다음 장부터 정답 · 먼저 멈춰서 풀어보세요', CORAL); save(fr, 5)

fr = card(ROOM, DATE, 6, 7, f'정답 공개 · {CODE}', '민트 고리 = 빨간 팔이 멈춘 말뚝')
four(fr, 'r', 410, vals=list(CODE))
cta(fr, '맞혔다면 댓글로 인증해 주세요'); save(fr, 6)

fr = card(ROOM, DATE, 7, 7, '탈출 성공', '스프링클러는 물줄기 반대로 돌아요')
one(fr, 'rA', 285, 560, 440, tag=False); one(fr, 'rB', 795, 560, 440, tag=False)
fr.alpha_composite(panel(960, 280), (60, 860))
text_lines(fr, 100, 885, ['A·C 물이 시계 방향 → 팔은 반시계 → 7, 5', 'B·D 물이 반시계 방향 → 팔은 시계 → 6, 2', '함정: 물 방향으로 돌리면 3876'], 30)
put(fr, text_layer(' '.join(CODE), 90, MINT, glow=MINT), 540, 1100)
cta(fr, '맞혔다면 좋아요 · 다음 방은 팔로우!'); save(fr, 7)
print('cards ok')
