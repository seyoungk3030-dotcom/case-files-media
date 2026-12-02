"""ROOM 226 3D sprites: a paper cup (or a soda can) lying on its side on a table, a coral arrow showing which way it
is flicked to roll, and numbered tokens. p*: question. a*: answer, the real rolling path drawn in mint up to the token
it reaches, which gets a mint ring."""
import math, os, sys, time
import bpy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../kit')); sys.path.insert(0, HERE)
import b3d
from verify import BOARDS, GOOD, R1, R2, LC, BETA, D, RAD, path
OUT = os.path.join(HERE, '..', '.build-3d'); os.makedirs(OUT, exist_ok=True)


def M(name, c, rough=0.4, coat=0.3, emit=0):
    m = b3d.mat(name, c, rough=rough, coat=coat); q = m.node_tree.nodes['Principled BSDF']
    if emit: q.inputs['Emission Color'].default_value = (*c, 1); q.inputs['Emission Strength'].default_value = emit
    return m


def curve(m, pts, r=0.03):
    cd = bpy.data.curves.new('c', 'CURVE'); cd.dimensions = '3D'; cd.bevel_depth = r; cd.bevel_resolution = 3
    sp = cd.splines.new('POLY'); sp.points.add(len(pts) - 1)
    for p, c in zip(sp.points, pts): p.co = (*c, 1)
    o = bpy.data.objects.new('c', cd); bpy.context.collection.objects.link(o); cd.materials.append(m)


def label(m, txt, loc, size):
    bpy.ops.object.text_add(location=loc); t = bpy.context.object
    t.data.body = txt; t.data.size = size; t.data.align_x = 'CENTER'; t.data.align_y = 'CENTER'; t.data.extrude = 0.015; t.data.materials.append(m)


def scene(key, after):
    kind, c, u, v, tok = BOARDS[key]
    wood = M('wood', (0.72, 0.55, 0.38), 0.6, 0.1); paper = M('paper', (0.97, 0.96, 0.93), 0.55, 0); band = M('band', (0.2, 0.45, 0.85), 0.5, 0.1)
    inner = M('inner', (0.3, 0.28, 0.26), 0.7, 0); ink = M('ink', (0.08, 0.08, 0.1), 0.5, 0); tag = M('tag', (0.97, 0.97, 0.97), 0.5, 0)
    canm = M('can', (0.85, 0.12, 0.12), 0.25, 0.6); steel = M('steel', (0.75, 0.76, 0.8), 0.2, 0.6)
    coral = M('coral', (0.95, 0.35, 0.2), 0.4, 0.3); mint = M('mint', (0.2, 0.95, 0.65), 0.4, 0, emit=2.0)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, -0.05)); t = bpy.context.object; t.scale = (4.6, 3.6, 0.1); t.data.materials.append(wood); b3d.bevel(t, 0.04, 3)
    yaw = math.atan2(u[1], u[0])
    if kind == 'cup':
        ax, ay = c[0] - u[0] * RAD, c[1] - u[1] * RAD
        a = (u[0] * math.cos(BETA), u[1] * math.cos(BETA), math.sin(BETA))
        mid = [p + (D + LC / 2) * q for p, q in zip((ax, ay, 0), a)]
        rot = (0, math.pi / 2 - BETA, yaw)
        bpy.ops.mesh.primitive_cone_add(vertices=64, radius1=R1, radius2=R2, depth=LC, end_fill_type='NOTHING', location=mid, rotation=rot)
        o = bpy.context.object; o.data.materials.append(paper); o.data.materials.append(inner); bpy.ops.object.shade_smooth()
        bpy.ops.object.modifier_add(type='SOLIDIFY'); o.modifiers[-1].thickness = 0.012; o.modifiers[-1].material_offset = 1
        bot = [p - LC / 2 * q for p, q in zip(mid, a)]; top = [p + LC / 2 * q for p, q in zip(mid, a)]
        bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=R1, depth=0.012, location=bot, rotation=rot); bpy.context.object.data.materials.append(paper)
        bpy.ops.mesh.primitive_torus_add(major_radius=R2, minor_radius=0.018, location=top, rotation=rot); bpy.context.object.data.materials.append(paper)
        sb = [p + 0.12 * q for p, q in zip(mid, a)]; rb = R1 + (R2 - R1) * (0.5 + 0.12 / LC)
        bpy.ops.mesh.primitive_cone_add(vertices=64, radius1=rb - 0.012 + 0.008, radius2=rb + 0.012 + 0.008, depth=0.14, end_fill_type='NOTHING', location=sb, rotation=rot)
        bpy.context.object.data.materials.append(band); bpy.ops.object.shade_smooth()
        bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=R1 + 0.002, depth=0.004, location=[p + 0.01 * q for p, q in zip(bot, a)], rotation=rot); bpy.context.object.data.materials.append(inner)
    else:
        rc = 0.27
        bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=rc, depth=0.78, location=(c[0], c[1], rc), rotation=(0, math.pi / 2, yaw))
        o = bpy.context.object; o.data.materials.append(canm); bpy.ops.object.shade_smooth()
        for s in (-1, 1):
            bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=rc - 0.02, depth=0.03, location=(c[0] + u[0] * 0.4 * s, c[1] + u[1] * 0.4 * s, rc), rotation=(0, math.pi / 2, yaw))
            bpy.context.object.data.materials.append(steel)
    for n, (x, y) in tok.items():
        bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.24, depth=0.05, location=(x, y, 0.025)); bpy.context.object.data.materials.append(ink)
        label(tag, n, (x, y, 0.06), 0.34)
        if after and n == str(GOOD[key]):
            bpy.ops.mesh.primitive_torus_add(major_radius=0.36, minor_radius=0.04, location=(x, y, 0.03)); bpy.context.object.data.materials.append(mint)
    # push arrow: flat coral arrow beside the object, pointing along v
    s0 = 0.55 if kind == 'cup' else 0.45
    p0 = (c[0] + v[0] * s0, c[1] + v[1] * s0); p1 = (p0[0] + v[0] * 0.28, p0[1] + v[1] * 0.32)
    if not after:
        curve(coral, [(p0[0], p0[1], 0.03), (p1[0], p1[1], 0.03)], 0.045)
        bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=0.12, radius2=0, depth=0.2, location=(p1[0] + v[0] * 0.08, p1[1] + v[1] * 0.08, 0.03),
                                        rotation=(0, math.pi / 2, math.atan2(v[1], v[0]))); bpy.context.object.data.materials.append(coral)
    else:
        P = path(kind, c, u, v, 361); tx, ty = tok[str(GOOD[key])]
        k = min(range(len(P)), key=lambda i: math.hypot(P[i][0] - tx, P[i][1] - ty))
        pts = [(x, y, 0.02) for x, y in P[:k + 1]]; L = len(pts)
        for i in range(0, L - 1, 6): curve(mint, pts[i:min(i + 4, L)], 0.035)   # dashed path
    b3d.stack_camera((0, 0, 0.2), 4.9, az=0.0, el=58.0)


only = sys.argv[1:]
for key in 'ABCD':
    for kind in 'pa':
        nm = kind + key
        if only and nm not in only: continue
        b3d.reset((900, 720), 48); b3d.lights(6)
        t0 = time.time(); scene(key, kind == 'a')
        b3d.render(f'{OUT}/{nm}.png'); print(nm, round(time.time() - t0, 1), flush=True)
