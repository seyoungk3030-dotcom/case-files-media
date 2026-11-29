"""ROOM 218 3D sprites: a staircase of n steps (each 0.6 deep, 0.36 high) with a small child at the bottom and a flag on
the top step. p*: the staircase. a*: on each step's riser, the number of ways to stand on that step,
the top one glowing mint. Same camera for every board, so a 5-step stair really is taller."""
import os, sys, time
import bpy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../kit')); sys.path.insert(0, HERE)
import b3d
from verify import BOARDS, ladder
OUT = os.path.join(HERE, '..', '.build-3d'); os.makedirs(OUT, exist_ok=True)
D, H, W = 0.6, 0.36, 1.5


def glowm(name, c, s, rough=0.4):
    m = b3d.mat(name, c, rough=rough, coat=0); q = m.node_tree.nodes['Principled BSDF']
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
    n, st = BOARDS[key]
    stone = b3d.mat('stone', (0.42, 0.47, 0.58), rough=0.6, coat=0.1); edge = b3d.mat('edge', (0.98, 0.72, 0.2), rough=0.4, coat=0.2)
    floor = b3d.mat('floor', (0.7, 0.72, 0.76), rough=0.7, coat=0)
    kid = b3d.mat('kid', (0.25, 0.55, 0.95), rough=0.4, coat=0.4); skin = b3d.mat('skin', (0.98, 0.8, 0.66), rough=0.5, coat=0.2)
    flagm = b3d.mat('flag', (0.92, 0.2, 0.2), rough=0.4, coat=0.2); white = b3d.mat('ink', (0.06, 0.08, 0.16), rough=0.5, coat=0); mint = glowm('mint', (0.2, 0.95, 0.65), 2.4)
    box(floor, (1.75, 0, -0.04), (4.0, W + 0.6, 0.08), 0.02)
    for i in range(1, n + 1):
        x = i * D; h = i * H
        box(stone, (x + D / 2, 0, h / 2), (D, W, h), 0.015)
        box(edge, (x + D / 2, -W / 2 + 0.03, h - 0.015), (D, 0.06, 0.03))
        if after:
            w = ladder(n, st)[i - 1]; label(mint if i == n else white, str(w), (x + D / 2, -W / 2 - 0.015, h - H * 0.6), 0.34)
    tx = (n + 0.5) * D; tz = n * H
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.02, depth=0.8, location=(tx, 0.4, tz + 0.4)); bpy.context.object.data.materials.append(edge)
    box(flagm, (tx + 0.14, 0.4, tz + 0.68), (0.28, 0.02, 0.18))
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.12, depth=0.42, location=(0.1, 0, 0.29)); bpy.context.object.data.materials.append(kid)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.1, location=(0.1, 0, 0.6)); bpy.context.object.data.materials.append(skin); bpy.ops.object.shade_smooth()
    for s in (-0.05, 0.05): box(kid, (0.1, s, 0.05), (0.06, 0.06, 0.1))
    b3d.stack_camera((1.85, 0, 1.25), 3.9, az=18.0, el=12.0)


only = sys.argv[1:]
for key in 'ABCD':
    for kind in 'pa':
        nm = kind + key
        if only and nm not in only: continue
        b3d.reset((820, 620), 48); b3d.lights(6)
        t0 = time.time(); scene(key, kind == 'a')
        b3d.render(f'{OUT}/{nm}.png'); print(nm, round(time.time() - t0, 1), flush=True)
