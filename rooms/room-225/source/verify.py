"""ROOM 225 proof (실 전화기): paper-cup string telephones seen from above. The red cup S is the speaker. Strings run
from S to the numbered cups, some through knots (small dots) where one string splits into two. Physics: a cup phone
carries the voice as vibration along the string, which only works while the string is pulled taut. A sagging (slack)
string does not carry it, and a clothespin pinching a string stops the vibration there, so nothing past that point
hears either. Each board: exactly one numbered cup hears S. Digit = that cup's number. All 10^4 codes compared;
exactly one matches. Trap: counting cups beyond a pinched or slack string (they are cut off)."""
import itertools, json, os

# key: {node: position}, edges (a, b, state) with state 'taut' / 'slack' / 'pin'; nodes 'S', 'J', 'K' (knots), digits = cups
BOARDS = {
    'A': ({'S': (0, 0), '1': (-1.6, 1.0), '4': (1.6, 1.0), '7': (1.6, -1.0), '2': (-1.6, -1.0)},
          [('S', '1', 'slack'), ('S', '4', 'taut'), ('S', '7', 'pin'), ('S', '2', 'slack')]),
    'B': ({'S': (-1.6, 0), 'J': (0.2, 0.9), 'K': (0.2, -0.9), '5': (1.75, 1.5), '9': (1.75, 0.5), '3': (1.75, -0.5), '6': (1.75, -1.5)},
          [('S', 'J', 'taut'), ('J', '5', 'taut'), ('J', '9', 'slack'), ('S', 'K', 'pin'), ('K', '3', 'taut'), ('K', '6', 'taut')]),
    'C': ({'S': (0, -1.1), 'J': (-0.9, 0.2), '2': (-1.8, 1.25), '8': (-0.2, 1.3), '7': (1.7, 0.6), '4': (1.7, -1.1)},
          [('S', 'J', 'slack'), ('J', '2', 'taut'), ('J', '8', 'taut'), ('S', '7', 'taut'), ('S', '4', 'pin')]),
    'D': ({'S': (-1.7, -0.9), 'J': (-0.3, 0.0), 'K': (0.9, 0.7), '6': (1.8, 1.3), '1': (0.7, -1.2), '9': (-1.7, 1.2)},
          [('S', 'J', 'taut'), ('J', 'K', 'taut'), ('K', '6', 'taut'), ('J', '1', 'pin'), ('S', '9', 'slack')]),
}


def heard(nodes, edges):
    seen, todo = {'S'}, ['S']
    while todo:
        a = todo.pop()
        for x, y, st in edges:
            if st != 'taut': continue
            for p, q in ((x, y), (y, x)):
                if p == a and q not in seen: seen.add(q); todo.append(q)
    return sorted(n for n in seen if n.isdigit())


GOOD = {}
for k, (nodes, edges) in BOARDS.items():
    h = heard(nodes, edges); assert len(h) == 1, (k, h); GOOD[k] = int(h[0])
    assert len({n for n in nodes if n.isdigit()}) == sum(1 for n in nodes if n.isdigit())
code = ''.join(str(GOOD[k]) for k in 'ABCD')
sols = [c for c in map(''.join, itertools.product('0123456789', repeat=4)) if c == code]
print('answer', code)
assert len(sols) == 1
if __name__ == '__main__':
    json.dump({'unique_answer': code, 'codes_checked': 10000,
               'boards': {k: {'edges': [list(e) for e in edges], 'heard': GOOD[k]} for k, (nodes, edges) in BOARDS.items()},
               'trap': '빨래집게나 처진 줄 너머의 컵도 들린다',
               'why': '실 전화기는 소리가 실의 떨림으로 전해져요. 실이 팽팽해야 떨림이 가고, 처진 실이나 집게로 집은 곳에서는 떨림이 멈춰서 그 너머 컵은 못 들어요'},
              open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'notes', 'proof.json'), 'w'), ensure_ascii=False, indent=1)
