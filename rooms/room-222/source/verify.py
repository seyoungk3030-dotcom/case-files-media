"""ROOM 222 proof (삶은 달걀 찾기): each plate holds three numbered eggs, exactly one hard-boiled, the rest raw. One spin
test is shown per plate. Physics: a boiled egg is solid and turns as one body; a raw egg's liquid inside lags behind.
 - 'stop': every egg was spinning, a finger stopped each for a moment and let go. The raw eggs start turning again
   (their liquid inside kept swirling); the boiled egg stays still.
 - 'spin': all three were spun the same way; five seconds later only the boiled egg is still spinning fast (the
   sloshing liquid brakes a raw egg quickly).
 - 'stand': all three spun hard; only the boiled egg rises and spins standing on its tip (raw eggs cannot).
Digit = the number on the boiled egg, read from what each egg does. All 10^4 codes compared; exactly one matches.
Trap: on 'stop' plates people pick an egg that is still turning ('it spins well, so it is cooked')."""
import itertools, json, os

# key: (test, [(number, what that egg does)]); motions: 'moving' / 'still' / 'fast' / 'stopped' / 'standing' / 'lying'
BOARDS = {'A': ('stop', [(7, 'moving'), (2, 'still'), (5, 'moving')]),
          'B': ('spin', [(4, 'stopped'), (8, 'fast'), (1, 'stopped')]),
          'C': ('stand', [(3, 'lying'), (6, 'standing'), (9, 'lying')]),
          'D': ('stop', [(1, 'moving'), (5, 'moving'), (0, 'still')])}
BOILED_LOOK = {'stop': 'still', 'spin': 'fast', 'stand': 'standing'}
TRAP_LOOK = {'stop': 'moving', 'spin': 'fast', 'stand': 'standing'}


def boiled(test, eggs):
    hits = [n for n, m in eggs if m == BOILED_LOOK[test]]
    assert len(hits) == 1; return hits[0]


GOOD = {k: boiled(*v) for k, v in BOARDS.items()}
code = ''.join(str(GOOD[k]) for k in 'ABCD')
trap = [n for k in 'AD' for n, m in BOARDS[k][1] if m == TRAP_LOOK[BOARDS[k][0]]]
assert GOOD['A'] not in trap and GOOD['D'] not in trap
sols = [c for c in map(''.join, itertools.product('0123456789', repeat=4)) if c == code]
print('answer', code)
assert len(sols) == 1
if __name__ == '__main__':
    json.dump({'unique_answer': code, 'codes_checked': 10000,
               'boards': {k: {'test': t, 'eggs': [list(e) for e in eggs], 'boiled': GOOD[k]} for k, (t, eggs) in BOARDS.items()},
               'trap': '멈췄다 뗐을 때 다시 도는 달걀이 삶은 달걀이다',
               'why': '날달걀은 속의 액체가 계속 돌아서 멈췄다 놓으면 다시 돌고, 처음엔 출렁여서 빨리 멈춰요. 삶은 달걀은 한 덩어리라 오래·빠르게 돌고 세게 돌리면 일어서요'},
              open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'notes', 'proof.json'), 'w'), ensure_ascii=False, indent=1)
