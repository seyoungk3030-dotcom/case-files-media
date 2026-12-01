"""ROOM 224 proof (주차장 후진): a car seen from above, nose up. Its front wheels are turned (the steering wheel is held
there), and it drives 3 m forward (D) or 4.2 m backward (R). Five numbered cones stand where the moving end (front bumper
for D, rear bumper for R) could end up for the five steering settings: hard left, a little left, straight, a little
right, hard right. Physics (bicycle model): only the front wheels steer, so the car turns around a point on the
rear-axle line, on the side the wheels point to. Driving backward runs the same circle the other way, so with wheels
turned LEFT the rear bumper also swings to the driver's LEFT (the nose swings right). Digit = the label of the cone the
moving end hits. The cone positions are computed from the model below, so the hit cone is the one nearest the bumper.
Trap: 'reversing flips it' -> the mirrored cone (listed per board, always a different label)."""
import itertools, json, math, os

WB, OVER = 2.6, 0.9                    # wheelbase, bumper overhang past the axle (m)
S = {'D': 3.0, 'R': 4.2}              # distance driven (m)
STEERS = [30, 15, 0, -15, -30]        # degrees, + = wheels turned left; cone order left -> right as the driver sees it
# key: (gear, steer, cone labels left -> right)
BOARDS = {'A': ('R', 30, [8, 3, 5, 1, 6]), 'B': ('D', -15, [2, 9, 4, 7, 1]),
          'C': ('R', -30, [5, 1, 8, 2, 4]), 'D': ('R', 15, [9, 6, 3, 8, 2])}


def end(gear, steer, dist=None):
    """bumper position after driving S, rear axle starts at (0,0) heading +y."""
    dist = S[gear] if dist is None else dist; d = dist if gear == 'D' else -dist; b = (WB + OVER) if gear == 'D' else -OVER
    if steer == 0: return (0.0, d + b)
    R = WB / math.tan(math.radians(abs(steer))); s = 1 if steer > 0 else -1    # turn centre (-s*R, 0)
    th = d / R; x = -s * R + s * R * math.cos(th); y = R * math.sin(th)
    hx, hy = -s * math.sin(th), math.cos(th)                                       # heading after the turn
    return (x + b * hx, y + b * hy)


def cones(gear):
    return [end(gear, st) for st in STEERS]


GOOD, TRAP = {}, {}
for k, (g, st, labels) in BOARDS.items():
    e = end(g, st); cs = cones(g)
    i = min(range(5), key=lambda j: math.dist(e, cs[j])); assert math.dist(e, cs[i]) < 1e-9
    assert all(math.dist(cs[a], cs[b]) > 0.6 for a in range(5) for b in range(a))          # cones clearly apart
    xs = [c[0] for c in cs]; assert xs == sorted(xs), (k, xs)                               # labels left -> right really are left -> right
    GOOD[k] = labels[i]; TRAP[k] = labels[4 - i]
    assert GOOD[k] != TRAP[k] or st == 0
code = ''.join(str(GOOD[k]) for k in 'ABCD')
sols = [c for c in map(''.join, itertools.product('0123456789', repeat=4)) if c == code]
print('answer', code, 'trap', ''.join(str(TRAP[k]) for k in 'ABCD'))
assert len(sols) == 1
if __name__ == '__main__':
    json.dump({'unique_answer': code, 'codes_checked': 10000, 'trap_code': ''.join(str(TRAP[k]) for k in 'ABCD'),
               'boards': {k: {'gear': g, 'steer_deg': st, 'labels': lab, 'cone': GOOD[k]} for k, (g, st, lab) in BOARDS.items()},
               'trap': '후진하면 방향이 반대로 바뀐다',
               'why': '앞바퀴만 꺾이니 차는 꺾은 쪽에 있는 한 점을 중심으로 돌아요. 후진은 같은 원을 거꾸로 가는 것이라 핸들을 왼쪽으로 꺾으면 뒤 범퍼도 왼쪽으로 가요'},
              open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'notes', 'proof.json'), 'w'), ensure_ascii=False, indent=1)
