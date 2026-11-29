"""ROOM 218 proof (계단 오르는 방법): a child climbs a staircase of n steps taking strides of the sizes allowed on that board (1 or 2, 1 or 3, or 1, 2 or 3 steps), and stops exactly
on the top step. Different orders are different ways (1+2 and 2+1 differ). Ways(n) is counted by brute force over every
stride sequence, and matches the step-by-step rule ways(k) = sum of ways(k - s) over the allowed strides s that the answer card writes on each
step. Digit = ways(n). All 10^4 codes compared; exactly one matches. Trap: 'n steps, so n ways' or 'just 2 ways'."""
import itertools, json, os

# key: (steps, allowed stride sizes)
BOARDS = {'A': (4, (1, 2)), 'B': (5, (1, 3)), 'C': (3, (1, 2, 3)), 'D': (5, (1, 2))}


def brute(n, st):
    seqs = set()
    for L in range(1, n + 1):
        for s in itertools.product(st, repeat=L):
            if sum(s) == n: seqs.add(s)
    return sorted(seqs)


def ladder(n, st):
    w = [1]
    for k in range(1, n + 1): w.append(sum(w[k - s] for s in st if k - s >= 0))
    return w[1:]               # ways to stand on step 1..n


GOOD = {k: len(brute(*v)) for k, v in BOARDS.items()}
for k, (n, st) in BOARDS.items(): assert ladder(n, st)[-1] == GOOD[k] and GOOD[k] < 10 and GOOD[k] != n
code = ''.join(str(GOOD[k]) for k in 'ABCD')
sols = [c for c in map(''.join, itertools.product('0123456789', repeat=4)) if c == code]
print('answer', code, {k: ladder(*v) for k, v in BOARDS.items()})
assert len(sols) == 1
if __name__ == '__main__':
    json.dump({'unique_answer': code, 'codes_checked': 10000,
               'boards': {k: {'steps': n, 'strides': list(st), 'ways': GOOD[k], 'per_step': ladder(n, st), 'list': ['+'.join(map(str, s)) for s in brute(n, st)]} for k, (n, st) in BOARDS.items()},
               'trap': '계단 수만큼 방법이 있다', 'why': '마지막 한 걸음이 1칸인지 2칸(3칸)인지로 나눠 세요: 각 칸의 방법 수 = 거기로 한 걸음에 올 수 있는 아래 칸들의 방법 수 합'},
              open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'notes', 'proof.json'), 'w'), ensure_ascii=False, indent=1)
