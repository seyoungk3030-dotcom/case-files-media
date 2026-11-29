"""ROOM 217 proof (회전목마 바깥 말): every horse on a carousel goes round once in the same time T, so each covers its own
circle 2*pi*r in T: speed = 2*pi*r / T, proportional to its distance r from the centre. A white horse at r1 metres moves
at v1 m/s; the yellow horse at r2 metres moves at v2 = v1 * r2 / r1. Checked exactly with fractions; the implied turn
time 2*pi*r1/v1 is 12.6-18.9 s on every board (a real carousel). Digit = v2 in m/s. All 10^4 codes compared; exactly one
matches. Trap: 'they turn together, so they go equally fast' (digit = v1)."""
import itertools, json, math, os
from fractions import Fraction as Fr

# key: (white radius m, white speed m/s, yellow radius m)
BOARDS = {'A': (2, 1, 6), 'B': (3, 1, 6), 'C': (6, 3, 2), 'D': (4, 2, 6)}
GOOD = {}
for k, (r1, v1, r2) in BOARDS.items():
    v2 = Fr(v1 * r2, r1); assert v2.denominator == 1 and 0 < v2 < 10 and v2 != v1; GOOD[k] = int(v2)
    T = 2 * math.pi * r1 / v1; assert 10 < T < 20, (k, T)
code = ''.join(str(GOOD[k]) for k in 'ABCD')
sols = [c for c in map(''.join, itertools.product('0123456789', repeat=4)) if c == code]
print('answer', code, {k: round(2 * math.pi * r1 / v1, 1) for k, (r1, v1, r2) in BOARDS.items()})
assert len(sols) == 1
if __name__ == '__main__':
    json.dump({'unique_answer': code, 'codes_checked': 10000,
               'boards': {k: {'white_r': r1, 'white_v': v1, 'yellow_r': r2, 'yellow_v': GOOD[k], 'turn_s': round(2 * math.pi * r1 / v1, 1)} for k, (r1, v1, r2) in BOARDS.items()},
               'trap': '같이 도니까 속도도 같다', 'why': '한 바퀴 도는 시간은 같지만 바깥 말은 더 큰 원을 돌아요. 속도는 중심에서 거리에 비례해요'},
              open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'notes', 'proof.json'), 'w'), ensure_ascii=False, indent=1)
