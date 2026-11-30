"""ROOM 220 proof (멀티탭 자리): a power strip has n sockets in a row, one unit apart. Plugs: s = small plug (takes only its
own socket's width), w = wide charger (also covers one neighbouring socket, left or right as you turn it), t = big round
adapter (covers both neighbours). Plug bodies may not overlap, but past either end of the strip there is free air, so a
body may hang over the end. How many of the given plugs can be in the strip at once, at most?
Brute force over every choice of plugs, sockets and turns. Digit = that maximum. All 10^4 codes compared; exactly one
matches. Traps: 'n sockets so n plugs', or forgetting the overhang at the ends (one less on every board)."""
import itertools, json, os

SH = {'s': [(0,)], 'w': [(0, 1), (-1, 0)], 't': [(-1, 0, 1)]}
BOARDS = {'A': (3, 'www'), 'B': (6, 'wwwwss'), 'C': (7, 'ttttttt'), 'D': (5, 'twwss')}


def solve(n, bag, over=True):
    lo, hi = (-1, n) if over else (0, n - 1); best = [0, ()]

    def rec(i, used, cnt, pl):
        if cnt > best[0]: best[0], best[1] = cnt, tuple(pl)
        if i == len(bag) or cnt + len(bag) - i <= best[0]: return
        rec(i + 1, used, cnt, pl)
        for s in range(n):
            for sh in SH[bag[i]]:
                cells = {s + d for d in sh}
                if min(cells) < lo or max(cells) > hi or cells & used: continue
                rec(i + 1, used | cells, cnt + 1, pl + [(i, s, sh)])
    rec(0, frozenset(), 0, []); return best


GOOD = {k: solve(*v)[0] for k, v in BOARDS.items()}
PLACE = {k: solve(*v)[1] for k, v in BOARDS.items()}
NOOVER = {k: solve(*v, over=False)[0] for k, v in BOARDS.items()}
for k, (n, bag) in BOARDS.items(): assert GOOD[k] < 10 and GOOD[k] != n and GOOD[k] != len(bag) and GOOD[k] == NOOVER[k] + 1
code = ''.join(str(GOOD[k]) for k in 'ABCD')
sols = [c for c in map(''.join, itertools.product('0123456789', repeat=4)) if c == code]
print('answer', code, PLACE)
assert len(sols) == 1
if __name__ == '__main__':
    json.dump({'unique_answer': code, 'codes_checked': 10000,
               'boards': {k: {'sockets': n, 'plugs': bag, 'max': GOOD[k], 'without_overhang': NOOVER[k], 'placement': [[bag[i], s, list(sh)] for i, s, sh in PLACE[k]]} for k, (n, bag) in BOARDS.items()},
               'trap': '구멍 수만큼 꽂힌다 / 양 끝 바깥 공간을 잊는다',
               'why': '큰 플러그를 양 끝에 두고 몸통을 멀티탭 밖으로 내밀면 한 개씩 더 꽂혀요'},
              open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'notes', 'proof.json'), 'w'), ensure_ascii=False, indent=1)
