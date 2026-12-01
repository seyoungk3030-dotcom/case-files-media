"""ROOM 224 3D sprites: a car from above on parking asphalt, nose up, gear letter (D/R) on the roof, front wheels turned
with a yellow arrow on the hood showing where they point. Five numbered orange cones stand ahead (D) or behind (R).
p*: the question. a*: the answer, the bumper's path as coral dots and the hit cone ringed in mint."""
import math, os, sys, time
import bpy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../kit')); sys.path.insert(0, HERE)
import b3d
from verify import BOARDS, GOOD, STEERS, WB, OVER, S, cones, end
OUT = os.path.join(HERE, '..', '.build-3d'); os.makedirs(OUT, exist_ok=True)
AZ, RZ_T = float(os.environ.get('AZ', 90)), math.radians(float(os.environ.get('RZT', 90)))


def M(name, c, rough=0.4, coat=0.3, emit=0):
    m = b3d.mat(name, c, rough=rough, coat=coat); q = m.node_tree.nodes['Principled BSDF']
    if emit: q.inputs['Emission Color'].default_value = (*c, 1); q.inputs['Emission Strength'].default_value = emit
    return m


def box(m, size, loc, rz=0, bev=0.05):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=(0, 0, rz)); o = bpy.context.object; o.scale = size
    o.data.materials.append(m); b3d.bevel(o, bev, 3); return o


def label(m, txt, loc, size, rz=0):
    bpy.ops.object.text_add(location=loc, rotation=(0, 0, rz)); t = bpy.context.object
    t.data.body = txt; t.data.size = size; t.data.align_x = 'CENTER'; t.data.align_y = 'CENTER'; t.data.extrude = 0.02; t.data.materials.append(m)


def scene(key, after):
    gear, steer, labels = BOARDS[key]
    asph = M('asph', (0.2, 0.21, 0.24), 0.8, 0); line = M('line', (0.9, 0.9, 0.85), 0.6, 0)
    body = M('body', (0.2, 0.45, 0.9)); glass = M('glass', (0.08, 0.12, 0.2), 0.1, 0.9); tire = M('tire', (0.05, 0.05, 0.06), 0.7, 0)
    head = M('head', (1.0, 0.92, 0.6), 0.3, 0, emit=2.0); tail = M('tail', (0.9, 0.1, 0.1), 0.3, 0, emit=1.5)
    cone = M('cone', (1.0, 0.45, 0.05), 0.5, 0.2); white = M('white', (0.97, 0.97, 0.97), 0.5, 0); ink = M('ink', (0.06, 0.06, 0.08), 0.5, 0)
    yel = M('yel', (1.0, 0.8, 0.1), 0.4, 0, emit=0.6); coral = M('coral', (0.95, 0.22, 0.16), 0.4, 0); mint = M('mint', (0.2, 0.95, 0.65), 0.4, 0, emit=2.2)
    cy = 3.0 if gear == 'D' else -0.7
    for x in (-1.45, 1.45): box(line, (0.08, 4.6, 0.02), (x, 1.3, 0.01), bev=0.005)
    yc = (WB + OVER - OVER) / 2 + 0.0                                    # car centre between bumpers
    yc = (WB + OVER + (-OVER)) / 2
    box(body, (1.8, WB + 2 * OVER, 0.7), (0, yc, 0.55), bev=0.18)
    box(glass, (1.5, 0.75, 0.12), (0, yc + 0.85, 0.92), bev=0.05); box(glass, (1.5, 0.5, 0.12), (0, yc - 1.15, 0.92), bev=0.05)
    for x in (-0.6, 0.6):
        box(head, (0.35, 0.08, 0.15), (x, WB + OVER, 0.6), bev=0.02); box(tail, (0.35, 0.08, 0.15), (x, -OVER, 0.6), bev=0.02)
    for x in (-0.95, 0.95):
        for y, rz in ((0.0, 0), (WB, math.radians(steer))): box(tire, (0.28, 0.7, 0.62), (x, y, 0.31), rz, 0.08)
    label(white, gear, (0, yc - 0.25, 0.95), 0.85, RZ_T)
    a = math.radians(steer); L0 = 0.9; x0, y0 = 0, WB + 0.05      # hood arrow along the wheels
    box(yel, (0.12, L0, 0.05), (x0 - math.sin(a) * L0 / 2, y0 + math.cos(a) * L0 / 2, 0.93), a, 0.02)
    bpy.ops.mesh.primitive_cone_add(vertices=3, radius1=0.26, depth=0.05, location=(x0 - math.sin(a) * L0, y0 + math.cos(a) * L0, 0.93),
                                    rotation=(0, 0, a + math.pi / 2)); bpy.context.object.data.materials.append(yel)
    for (x, y), n in zip(cones(gear), labels):
        bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=0.26, radius2=0.05, depth=0.7, location=(x, y, 0.35)); bpy.context.object.data.materials.append(cone)
        bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.2, depth=0.1, location=(x, y, 0.32)); bpy.context.object.data.materials.append(white)
        box(cone, (0.62, 0.62, 0.06), (x, y, 0.03), bev=0.02)
        dx = 0.55 if x >= -0.01 else -0.55
        bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.26, depth=0.06, location=(x - 0.58, y, 0.03)); bpy.context.object.data.materials.append(white)
        label(ink, str(n), (x - 0.58, y, 0.07), 0.38, RZ_T)
        if after and n == GOOD[key]:
            bpy.ops.mesh.primitive_torus_add(major_radius=0.42, minor_radius=0.045, location=(x, y, 0.06)); bpy.context.object.data.materials.append(mint)
    if after:
        b = (WB + OVER) if gear == 'D' else -OVER
        for j in range(1, 15):
            px, py = end(gear, steer, S[gear] * j / 15)
            bpy.ops.mesh.primitive_uv_sphere_add(radius=0.07, segments=12, ring_count=6, location=(px, py, 0.12)); bpy.context.object.data.materials.append(coral)
    b3d.stack_camera((0, -0.9 if gear == 'R' else 2.8, 0.3), 10.4, az=AZ, el=89.0)


only = sys.argv[1:]
for key in 'ABCD':
    for kind in 'pa':
        nm = kind + key
        if only and nm not in only: continue
        b3d.reset((1000, 740), 48); b3d.lights(6)
        t0 = time.time(); scene(key, kind == 'a')
        b3d.render(f'{OUT}/{nm}.png'); print(nm, round(time.time() - t0, 1), flush=True)
