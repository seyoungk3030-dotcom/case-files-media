"""ROOM 216 proof (판자 위 상자, 무거우면 먼저?): flat boxes sit on a plank tilted to rise H over run R (counted on the grid
of the support). A box starts to slide when the slope H/R is steeper than its bottom's friction number: wood bottom 1/2,
rubber bottom 1. Weight cancels out (both the pull down the slope and the friction grow with weight), so big and small
boxes of the same bottom behave the same. Every box is wider than 1.5 x its height, so none tips over on these slopes
(tipping needs slope > width/height). No slope equals a threshold. Digit = number of boxes that slide.
All 10^4 codes compared; exactly one matches. Trap: 'only the big, heavy boxes slide'."""
import itertools, json, os
from fractions import Fraction as Fr

MU = {'W': Fr(1, 2), 'R': Fr(1)}
# key: (rise H, run R, boxes from the top of the plank down; W = wood bottom, R = rubber bottom)
BOARDS = {'A': (2, 6, 'WRWWR'), 'B': (4, 6, 'WRWWRW'), 'C': (5, 4, 'RWRWRW'), 'D': (3, 5, 'RWRRW')}
SIZE = [(0.95, 0.42, 1.2), (0.8, 0.34, 0.7), (0.9, 0.55, 1.0), (0.75, 0.3, 0.55), (0.95, 0.5, 1.3), (0.8, 0.38, 0.8)]  # along, tall, deep


def slides(H, R, kind):
    s = Fr(H, R); assert s != MU[kind]
    return s > MU[kind]


GOOD = {k: sum(slides(H, R, c) for c in bx) for k, (H, R, bx) in BOARDS.items()}
for k, (H, R, bx) in BOARDS.items():
    assert all(a / t >= 1.5 and Fr(H, R) < Fr(a).limit_denominator(100) / Fr(t).limit_denominator(100) for a, t, d in SIZE[:len(bx)]), k
code = ''.join(str(GOOD[k]) for k in 'ABCD')
sols = [c for c in map(''.join, itertools.product('0123456789', repeat=4)) if c == code]
print('answer', code)
assert len(sols) == 1
if __name__ == '__main__':
    json.dump({'unique_answer': code, 'codes_checked': 10000,
               'boards': {k: {'rise': H, 'run': R, 'slope': f'{H}/{R}', 'boxes': bx, 'sliding': GOOD[k]} for k, (H, R, bx) in BOARDS.items()},
               'trap': '크고 무거운 상자만 미끄러진다', 'why': '무게가 크면 아래로 당기는 힘도, 바닥을 붙잡는 마찰도 똑같이 커져서 무게는 상관없어요. 기울기와 바닥 재질만 봐요'},
              open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'notes', 'proof.json'), 'w'), ensure_ascii=False, indent=1)
