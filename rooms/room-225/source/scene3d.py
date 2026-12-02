"""ROOM 225 3D sprites: paper-cup string phones on a table. Red cup = speaker S; white numbered cups listen. Taut
strings run straight at cup height; slack strings sag down onto the table; a coral clothespin pinches some strings;
small dark beads are knots where a string splits. p*: question. a*: answer, the live strings glowing mint and the
cup that hears ringed in mint."""
import math, os, sys, time
import bpy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../kit')); sys.path.insert(0, HERE)
import b3d
from verify import BOARDS, GOOD, heard
OUT = os.path.join(HERE, '..', '.build-3d'); os.makedirs(OUT, exist_ok=True)
H = 0.32                                   # string height at the cups


def M(name, c, rough=0.4, coat=0.3, emit=0):
    m = b3d.mat(name, c, rough=rough, coat=coat); q = m.node_tree.nodes['Principled BSDF']
    if emit: q.inputs['Emission Color'].default_value = (*c, 1); q.inputs['Emission Strength'].default_value = emit
    return m


def curve(m, pts, r=0.022):
    cd = bpy.data.curves.new('c', 'CURVE'); cd.dimensions = '3D'; cd.bevel_depth = r; cd.bevel_resolution = 3
    sp = cd.splines.new('POLY'); sp.points.add(len(pts) - 1)
    for p, c in zip(sp.points, pts): p.co = (*c, 1)
    o = bpy.data.objects.new('c', cd); bpy.context.collection.objects.link(o); cd.materials.append(m)


def label(m, txt, loc, size):
    bpy.ops.object.text_add(location=loc); t = bpy.context.object
    t.data.body = txt; t.data.size = size; t.data.align_x = 'CENTER'; t.data.align_y = 'CENTER'; t.data.extrude = 0.015; t.data.materials.append(m)


def scene(key, after):
    nodes, edges = BOARDS[key]
    wood = M('wood', (0.72, 0.55, 0.38), 0.6, 0.1); paper = M('paper', (0.96, 0.95, 0.92), 0.6, 0); red = M('red', (0.9, 0.18, 0.14), 0.5, 0.1)
    string = M('string', (0.98, 0.85, 0.55), 0.6, 0); ink = M('ink', (0.08, 0.08, 0.1), 0.5, 0); knot = M('knot', (0.3, 0.2, 0.12), 0.5, 0)
    coral = M('coral', (0.95, 0.35, 0.2), 0.4, 0.3); live = M('live', (0.2, 0.95, 0.65), 0.4, 0, emit=1.6); mint = M('mint', (0.2, 0.95, 0.65), 0.4, 0, emit=2.2)
    tag = M('tag', (0.97, 0.97, 0.97), 0.5, 0)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, -0.05)); t = bpy.context.object; t.scale = (4.6, 3.6, 0.1); t.data.materials.append(wood); b3d.bevel(t, 0.04, 3)
    hear = set(heard(nodes, edges)) | {'S'}
    reach = set()
    if after:                                   # nodes reached through taut strings
        seen, todo = {'S'}, ['S']
        while todo:
            a = todo.pop()
            for x, y, st in edges:
                if st == 'taut':
                    for p, q in ((x, y), (y, x)):
                        if p == a and q not in seen: seen.add(q); todo.append(q)
        reach = seen
    for n, (x, y) in nodes.items():
        if n in ('J', 'K'):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=0.07, location=(x, y, H), segments=16, ring_count=8); bpy.context.object.data.materials.append(knot)
            continue
        bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=0.22, radius2=0.29, depth=0.46, location=(x, y, 0.23)); c = bpy.context.object
        c.data.materials.append(red if n == 'S' else paper); bpy.ops.object.shade_smooth()
        bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.25, depth=0.02, location=(x, y, 0.47)); bpy.context.object.data.materials.append(ink if n != 'S' else red)
        label(tag, 'S' if n == 'S' else n, (x, y, 0.49), 0.36)
        if after and n == str(GOOD[key]):
            bpy.ops.mesh.primitive_torus_add(major_radius=0.42, minor_radius=0.04, location=(x, y, 0.02)); bpy.context.object.data.materials.append(mint)
    for a, b, st in edges:
        (x1, y1), (x2, y2) = nodes[a], nodes[b]
        pts = []
        for i in range(61):
            u = i / 60; z = max(0.025, H - (0.9 * math.sin(math.pi * u) if st == 'slack' else 0))
            w = 0.13 * math.sin(3 * 2 * math.pi * u) * math.sin(math.pi * u) if st == 'slack' else 0   # loose string lies wavy on the table
            L = math.hypot(x2 - x1, y2 - y1); nx, ny = -(y2 - y1) / L, (x2 - x1) / L
            pts.append((x1 + (x2 - x1) * u + nx * w, y1 + (y2 - y1) * u + ny * w, z))
        ok = after and st == 'taut' and a in reach and b in reach
        curve(live if ok else string, pts, 0.03 if ok else 0.022)
        if st == 'pin':
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2; ang = math.atan2(y2 - y1, x2 - x1)
            for s in (-1, 1):
                bpy.ops.mesh.primitive_cube_add(size=1, location=(mx - math.sin(ang) * 0.06 * s, my + math.cos(ang) * 0.06 * s, H + 0.08),
                                                rotation=(0, 0, ang + math.pi / 2)); p = bpy.context.object; p.scale = (0.55, 0.09, 0.16)
                p.data.materials.append(coral); b3d.bevel(p, 0.02, 2)
    b3d.stack_camera((0, 0, 0.2), 4.9, az=0.0, el=58.0)


only = sys.argv[1:]
for key in 'ABCD':
    for kind in 'pa':
        nm = kind + key
        if only and nm not in only: continue
        b3d.reset((900, 720), 48); b3d.lights(6)
        t0 = time.time(); scene(key, kind == 'a')
        b3d.render(f'{OUT}/{nm}.png'); print(nm, round(time.time() - t0, 1), flush=True)
