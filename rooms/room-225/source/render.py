"""ROOM 225 cards (실 전화기) in the 3D style (kit/style3d.py), from the cup-phone sprites made by scene3d.py, with
each plate's spin test written under it. All sprites are cropped to one shared box (q*/r*.png, with faint corner
pixels) so the boards keep their scale, also in the reel."""
import json, os, sys
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../kit')); sys.path.insert(0, HERE)
from style3d import *
from verify import BOARDS, GOOD

B = os.path.join(HERE, '..', '.build-3d'); OUT = os.path.join(HERE, '..', 'cards')
ROOM, DATE = 225, '2026.12.30'
PROOF = json.load(open(os.path.join(HERE, '..', 'notes', 'proof.json')))
CODE = PROOF['unique_answer']
ims = {f'{s}{k}': Image.open(f'{B}/{s}{k}.png').convert('RGBA') for s in 'pa' for k in 'ABCD'}
bb = [im.getchannel('A').getbbox() for im in ims.values()]
BOX = (min(b[0] for b in bb) - 6, min(b[1] for b in bb) - 6, max(b[2] for b in bb) + 6, max(b[3] for b in bb) + 6)
for n, im in ims.items():
    c = im.crop(BOX); k = n[1]; out = Image.new('RGBA', (c.width, c.height + 100), (0, 0, 0, 0)); out.alpha_composite(c, (0, 0))
    lines = (('들리는 컵은 몇 번?', WHITE),) if n[0] == 'p' else ((f'{GOOD[k]}번만 들려요', MINT),)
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

fr = card(ROOM, DATE, 1, 7, '실 전화기', 'S가 말하면 들리는 컵은?')
four(fr, 'q', 430)
cta(fr, '도전 → 4장까지  ·  정답 → 6~7장'); save(fr, 1)

fr = card(ROOM, DATE, 2, 7, '규칙', '종이컵 실 전화기, 빨간 컵 S가 말해요')
fr.alpha_composite(panel(960, 330), (60, 290))
text_lines(fr, 100, 318, ['1. 곧은 실 = 팽팽하게 당긴 실', '2. 구불구불한 실 = 느슨하게 처진 실', '3. 주황 집게 = 실을 꽉 집었어요 · 작은 점 = 매듭',
                          '4. 판마다 들리는 컵은 딱 하나', ('A~D 들리는 컵 번호가 각 자리 숫자', YEL)], 31)
one(fr, 'qB', 540, 880, 560, tag=False)
cta(fr, CTA4); save(fr, 2)

fr = card(ROOM, DATE, 3, 7, '암호 읽는 법', 'A B C D 순서로 들리는 컵 번호')
for n, k in enumerate('ABCD'):
    cx = 165 + n * 250; put(fr, pill(k, 40, INK, (244, 246, 250, 250), (26, 10)), cx, 470); put(fr, badge('?', 46), cx, 580)
fr.alpha_composite(panel(960, 300), (60, 700))
text_lines(fr, 540, 735, ['예: 3 · 1 · 8 · 2번 컵이 들린다면', ('암호 3182', YEL), '', ('매듭에서 실이 갈라져요', SOFT)], 36, center=True)
cta(fr, CTA4); save(fr, 3)

fr = card(ROOM, DATE, 4, 7, '네 자리 암호는?', '실이 이어져 있다고 다 들릴까?')
four(fr, 'q', 430)
cta(fr, CTA4); save(fr, 4)

fr = card(ROOM, DATE, 5, 7, '힌트', '소리는 실의 떨림으로 가요', CORAL)
fr.alpha_composite(panel(960, 270), (60, 300))
text_lines(fr, 100, 330, [('실이 팽팽해야 떨림이 전해져요', WHITE), '처진 실은 떨림을 못 전해요', '집게로 집으면 거기서 떨림이 멈춰요',
                          ('집게 너머 컵도 들린다? 함정', YEL)], 33)
one(fr, 'qD', 540, 880, 560, tag=False)
cta(fr, '다음 장부터 정답 · 먼저 멈춰서 풀어보세요', CORAL); save(fr, 5)

fr = card(ROOM, DATE, 6, 7, f'정답 공개 · {CODE}', '민트 실 = 소리가 가는 길')
four(fr, 'r', 430, vals=list(CODE))
cta(fr, '맞혔다면 댓글로 인증해 주세요'); save(fr, 6)

fr = card(ROOM, DATE, 7, 7, '탈출 성공', '팽팽한 실로만 소리가 가요')
one(fr, 'rB', 285, 560, 460, tag=False); one(fr, 'rD', 795, 560, 460, tag=False)
fr.alpha_composite(panel(960, 280), (60, 860))
text_lines(fr, 100, 885, ['A 처진 실·집게를 빼면 4 · B 집게 너머 3, 6은 못 들어요', 'C 처진 줄 뒤 2, 8은 못 들어요 → 7', 'D 매듭 두 개를 지나 6까지 팽팽 → 6'], 30)
put(fr, text_layer(' '.join(CODE), 90, MINT, glow=MINT), 540, 1100)
cta(fr, '맞혔다면 좋아요 · 다음 방은 팔로우!'); save(fr, 7)
print('cards ok')
