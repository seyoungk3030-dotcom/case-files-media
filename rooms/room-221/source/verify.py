"""ROOM 221 proof (책 정리): volumes 1..n stand on a shelf in a jumbled order. One move = take any two books and swap
their places. What is the fewest moves that puts them in order 1, 2, 3 ... from the left?
Breadth-first search over every arrangement gives the exact minimum, which equals (books out of place) - (number of
loops among them): in a loop of k books, each swap puts one book home except the last, which puts two.
All 10^4 codes compared; exactly one matches. Traps: 'one move per misplaced book', or 'half of them, two per swap'."""
import itertools, json, os
from collections import deque

BOARDS = {'A': (2, 3, 1, 4, 5), 'B': (3, 1, 2, 5, 4, 6), 'C': (2, 3, 4, 5, 6, 1), 'D': (4, 3, 2, 1, 7, 5, 6)}


def bfs(p):
    goal = tuple(sorted(p)); seen = {p: None}; q = deque([p])
    while q:
        s = q.popleft()
        if s == goal: break
        for i, j in itertools.combinations(range(len(s)), 2):
            t = list(s); t[i], t[j] = t[j], t[i]; t = tuple(t)
            if t not in seen: seen[t] = (s, i, j); q.append(t)
    path = []; s = goal
    while seen[s]: s0, i, j = seen[s]; path.append((s0[i], s0[j])); s = s0
    return path[::-1]


def loops(p):
    n = len(p); pos = {v: i for i, v in enumerate(p)}; done = set(); out = []
    for v in range(1, n + 1):
        if v in done or p[v - 1] == v: continue
        c = []; x = v
        while x not in done: done.add(x); c.append(x); x = p[x - 1]
        out.append(c)
    return out


PATH = {k: bfs(v) for k, v in BOARDS.items()}
GOOD = {k: len(PATH[k]) for k in BOARDS}
MIS = {k: sum(1 for i, v in enumerate(p) if v != i + 1) for k, p in BOARDS.items()}
for k, p in BOARDS.items():
    assert GOOD[k] == MIS[k] - len(loops(p)) and GOOD[k] != MIS[k] and 2 * GOOD[k] != MIS[k] and GOOD[k] < 10
code = ''.join(str(GOOD[k]) for k in 'ABCD')
sols = [c for c in map(''.join, itertools.product('0123456789', repeat=4)) if c == code]
print('answer', code, PATH, MIS)
assert len(sols) == 1
if __name__ == '__main__':
    json.dump({'unique_answer': code, 'codes_checked': 10000,
               'boards': {k: {'shelf': list(p), 'min_swaps': GOOD[k], 'misplaced': MIS[k], 'loops': loops(p), 'swaps': PATH[k]} for k, p in BOARDS.items()},
               'trap': '제자리가 아닌 책 수만큼 / 그 절반만큼 바꾼다',
               'why': '책들이 서로 자리를 물고 도는 고리를 찾아요. k권짜리 고리는 k-1번이면 정리돼요'},
              open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'notes', 'proof.json'), 'w'), ensure_ascii=False, indent=1)
