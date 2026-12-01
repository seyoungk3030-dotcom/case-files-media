"""ROOM 222 3D sprites: a white plate with three numbered eggs. Coral curved arrows around an egg mean it is turning
(three arrows = spinning fast); an egg standing on its tip is spinning upright. p*: the test result. a*: the same, the
boiled egg ringed in mint."""
import math, os, sys, time
import bpy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../kit')); sys.path.insert(0, HERE)
import b3d
from verify import BOARDS, GOOD
OUT = os.path.join(HERE, '..', '.build-3d'); os.makedirs(OUT, exist_ok=True)
R = 0.3


def glowm(name, c, s):
    m = b3d.mat(name, c, rough=0.4, coat=0); q = m.node_tree.nodes['Principled BSDF']
    q.inputs['Emission Color'].default_value = (*c, 1); q.inputs['Emission Strength'].default_value = s
    return m


def arc(m, cx, cy, z, r, start, frac=0.62, w=0.028):
    bpy.ops.curve.primitive_bezier_circle_add(radius=r, location=(cx, cy, z)); c = bpy.context.object
    c.rotation_euler = (0, 0, start); c.data.bevel_depth = w; c.data.bevel_factor_end = frac; c.data.materials.append(m)
    a = start + frac * 2 * math.pi
    bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=w * 2.6, depth=w * 6,
                                    location=(cx + r * math.cos(a), cy + r * math.sin(a), z))
    h = bpy.context.object; h.rotation_euler = (math.pi / 2, 0, a); h.data.materials.append(m)


def label(m, txt, loc, rot, size):
    bpy.ops.object.text_add(location=loc, rotation=rot); t = bpy.context.object
    t.data.body = txt; t.data.size = size; t.data.align_x = 'CENTER'; t.data.align_y = 'CENTER'; t.data.extrude = 0.012; t.data.offset = 0.012
    t.data.materials.append(m)


def egg(shell, ink, x, y, n, stand):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=R, location=(0, 0, 0)); e = bpy.context.object
    for v in e.data.vertices:                          # egg profile: one end fatter
        z = v.co.z / R; v.co.z *= 1.32; v.co.x *= 1 - 0.12 * z; v.co.y *= 1 - 0.12 * z
    e.data.materials.append(shell); bpy.ops.object.shade_smooth()
    if stand:
        e.location = (x, y, R * 1.32); label(ink, str(n), (x, y - R * 1.0, R * 1.35), (math.pi / 2, 0, 0), 0.4)
    else:
        e.rotation_euler = (0, math.pi / 2, 0); e.location = (x, y, R * 0.93); label(ink, str(n), (x, y, R * 1.94), (0, 0, 0), 0.48)


def scene(key, after):
    test, eggs = BOARDS[key]
    plate = b3d.mat('plate', (0.55, 0.6, 0.68), rough=0.4, coat=0.3); shell = b3d.mat('shell', (0.86, 0.62, 0.42), rough=0.5, coat=0.1)
    ink = b3d.mat('ink', (0.1, 0.08, 0.08), rough=0.5, coat=0); coral = b3d.mat('coral', (0.95, 0.18, 0.15), rough=0.4, coat=0.3)
    mint = glowm('mint', (0.2, 0.95, 0.65), 2.2)
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=1.85, depth=0.06, location=(0, 0, -0.03)); bpy.context.object.data.materials.append(plate); bpy.ops.object.shade_smooth()
    bpy.ops.mesh.primitive_torus_add(major_radius=1.85, minor_radius=0.05, location=(0, 0, 0.02)); bpy.context.object.data.materials.append(plate); bpy.ops.object.shade_smooth()
    for i, (n, mv) in enumerate(eggs):
        x = (i - 1) * 1.15; stand = mv == 'standing'
        egg(shell, ink, x, 0, n, stand)
        if mv in ('moving', 'standing'): arc(coral, x, 0, R * (0.45 if stand else 0.9), 0.52, 0.3)
        if mv == 'fast':
            for j, z in enumerate((0.2, 0.62)): arc(coral, x, 0, z, 0.5 + 0.04 * j, 0.3 + 3.1 * j)
        if after and n == GOOD[key]:
            bpy.ops.mesh.primitive_torus_add(major_radius=0.56, minor_radius=0.035, location=(x, 0, 0.03)); bpy.context.object.data.materials.append(mint)
    b3d.stack_camera((0, 0.1, 0.35), 4.05, az=0.0, el=38.0)


only = sys.argv[1:]
for key in 'ABCD':
    for kind in 'pa':
        nm = kind + key
        if only and nm not in only: continue
        b3d.reset((820, 620), 48); b3d.lights(6)
        t0 = time.time(); scene(key, kind == 'a')
        b3d.render(f'{OUT}/{nm}.png'); print(nm, round(time.time() - t0, 1), flush=True)
