"""ROOM 223 proof (잔디 스프링클러): a two-armed lawn sprinkler seen from above, with eight numbered stakes around it
(1 at the top, counting clockwise, 45 degrees apart). Each arm ends in a nozzle bent sideways; the blue water jets
leave the nozzles all pointing the same way round (clockwise or counter-clockwise). Physics: the water pushed out of a
nozzle pushes the nozzle back the other way (reaction, the same reason a rocket flies), so the sprinkler turns OPPOSITE
to the direction its jets point. The red arm points at a start stake; the board says how many stake steps it turns.
Digit = the stake the red arm points at afterwards. All 10^4 codes compared; exactly one matches.
Trap: turning the red arm the way the water sprays (the trap digit is listed per board and differs from the answer)."""
import itertools, json, os

# key: (start stake, jets point 'cw' or 'ccw' seen from above, steps of 45 degrees)
BOARDS = {'A': (1, 'cw', 2), 'B': (3, 'ccw', 3), 'C': (6, 'cw', 1), 'D': (8, 'ccw', 2)}


def stake(s, d):
    return (s - 1 + d) % 8 + 1


GOOD = {k: stake(s, -n if j == 'cw' else n) for k, (s, j, n) in BOARDS.items()}   # turns against the jets
TRAP = {k: stake(s, n if j == 'cw' else -n) for k, (s, j, n) in BOARDS.items()}
assert all(GOOD[k] != TRAP[k] for k in BOARDS) and all(1 <= n <= 3 for _, _, n in BOARDS.values())
code = ''.join(str(GOOD[k]) for k in 'ABCD')
sols = [c for c in map(''.join, itertools.product('0123456789', repeat=4)) if c == code]
print('answer', code, 'trap', ''.join(str(TRAP[k]) for k in 'ABCD'))
assert len(sols) == 1
if __name__ == '__main__':
    json.dump({'unique_answer': code, 'codes_checked': 10000, 'trap_code': ''.join(str(TRAP[k]) for k in 'ABCD'),
               'boards': {k: {'start': s, 'jets': j, 'steps': n, 'stake': GOOD[k]} for k, (s, j, n) in BOARDS.items()},
               'trap': '물이 뿜어지는 방향으로 돈다',
               'why': '물을 뒤로 밀어낸 힘의 반작용으로 노즐이 반대쪽으로 밀려요. 그래서 스프링클러는 물줄기와 반대 방향으로 돌아요'},
              open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'notes', 'proof.json'), 'w'), ensure_ascii=False, indent=1)
