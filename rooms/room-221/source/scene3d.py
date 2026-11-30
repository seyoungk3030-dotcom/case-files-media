"""ROOM 221 3D sprites: a wooden shelf with volumes 1..n, each its own spine colour and height, the volume number on
the spine. p*: the jumbled shelf. a*: the shelf in order 1..n, the books that had to move marked with a mint strip on
the shelf under them."""
import os, sys, time
import bpy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../kit')); sys.path.insert(0, HERE)
import b3d
from verify import BOARDS
OUT = os.path.join(HERE, '..', '.build-3d'); os.makedirs(OUT, exist_ok=True)
BW, GAPX, D = 0.34, 0.03, 0.62
COL = {1: (0.92, 0.25, 0.22), 2: (1.0, 0.42, 0.08), 3: (0.95, 0.85, 0.2), 4: (0.25, 0.72, 0.38), 5: (0.2, 0.55, 0.95),
       6: (0.45, 0.3, 0.85), 7: (0.9, 0.4, 0.7)}
HGT = {1: 1.05, 2: 1.15, 3: 0.98, 4: 1.2, 5: 1.08, 6: 1.13, 7: 1.0}


def glowm(name, c, s):
    m = b3d.mat(name, c, rough=0.4, coat=0); q = m.node_tree.nodes['Principled BSDF']
    q.inputs['Emission Color'].default_value = (*c, 1); q.inputs['Emission Strength'].default_value = s
    return m


def box(m, loc, sc, bev=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.scale = sc
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); o.data.materials.append(m)
    if bev: b3d.bevel(o, bev, 3)
    return o


def label(m, txt, loc, size):
    bpy.ops.object.text_add(location=loc, rotation=(1.5708, 0, 0)); t = bpy.context.object
    t.data.body = txt; t.data.size = size; t.data.align_x = 'CENTER'; t.data.align_y = 'CENTER'; t.data.extrude = 0.01
    t.data.materials.append(m)


def scene(key, after):
    p = BOARDS[key]; n = len(p); shown = sorted(p) if after else p
    wood = b3d.mat('wood', (0.62, 0.42, 0.26), rough=0.55, coat=0.2); back = b3d.mat('back', (0.5, 0.34, 0.21), rough=0.6, coat=0.1)
    paper = b3d.mat('paper', (0.97, 0.95, 0.88), rough=0.5, coat=0); ink = b3d.mat('ink', (0.05, 0.06, 0.1), rough=0.5, coat=0)
    mint = glowm('mint', (0.2, 0.95, 0.65), 1.4)
    L = 7 * (BW + GAPX) + 0.2
    box(wood, (0, 0, -0.05), (L + 0.2, D + 0.1, 0.1), 0.01)
    box(wood, (0, 0, 1.45), (L + 0.2, D + 0.1, 0.08), 0.01)
    for x in (-L / 2 - 0.05, L / 2 + 0.05): box(wood, (x, 0, 0.7), (0.1, D + 0.1, 1.5), 0.01)
    box(back, (0, D / 2 + 0.03, 0.7), (L, 0.04, 1.5))
    X0 = -(n * (BW + GAPX)) / 2 + (BW + GAPX) / 2
    for i, v in enumerate(shown):
        x = X0 + i * (BW + GAPX); h = HGT[v]
        box(b3d.mat(f'b{v}', COL[v], rough=0.4, coat=0.3), (x, 0, h / 2), (BW, D, h), 0.02)
        box(paper, (x, -D / 2 - 0.003, h * 0.62), (BW * 0.7, 0.01, 0.34))
        label(ink, str(v), (x, -D / 2 - 0.012, h * 0.62), 0.28)
        for z in (0.12, h - 0.12): box(paper, (x, -D / 2 - 0.003, z), (BW, 0.008, 0.025))
        if after and p[i] != i + 1: box(mint, (x, -D / 2 - 0.02, 0.005), (BW, 0.06, 0.02))
        if after and p.index(v) != i: box(mint, (x, -D / 2 + 0.02, 0.003), (BW, 0.1, 0.012))
    b3d.stack_camera((0, 0, 0.7), 3.3, az=14.0, el=12.0)


only = sys.argv[1:]
for key in 'ABCD':
    for kind in 'pa':
        nm = kind + key
        if only and nm not in only: continue
        b3d.reset((820, 620), 48); b3d.lights(6)
        t0 = time.time(); scene(key, kind == 'a')
        b3d.render(f'{OUT}/{nm}.png'); print(nm, round(time.time() - t0, 1), flush=True)
