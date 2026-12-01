"""ROOM 222 cards (삶은 달걀 찾기) in the 3D style (kit/style3d.py), from the egg-plate sprites made by scene3d.py, with
each plate's spin test written under it. All sprites are cropped to one shared box (q*/r*.png, with faint corner
pixels) so the boards keep their scale, also in the reel."""
import json, os, sys
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../kit')); sys.path.insert(0, HERE)
from style3d import *
from verify import BOARDS, GOOD
TEST = {'stop': '멈췄다 뗀 직후', 'spin': '똑같이 돌리고 5초 뒤', 'stand': '세게 돌렸더니'}
WHY = {'stop': '날달걀은 속이 돌아 다시 돌아요', 'spin': '날달걀은 속이 출렁여 금방 서요', 'stand': '삶은 달걀만 일어서서 돌아요'}
B = os.path.join(HERE, '..', '.build-3d'); OUT = os.path.join(HERE, '..', 'cards')
ROOM, DATE = 222, '2026.12.27'
PROOF = json.load(open(os.path.join(HERE, '..', 'notes', 'proof.json')))
CODE = PROOF['unique_answer']
ims = {f'{s}{k}': Image.open(f'{B}/{s}{k}.png').convert('RGBA') for s in 'pa' for k in 'ABCD'}
bb = [im.getchannel('A').getbbox() for im in ims.values()]
BOX = (min(b[0] for b in bb) - 6, min(b[1] for b in bb) - 6, max(b[2] for b in bb) + 6, max(b[3] for b in bb) + 6)
for n, im in ims.items():
    c = im.crop(BOX); k = n[1]; out = Image.new('RGBA', (c.width, c.height + 170), (0, 0, 0, 0)); out.alpha_composite(c, (0, 0))
    if n[0] == 'p': lines = ((TEST[BOARDS[k][0]], WHITE), ('삶은 달걀은 몇 번?', YEL))
    else: lines = ((f'{GOOD[k]}번이 삶은 달걀', MINT), (WHY[BOARDS[k][0]], SOFT))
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

fr = card(ROOM, DATE, 1, 7, '삶은 달걀 찾기', '잘 도는 달걀이 삶은 달걀?')
four(fr, 'q', 440)
cta(fr, '도전 → 4장까지  ·  정답 → 6~7장'); save(fr, 1)

fr = card(ROOM, DATE, 2, 7, '규칙', '접시마다 삶은 달걀은 딱 하나, 나머지는 날달걀')
fr.alpha_composite(panel(960, 330), (60, 290))
text_lines(fr, 100, 318, ['1. 접시마다 달걀을 돌려 본 결과예요', '2. 빨간 화살표 = 돌고 있어요 (여러 개면 빠르게)', '3. 화살표가 없으면 멈춰 있어요',
                          '4. 깨 보지 않고 삶은 달걀을 찾아요', ('A~D 삶은 달걀 번호가 각 자리 숫자', YEL)], 31)
one(fr, 'qA', 540, 880, 600, tag=False)
cta(fr, CTA4); save(fr, 2)

fr = card(ROOM, DATE, 3, 7, '암호 읽는 법', 'A B C D 순서로 삶은 달걀 번호')
for n, k in enumerate('ABCD'):
    cx = 165 + n * 250; put(fr, pill(k, 40, INK, (244, 246, 250, 250), (26, 10)), cx, 470); put(fr, badge('?', 46), cx, 580)
fr.alpha_composite(panel(960, 300), (60, 700))
text_lines(fr, 540, 735, ['예: 1 · 6 · 3 · 2번이 삶은 달걀이라면', ('암호 1632', YEL), '', ('접시마다 실험이 달라요', SOFT)], 36, center=True)
cta(fr, CTA4); save(fr, 3)

fr = card(ROOM, DATE, 4, 7, '네 자리 암호는?', '깨지 않고 삶은 달걀을 찾아요')
four(fr, 'q', 440)
cta(fr, CTA4); save(fr, 4)

fr = card(ROOM, DATE, 5, 7, '힌트', '날달걀 속은 액체예요', CORAL)
fr.alpha_composite(panel(960, 270), (60, 300))
text_lines(fr, 100, 330, [('껍데기를 멈춰도 속 액체는 계속 돌아요', WHITE), '돌리기 시작할 땐 속이 출렁여 힘이 새요', '삶은 달걀은 통째로 한 덩어리',
                          ('다시 도는 달걀 = 삶은 달걀? 함정', YEL)], 33)
one(fr, 'qD', 540, 880, 600, tag=False)
cta(fr, '다음 장부터 정답 · 먼저 멈춰서 풀어보세요', CORAL); save(fr, 5)

fr = card(ROOM, DATE, 6, 7, f'정답 공개 · {CODE}', '민트 고리 = 삶은 달걀')
four(fr, 'r', 440, vals=list(CODE))
cta(fr, '맞혔다면 댓글로 인증해 주세요'); save(fr, 6)

fr = card(ROOM, DATE, 7, 7, '탈출 성공', '삶은 달걀은 한 덩어리로 돌아요')
one(fr, 'rA', 285, 560, 470, tag=False); one(fr, 'rC', 795, 560, 470, tag=False)
fr.alpha_composite(panel(960, 280), (60, 860))
text_lines(fr, 100, 885, ['A·D 멈췄다 떼면 날달걀만 다시 돌아요 → 2, 0', 'B 5초 뒤에도 빠르게 도는 건 삶은 달걀 → 8', 'C 세게 돌리면 삶은 달걀은 일어서요 → 6'], 30)
put(fr, text_layer(' '.join(CODE), 90, MINT, glow=MINT), 540, 1100)
cta(fr, '맞혔다면 좋아요 · 다음 방은 팔로우!'); save(fr, 7)
print('cards ok')
