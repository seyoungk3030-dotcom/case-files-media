"""ROOM 223 3D sprites: a lawn sprinkler from above on a round patch of grass, eight numbered stakes around it (1 at the
top, clockwise). The red arm points at the start stake; both nozzles bend the same way and blue jets spray out of them.
p*: the question. a*: the answer, with the red arm's end position as a faint ghost, a coral arc for the turn and the
end stake ringed in mint."""
import math, os, sys, time
import bpy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../kit')); sys.path.insert(0, HERE)
import b3d
from verify import BOARDS, GOOD
OUT = os.path.join(HERE, '..', '.build-3d'); os.makedirs(OUT, exist_ok=True)
RS, ARM = 1.72, 0.95


def M(name, c, rough=0.4, coat=0.3, emit=0, alpha=None):
    m = b3d.mat(name, c, rough=rough, coat=coat); q = m.node_tree.nodes['Principled BSDF']
    if emit: q.inputs['Emission Color'].default_value = (*c, 1); q.inputs['Emission Strength'].default_value = emit
    if alpha is not None: q.inputs['Alpha'].default_value = alpha
    return m


def ang(k):                      # stake k direction (math angle), 1 at the top, clockwise
    return math.radians(90 - 45 * (k - 1))


def rod(m, a, b, r):
    (x1, y1, z1), (x2, y2, z2) = a, b; dx, dy, dz = x2 - x1, y2 - y1, z2 - z1; L = math.sqrt(dx * dx + dy * dy + dz * dz)
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=L, location=((x1 + x2) / 2, (y1 + y2) / 2, (z1 + z2) / 2), vertices=24)
    o = bpy.context.object; o.rotation_euler = (0, math.acos(dz / L), math.atan2(dy, dx)); o.data.materials.append(m); return o


def label(m, txt, loc, size):
    bpy.ops.object.text_add(location=loc); t = bpy.context.object
    t.data.body = txt; t.data.size = size; t.data.align_x = 'CENTER'; t.data.align_y = 'CENTER'; t.data.extrude = 0.015; t.data.materials.append(m)


def arms(red, gray, nozzle, wmat, phi, jets, z=0.32, ghost=False):
    sgn = -1 if jets == 'cw' else 1                       # cw tangent = angle - 90 deg
    for i, m in enumerate((red, gray)):
        a = phi + math.pi * i; tip = (ARM * math.cos(a), ARM * math.sin(a), z)
        rod(m, (0, 0, z), tip, 0.06)
        t = a + sgn * math.pi / 2; end = (tip[0] + 0.22 * math.cos(t), tip[1] + 0.22 * math.sin(t), z)
        rod(nozzle if not ghost else m, tip, end, 0.055)
        if wmat:
            for j in range(9):                            # spray: drops spreading out along the jet
                d = 0.07 + 0.1 * j; s = 0.022 * j
                for o in (-1, 0, 1):
                    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.06 - 0.003 * j, segments=12, ring_count=6,
                                                         location=(end[0] + d * math.cos(t) - o * s * math.sin(t), end[1] + d * math.sin(t) + o * s * math.cos(t), z - 0.02 * j))
                    bpy.context.object.data.materials.append(wmat)


def scene(key, after):
    start, jets, steps = BOARDS[key]
    grass = M('grass', (0.18, 0.5, 0.2), 0.8, 0); dark = M('dark', (0.12, 0.3, 0.13), 0.8, 0)
    red = M('red', (0.92, 0.16, 0.12)); gray = M('gray', (0.6, 0.64, 0.7)); nozzle = M('noz', (0.95, 0.75, 0.15))
    water = M('water', (0.2, 0.6, 1.0), 0.1, 0.5, emit=1.2); post = M('post', (0.95, 0.95, 0.92), 0.5, 0)
    ink = M('ink', (0.08, 0.08, 0.1), 0.5, 0); mint = M('mint', (0.2, 0.95, 0.65), 0.4, 0, emit=2.2); coral = M('coral', (0.95, 0.2, 0.15), 0.4, 0.2)
    ghost = M('ghost', (0.92, 0.16, 0.12), 0.4, 0, alpha=0.35)
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=2.25, depth=0.1, location=(0, 0, -0.05)); bpy.context.object.data.materials.append(grass)
    bpy.ops.mesh.primitive_torus_add(major_radius=2.25, minor_radius=0.05, location=(0, 0, 0)); bpy.context.object.data.materials.append(dark)
    for k in range(1, 9):
        a = ang(k); x, y = RS * math.cos(a), RS * math.sin(a)
        bpy.ops.mesh.primitive_cylinder_add(radius=0.2, depth=0.12, location=(x, y, 0.06), vertices=32); bpy.context.object.data.materials.append(post)
        label(ink, str(k), (x, y, 0.125), 0.3)
        if after and k == GOOD[key]:
            bpy.ops.mesh.primitive_torus_add(major_radius=0.27, minor_radius=0.035, location=(x, y, 0.08)); bpy.context.object.data.materials.append(mint)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.16, depth=0.3, location=(0, 0, 0.15), vertices=32); bpy.context.object.data.materials.append(gray)
    arms(red, gray, nozzle, water, ang(start), jets)
    if after:
        arms(ghost, ghost, ghost, None, ang(GOOD[key]), jets, z=0.31, ghost=True)
        a0, d = ang(start), (math.radians(45 * steps) if jets == 'cw' else -math.radians(45 * steps))
        n = 24
        for j in range(n + 1):
            a = a0 + d * j / n; bpy.ops.mesh.primitive_uv_sphere_add(radius=0.035, location=(0.62 * math.cos(a), 0.62 * math.sin(a), 0.42), segments=12, ring_count=6)
            bpy.context.object.data.materials.append(coral)
        a = a0 + d; bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=0.09, depth=0.2, location=(0.62 * math.cos(a), 0.62 * math.sin(a), 0.42))
        h = bpy.context.object; h.rotation_euler = (math.pi / 2, 0, a + (math.pi if d < 0 else 0)); h.data.materials.append(coral)
    b3d.stack_camera((0, 0, 0.1), 4.9, az=0.0, el=70.0)


only = sys.argv[1:]
for key in 'ABCD':
    for kind in 'pa':
        nm = kind + key
        if only and nm not in only: continue
        b3d.reset((820, 760), 48); b3d.lights(6)
        t0 = time.time(); scene(key, kind == 'a')
        b3d.render(f'{OUT}/{nm}.png'); print(nm, round(time.time() - t0, 1), flush=True)
