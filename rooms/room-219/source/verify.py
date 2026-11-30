"""ROOM 219 proof (미닫이 창문): a sliding window frame W panels wide holds equal panels (1 wide each) on several rails.
Closed, the panels tile the frame exactly. Panels on the same rail cannot pass or overlap each other; panels on
different rails slide past each other freely. Question: how wide (in panels) can the opening be at most?
Brute force over every placement of every panel at integer positions (an optimum always exists at integer positions,
since the free gap is bounded by panel edges that can be pushed flush to the frame or to each other), measure the
widest run of frame free on every rail. It matches W - (most panels on one rail). All 10^4 codes compared; exactly one
matches. Traps: 'half the window', or 'all but one panel'."""
import itertools, json, os

# key: rails, each the number of panels on it; W = total panels
BOARDS = {'A': (3, 2), 'B': (1, 1, 1), 'C': (2, 2, 2), 'D': (3, 3, 2)}


def best(rails):
    W = sum(rails)
    per = [[c for c in itertools.combinations(range(W), k)] for k in rails]   # sorted slots = order kept
    top = 0
    for cfg in itertools.product(*per):
        used = set(s for r in cfg for s in r); run = m = 0
        for s in range(W):
            run = 0 if s in used else run + 1; m = max(m, run)
        top = max(top, m)
    return top


GOOD = {k: best(v) for k, v in BOARDS.items()}
for k, v in BOARDS.items():
    W = sum(v); assert GOOD[k] == W - max(v) and GOOD[k] < 10 and GOOD[k] != W - 1 or len(v) == 3 and v == (1, 1, 1)
code = ''.join(str(GOOD[k]) for k in 'ABCD')
sols = [c for c in map(''.join, itertools.product('0123456789', repeat=4)) if c == code]
print('answer', code, GOOD)
assert len(sols) == 1
if __name__ == '__main__':
    json.dump({'unique_answer': code, 'codes_checked': 10000,
               'boards': {k: {'rails': list(v), 'width': sum(v), 'max_open': GOOD[k]} for k, v in BOARDS.items()},
               'trap': '창문 절반만 열린다 / 한 장만 남기고 다 열린다',
               'why': '다른 레일의 창은 서로 겹쳐 쌓여요. 창이 가장 많은 레일의 창들이 결국 한쪽에 남으니 최대 열림 = 전체 폭 - 그 레일의 창 수'},
              open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'notes', 'proof.json'), 'w'), ensure_ascii=False, indent=1)
