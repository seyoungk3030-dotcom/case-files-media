"""ROOM 217 3D sprites, metres: a carousel platform 6.6 m in radius seen from above at an angle, with faint rings every
metre and a ruler along one radius (big ticks at 2, 4, 6 m). A white horse stands at r1 and a yellow horse at r2.
p*: the two horses. a*: a mint ring traced along the yellow horse's circle and a dashed white ring along the white one.
Same camera for every board."""
import math, os, sys, time
import bpy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../kit')); sys.path.insert(0, HERE)
import b3d
from verify import BOARDS
OUT = os.path.join(HERE, '..', '.build-3d'); os.makedirs(OUT, exist_ok=True)


def glowm(name, c, s, rough=0.4):
    m = b3d.mat(name, c, rough=rough, coat=0); q = m.node_tree.nodes['Principled BSDF']
    q.inputs['Emission Color'].default_value = (*c, 1); q.inputs['Emission Strength'].default_value = s
    return m


def box(m, loc, sc, rotz=0.0, bev=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.scale = sc
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); o.rotation_euler = (0, 0, rotz); o.data.materials.append(m)
    if bev: b3d.bevel(o, bev, 3)
    return o


def cyl(m, loc, r, d, v=64):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=d, location=loc); o = bpy.context.object
    o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o


def ring(m, r, z, w=0.03):
    bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=w, location=(0, 0, z), major_segments=128, minor_segments=8)
    bpy.context.object.data.materials.append(m)


def horse(m, r, ang, pole, S=1.7):
    x, y = r * math.cos(ang), r * math.sin(ang); t = ang + math.pi / 2      # facing along the turn
    cyl(pole, (x, y, 1.9), 0.07, 3.8, 16)
    box(m, (x, y, 1.2 * S), (1.1 * S, 0.38 * S, 0.45 * S), t, 0.15)                             # body
    hx, hy = x + 0.55 * S * math.cos(t), y + 0.55 * S * math.sin(t)
    box(m, (hx, hy, 1.62 * S), (0.3 * S, 0.28 * S, 0.6 * S), t, 0.1)                          # neck + head
    for s in (-0.38, 0.38):
        for q in (-0.12, 0.12):
            lx = x + S * (s * math.cos(t) - q * math.sin(t)); ly = y + S * (s * math.sin(t) + q * math.cos(t))
            box(m, (lx, ly, 0.5 * (1.2 * S - 0.2 * S) + 0.3), (0.1 * S, 0.1 * S, 1.2 * S - 0.25 * S - 0.3), t)


def scene(key, after):
    r1, v1, r2 = BOARDS[key]
    deck = b3d.mat('deck', (0.45, 0.16, 0.22), rough=0.65, coat=0.1); trim = b3d.mat('trim', (0.95, 0.78, 0.35), rough=0.3, metal=0.5, coat=0.3)
    line = b3d.mat('line', (0.95, 0.85, 0.75), rough=0.6, coat=0); pole = b3d.mat('pole', (0.85, 0.75, 0.4), rough=0.25, metal=0.8, coat=0)
    white = b3d.mat('white', (0.95, 0.95, 0.97), rough=0.35, coat=0.6); yellow = b3d.mat('yellow', (0.98, 0.78, 0.12), rough=0.35, coat=0.6)
    mint = glowm('mint', (0.2, 0.95, 0.65), 2.2); wglow = glowm('wglow', (1, 1, 1), 1.0)
    cyl(deck, (0, 0, 0.15), 6.6, 0.3, 128); ring(trim, 6.6, 0.3, 0.08)
    for r in range(1, 7): ring(line, r, 0.31, 0.025 if r % 2 else 0.045)
    cyl(trim, (0, 0, 1.5), 0.45, 3.0, 32)
    box(line, (3.3, -0.0, 0.31), (6.6, 0.1, 0.02))
    for r in range(0, 7): box(line, (r, 0, 0.32), (0.1, 0.7 if r % 2 == 0 else 0.4, 0.02))
    horse(white, r1, math.radians(225), pole); horse(yellow, r2, math.radians(160), pole)
    if after:
        ring(mint, r2, 0.36, 0.09)
        for i in range(36):
            if i % 2: continue
            a = math.radians(i * 10 + 5); box(wglow, (r1 * math.cos(a), r1 * math.sin(a), 0.36), (0.45, 0.09, 0.04), a + math.pi / 2)
    b3d.stack_camera((0, 0, 1.0), 15.4, az=0.0, el=52.0)


only = sys.argv[1:]
for key in 'ABCD':
    for kind in 'pa':
        nm = kind + key
        if only and nm not in only: continue
        b3d.reset((820, 660), 48); b3d.lights(14)
        t0 = time.time(); scene(key, kind == 'a')
        b3d.render(f'{OUT}/{nm}.png'); print(nm, round(time.time() - t0, 1), flush=True)
