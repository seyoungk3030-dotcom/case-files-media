"""ROOM 220 3D sprites: a white power strip with n Korean-style round sockets (0.5 apart) and, behind it on the
table, the plugs to fit: small round plug (coral), wide charger that also covers one neighbour (blue), big round
adapter that covers both neighbours (amber). p*: empty strip, plugs waiting. a*: the best fit plugged in (bodies may
hang past the strip's ends); the used overhang glows mint. Plug counts are written on the cards."""
import os, sys, time
import bpy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../kit')); sys.path.insert(0, HERE)
import b3d
from verify import BOARDS, PLACE
OUT = os.path.join(HERE, '..', '.build-3d'); os.makedirs(OUT, exist_ok=True)
U = 0.5


def glowm(name, c, s):
    m = b3d.mat(name, c, rough=0.4, coat=0); q = m.node_tree.nodes['Principled BSDF']
    q.inputs['Emission Color'].default_value = (*c, 1); q.inputs['Emission Strength'].default_value = s
    return m


def box(m, loc, sc, bev=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.scale = sc
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); o.data.materials.append(m)
    if bev: b3d.bevel(o, bev, 3)
    return o


def cyl(m, loc, r, d, v=48):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=d, location=loc); o = bpy.context.object
    o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o


def plug(kind, M, cx, y, z0, side=1):
    """cx: prong (socket) x. side: which neighbour a wide charger covers (+1 right, -1 left)."""
    if kind == 's': cyl(M['s'], (cx, y, z0 + 0.2), 0.2, 0.4); cyl(M['s'], (cx, y, z0 + 0.43), 0.12, 0.08)
    elif kind == 'w': box(M['w'], (cx + side * U / 2, y, z0 + 0.22), (2 * U - 0.06, 0.44, 0.44), 0.05); box(M['led'], (cx + side * U / 2, y - 0.225, z0 + 0.33), (0.08, 0.01, 0.03))
    else: cyl(M['t'], (cx, y, z0 + 0.16), 1.5 * U - 0.03, 0.32, 64); cyl(M['t2'], (cx, y, z0 + 0.33), 0.22, 0.04)


def scene(key, after):
    n, bag = BOARDS[key]; L = n * U; X0 = -L / 2 + U / 2
    M = {'s': b3d.mat('s', (0.95, 0.38, 0.32), rough=0.35, coat=0.4), 'w': b3d.mat('w', (0.16, 0.42, 0.92), rough=0.35, coat=0.4),
         't': b3d.mat('t', (0.98, 0.66, 0.12), rough=0.35, coat=0.4), 't2': b3d.mat('t2', (0.85, 0.5, 0.05), rough=0.4, coat=0.2),
         'led': glowm('led', (0.4, 1.0, 0.6), 3.0)}
    white = b3d.mat('strip', (0.95, 0.95, 0.96), rough=0.3, coat=0.5); hole = b3d.mat('hole', (0.12, 0.13, 0.16), rough=0.6, coat=0)
    table = b3d.mat('table', (0.55, 0.42, 0.32), rough=0.6, coat=0.1); mint = glowm('mint', (0.2, 0.95, 0.65), 1.2)
    box(white, (0, 0, 0.12), (L + 0.12, 0.62, 0.24), 0.06)
    cyl(white, (-L / 2 - 0.35, 0.25, 0.04), 0.04, 0.7).rotation_euler = (1.5708, 0, 1.0)                       # cable
    used = set()
    if after:
        for i, s, sh in PLACE[key]:
            used.add(i); cx = X0 + s * U
            side = 1 if bag[i] != 'w' else (1 if sh == (0, 1) else -1)
            plug(bag[i], M, cx, 0, 0.24, side)
            lo, hi = s + min(sh), s + max(sh)
            if lo < 0: box(mint, (X0 - U * 0.75, 0, 0.005), (U * 0.5, 0.6, 0.02))
            if hi > n - 1: box(mint, (X0 + (n - 1) * U + U * 0.75, 0, 0.005), (U * 0.5, 0.6, 0.02))
    for s in range(n):
        if s in [p[1] for p in PLACE[key]] and after: continue
        cyl(hole, (X0 + s * U, 0, 0.235), 0.17, 0.02)
        for dx in (-0.05, 0.05): cyl(white, (X0 + s * U + dx, 0, 0.245), 0.022, 0.01, 16)
    if not after:                       # one sample of each plug kind waits behind the strip; counts are on the card
        kinds = [k for k in 'tws' if k in bag]; W = {'s': 0.5, 'w': 2 * U + 0.2, 't': 3 * U + 0.15}
        tot = sum(W[k] for k in kinds); x = -tot / 2
        for k in kinds: plug(k, M, x + W[k] / 2 - (U / 2 if k == 'w' else 0), 1.35, 0.0); x += W[k]
    b3d.stack_camera((0, 0.6, 0.2), 4.45, az=0.0, el=58.0)


only = sys.argv[1:]
for key in 'ABCD':
    for kind in 'pa':
        nm = kind + key
        if only and nm not in only: continue
        b3d.reset((820, 620), 48); b3d.lights(6)
        t0 = time.time(); scene(key, kind == 'a')
        b3d.render(f'{OUT}/{nm}.png'); print(nm, round(time.time() - t0, 1), flush=True)
