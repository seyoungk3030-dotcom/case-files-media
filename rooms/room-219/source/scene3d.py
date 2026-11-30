"""ROOM 219 3D sprites: a white sliding-window frame W panels wide, with one rail per colour (front rail coral,
middle sky, back amber); each panel is a glass pane in its rail's colour frame. p*: the window closed, panels tiling
the frame. a*: every rail's panels pushed to the right end, the opening glowing mint on the sill."""
import os, sys, time
import bpy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../kit')); sys.path.insert(0, HERE)
import b3d
from verify import BOARDS, GOOD
OUT = os.path.join(HERE, '..', '.build-3d'); os.makedirs(OUT, exist_ok=True)
PW, PH, GAP, T = 0.45, 1.3, 0.16, 0.04
COLS = [(0.92, 0.22, 0.18), (0.1, 0.42, 0.95), (0.98, 0.62, 0.05)]


def glowm(name, c, s):
    m = b3d.mat(name, c, rough=0.4, coat=0); q = m.node_tree.nodes['Principled BSDF']
    q.inputs['Emission Color'].default_value = (*c, 1); q.inputs['Emission Strength'].default_value = s
    return m


def box(m, loc, sc, bev=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.scale = sc
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); o.data.materials.append(m)
    if bev: b3d.bevel(o, bev, 2)
    return o


def closed(rails):
    W = sum(rails); slots = {r: [] for r in range(len(rails))}; left = list(rails); s = 0
    while s < W:                     # deal slots round-robin so the panels tile the frame
        for r in range(len(rails)):
            if left[r] and s < W: slots[r].append(s); left[r] -= 1; s += 1
    return slots


def scene(key, after):
    rails = BOARDS[key]; W = sum(rails); n = len(rails); X0 = -W * PW / 2
    white = b3d.mat('pvc', (0.93, 0.94, 0.95), rough=0.35, coat=0.3)
    glass = b3d.mat('glass', (0.62, 0.82, 0.95), rough=0.08, coat=0); q = glass.node_tree.nodes['Principled BSDF']
    q.inputs['Transmission Weight'].default_value = 0.5; q.inputs['Alpha'].default_value = 0.35; glass.blend_method = 'BLEND' if hasattr(glass, 'blend_method') else None
    fm = [b3d.mat(f'r{i}', c, rough=0.35, coat=0.4) for i, c in enumerate(COLS)]
    depth = n * GAP + 0.06; yc = (n - 1) * GAP / 2
    for z in (-0.05, PH + 0.05): box(white, (0, yc, z), (W * PW + 0.2, depth, 0.1))          # sill and head
    for x in (X0 - 0.05, -X0 + 0.05): box(white, (x, yc, PH / 2), (0.1, depth, PH - 0.002))     # jambs
    for i in range(n): box(fm[i], (0, i * GAP, 0.004), (W * PW, 0.012, 0.012))                       # rail line on sill
    pos = closed(rails) if not after else {r: list(range(W - rails[r], W)) for r in range(n)}
    for r, ss in pos.items():
        y = r * GAP
        for s in ss:
            cx = X0 + (s + 0.5) * PW
            box(glass, (cx, y, PH / 2), (PW - 2 * T, 0.012, PH - 2 * T))
            for dz in (T / 2, PH - T / 2): box(fm[r], (cx, y, dz), (PW, 0.05, T))
            for dx in (-PW / 2 + T / 2, PW / 2 - T / 2): box(fm[r], (cx + dx, y, PH / 2), (T, 0.05, PH))
            box(fm[r], (cx - PW / 2 + T + 0.03, y - 0.03, PH * 0.5), (0.025, 0.03, 0.22))              # handle
    if after:
        g = GOOD[key]; mint = glowm('mint', (0.2, 0.95, 0.65), 1.0)
        box(mint, (X0 + g * PW / 2, yc, 0.02), (g * PW - 0.02, depth - 0.02, 0.04))
    b3d.stack_camera((0, yc, PH / 2), 8 * PW + 0.7, az=-28.0, el=26.0)


only = sys.argv[1:]
for key in 'ABCD':
    for kind in 'pa':
        nm = kind + key
        if only and nm not in only: continue
        b3d.reset((820, 620), 48); b3d.lights(6)
        t0 = time.time(); scene(key, kind == 'a')
        b3d.render(f'{OUT}/{nm}.png'); print(nm, round(time.time() - t0, 1), flush=True)
