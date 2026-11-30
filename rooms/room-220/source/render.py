"""ROOM 220 cards (멀티탭 자리) in the 3D style (kit/style3d.py), from the power-strip sprites made by scene3d.py, with
each board's socket and plug counts written under it. All sprites are cropped to one shared box (q*/r*.png, with faint corner
pixels) so the boards keep their scale, also in the reel."""
import json, os, sys
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../kit')); sys.path.insert(0, HERE)
from style3d import *
from verify import BOARDS, GOOD, NOOVER
B = os.path.join(HERE, '..', '.build-3d'); OUT = os.path.join(HERE, '..', 'cards')
ROOM, DATE = 220, '2026.12.27'
PROOF = json.load(open(os.path.join(HERE, '..', 'notes', 'proof.json')))
CODE = PROOF['unique_answer']
NM = {'t': '노랑', 'w': '파랑', 's': '빨강'}
bagtxt = lambda k: ' · '.join(f'{NM[t]} {BOARDS[k][1].count(t)}' for t in 'tws' if t in BOARDS[k][1])
ims = {f'{s}{k}': Image.open(f'{B}/{s}{k}.png').convert('RGBA') for s in 'pa' for k in 'ABCD'}
bb = [im.getchannel('A').getbbox() for im in ims.values()]
BOX = (min(b[0] for b in bb) - 6, min(b[1] for b in bb) - 6, max(b[2] for b in bb) + 6, max(b[3] for b in bb) + 6)
for n, im in ims.items():
    c = im.crop(BOX); k = n[1]; out = Image.new('RGBA', (c.width, c.height + 170), (0, 0, 0, 0)); out.alpha_composite(c, (0, 0))
    if n[0] == 'p': lines = ((f'구멍 {BOARDS[k][0]} · {bagtxt(k)}', WHITE), ('최대 몇 개 꽂힐까?', YEL))
    else: lines = ((f'{GOOD[k]}개 꽂힘', MINT), (f'끝을 안 쓰면 {NOOVER[k]}개', SOFT))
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

fr = card(ROOM, DATE, 1, 7, '멀티탭 자리', '구멍 수만큼 꽂힐까?')
four(fr, 'q', 440)
cta(fr, '도전 → 4장까지  ·  정답 → 6~7장'); save(fr, 1)

fr = card(ROOM, DATE, 2, 7, '규칙', '보드의 플러그를 최대한 많이 꽂아요')
fr.alpha_composite(panel(960, 330), (60, 290))
text_lines(fr, 100, 318, ['1. 빨강 플러그는 제 구멍만 차지해요', '2. 파랑 충전기는 옆 구멍 하나도 가려요 (왼쪽·오른쪽 선택)',
                          '3. 노랑 어댑터는 양옆 구멍을 다 가려요', '4. 몸통끼리 겹치면 안 돼요 · 멀티탭 양 끝 밖은 빈 공간', ('A~D 최대 개수가 각 자리 숫자', YEL)], 31)
one(fr, 'qD', 540, 880, 600, tag=False)
cta(fr, CTA4); save(fr, 2)

fr = card(ROOM, DATE, 3, 7, '암호 읽는 법', 'A B C D 순서로 꽂히는 개수')
for n, k in enumerate('ABCD'):
    cx = 165 + n * 250; put(fr, pill(k, 40, INK, (244, 246, 250, 250), (26, 10)), cx, 470); put(fr, badge('?', 46), cx, 580)
fr.alpha_composite(panel(960, 300), (60, 700))
text_lines(fr, 540, 735, ['예: 1 · 6 · 3 · 2개 꽂힌다면', ('암호 1632', YEL), '', ('구멍 수와 플러그 수는 함정일 수 있어요', SOFT)], 36, center=True)
cta(fr, CTA4); save(fr, 3)

fr = card(ROOM, DATE, 4, 7, '네 자리 암호는?', '한 번에 최대 몇 개 꽂을 수 있을까?')
four(fr, 'q', 440)
cta(fr, CTA4); save(fr, 4)

fr = card(ROOM, DATE, 5, 7, '힌트', '멀티탭 끝이 명당이에요', CORAL)
fr.alpha_composite(panel(960, 270), (60, 300))
text_lines(fr, 100, 330, [('끝 구멍에 큰 플러그를 꽂고 몸통을 밖으로', WHITE), '그러면 가려지는 구멍이 하나 줄어요', '작은 플러그는 남는 틈에 쏙',
                          ('구멍 수 = 꽂히는 수? 함정', YEL)], 33)
one(fr, 'qC', 540, 880, 600, tag=False)
cta(fr, '다음 장부터 정답 · 먼저 멈춰서 풀어보세요', CORAL); save(fr, 5)

fr = card(ROOM, DATE, 6, 7, f'정답 공개 · {CODE}', '민트 = 멀티탭 밖으로 내민 몸통')
four(fr, 'r', 440, vals=list(CODE))
cta(fr, '맞혔다면 댓글로 인증해 주세요'); save(fr, 6)

fr = card(ROOM, DATE, 7, 7, '탈출 성공', '양 끝 바깥 공간까지 쓰면 하나씩 더')
one(fr, 'rB', 285, 560, 470, tag=False); one(fr, 'rD', 795, 560, 470, tag=False)
fr.alpha_composite(panel(960, 280), (60, 860))
text_lines(fr, 100, 885, ['A 파랑 3개 중 2개 · B 파랑 3 + 빨강 2 = 5', 'C 노랑 3개 (양 끝 + 가운데) · D 4개', '끝을 안 쓰면 1 · 4 · 2 · 3개뿐이에요'], 30)
put(fr, text_layer(' '.join(CODE), 90, MINT, glow=MINT), 540, 1100)
cta(fr, '맞혔다면 좋아요 · 다음 방은 팔로우!'); save(fr, 7)
print('cards ok')
