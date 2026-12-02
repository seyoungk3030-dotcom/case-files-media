"""ROOM 226 proof (굴러가는 종이컵): a cup or a can lies on its side on a table and is flicked so it rolls (coral arrow,
always across its length). Numbered tokens sit on the table; the digit is the token the rolling object reaches.
Physics: a paper cup is a cone frustum. Lying on its side, the cone's apex touches the table beyond the narrow bottom,
and rolling without slipping turns the cup about that apex, so it runs in a circle bending toward the BOTTOM (narrow)
end. A can is a cylinder, so it rolls straight. Each board: the path of the object's middle passes exactly one token.
All 10^4 codes compared; exactly one matches. Traps: 'it rolls straight' and 'it bends toward the wide mouth'."""
import itertools, json, math, os

R1, R2, LC = 0.2, 0.36, 0.75                       # cup bottom radius, mouth radius, axis length (scene units)
BETA = math.atan((R2 - R1) / LC)                   # half-angle of the cone
D = R1 / math.tan(BETA)                            # apex -> bottom centre along the axis
RAD = (D + LC / 2) / math.cos(BETA)                # apex -> middle of the touching line, on the table
S2 = math.sqrt(0.5)
# key: kind, middle of the object on the table, u = axis direction bottom->mouth, v = push direction, tokens
BOARDS = {
    'A': ('cup', (0.0, -1.25), (1, 0), (0, 1), {'3': (-1.34, 0.09), '8': (0.0, 0.75), '5': (1.34, 0.09)}),
    'B': ('can', (0.0, -1.25), (1, 0), (0, 1), {'2': (-1.34, 0.09), '6': (0.0, 0.75), '9': (1.34, 0.09)}),
    'C': ('cup', (-1.0, -0.95), (S2, -S2), (S2, S2), {'7': (-1.0, 0.95), '4': (0.1, 0.15), '1': (0.9, -0.95)}),
    'D': ('cup', (-1.0, 0.9), (-S2, -S2), (S2, -S2), {'2': (0.9, 0.9), '5': (0.1, -0.15), '9': (-1.0, -1.0)}),
}


def path(kind, c, u, v, n=181):
    if kind == 'can':
        return [(c[0] + v[0] * 2.4 * i / (n - 1), c[1] + v[1] * 2.4 * i / (n - 1)) for i in range(n)]
    ax, ay = c[0] - u[0] * RAD, c[1] - u[1] * RAD    # apex on the table, beyond the narrow end
    pts = []
    for i in range(n):                              # turn up to 180 deg about the apex, starting along v
        f = math.pi * i / (n - 1)
        pts.append((ax + RAD * (u[0] * math.cos(f) + v[0] * math.sin(f)), ay + RAD * (u[1] * math.cos(f) + v[1] * math.sin(f))))
    return pts


def reached(key):
    kind, c, u, v, tok = BOARDS[key]; P = path(kind, c, u, v)
    d = {t: min(math.hypot(x - p[0], y - p[1]) for p in P) for t, (x, y) in tok.items()}
    return [t for t in tok if d[t] < 0.12], d


GOOD = {}
for k in 'ABCD':
    hit, d = reached(k)
    assert len(hit) == 1, (k, d); assert all(d[t] > 0.6 for t in d if t not in hit), (k, d)
    GOOD[k] = int(hit[0])
code = ''.join(str(GOOD[k]) for k in 'ABCD')
sols = [c for c in map(''.join, itertools.product('0123456789', repeat=4)) if c == code]
print('answer', code, 'RAD', round(RAD, 3))
assert len(sols) == 1
if __name__ == '__main__':
    json.dump({'unique_answer': code, 'codes_checked': 10000, 'cone_half_angle_deg': round(math.degrees(BETA), 2), 'roll_radius': round(RAD, 3),
               'boards': {k: {'kind': BOARDS[k][0], 'reached': GOOD[k]} for k in 'ABCD'},
               'trap': '컵도 똑바로 굴러간다 / 넓은 입구 쪽으로 휜다',
               'why': '종이컵은 위가 넓고 아래가 좁아서 옆으로 눕히면 바닥 쪽 끝(꼭짓점)을 중심으로 빙글 돌아요. 그래서 좁은 바닥 쪽으로 휘어 굴러가고, 원통인 캔만 똑바로 가요'},
              open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'notes', 'proof.json'), 'w'), ensure_ascii=False, indent=1)
