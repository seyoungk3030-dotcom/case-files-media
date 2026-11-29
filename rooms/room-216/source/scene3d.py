"""ROOM 216 3D sprites: a wooden support shaped as a right triangle (run R wide, rise H tall, unit grid drawn on the
front face so the slope can be counted) with a plank on its slope and flat boxes resting on the plank, top to bottom in
the order given by verify.BOARDS. Wood-bottom boxes are plain brown cartons; rubber-bottom boxes are grey with a black
rubber sole. p*: everything at rest. a*: a mint arrow down the slope over every box that slides and a mint strip under
it; coral strip under the boxes that stay. Same camera for every board."""
import math, os, sys, time
import bpy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../kit')); sys.path.insert(0, HERE)
import b3d
from verify import BOARDS, SIZE, slides
OUT = os.path.join(HERE, '..', '.build-3d'); os.makedirs(OUT, exist_ok=True)
DEPTH, PT = 1.6, 0.12


def glowm(name, c, s, rough=0.4):
    m = b3d.mat(name, c, rough=rough, coat=0); q = m.node_tree.nodes['Principled BSDF']
    q.inputs['Emission Color'].default_value = (*c, 1); q.inputs['Emission Strength'].default_value = s
    return m


def box(m, loc, sc, rot=(0, 0, 0), bev=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.scale = sc
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); o.rotation_euler = rot; o.data.materials.append(m)
    if bev: b3d.bevel(o, bev, 3)
    return o


def rod(m, p, q, r, v=16):
    from mathutils import Vector
    d = Vector(q) - Vector(p); bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=d.length, location=(Vector(p) + Vector(q)) / 2)
    o = bpy.context.object; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(d)
    o.data.materials.append(m); return o


def scene(key, after):
    H, R, bx = BOARDS[key]; L = math.hypot(H, R); th = math.atan2(H, R)
    u = (R / L, 0, -H / L); n = (H / L, 0, R / L)
    wood = b3d.mat('wood', (0.82, 0.66, 0.45), rough=0.6, coat=0.2); grid = b3d.mat('grid', (0.35, 0.24, 0.14), rough=0.6, coat=0)
    plank = b3d.mat('plank', (0.68, 0.5, 0.3), rough=0.5, coat=0.3); floor = b3d.mat('floor', (0.88, 0.88, 0.9), rough=0.7, coat=0)
    carton = b3d.mat('carton', (0.78, 0.52, 0.26), rough=0.6, coat=0.2); tape = b3d.mat('tape', (0.92, 0.82, 0.6), rough=0.5, coat=0.1)
    grey = b3d.mat('grey', (0.55, 0.62, 0.74), rough=0.4, coat=0.4); sole = b3d.mat('sole', (0.05, 0.05, 0.06), rough=0.9, coat=0)
    mint = glowm('mint', (0.2, 0.95, 0.65), 2.2); coral = glowm('coral', (1.0, 0.3, 0.25), 1.0)
    box(floor, (R / 2, 0, -0.05), (R + 1.6, DEPTH + 0.6, 0.1), bev=0.03)
    me = bpy.data.meshes.new('tri'); me.from_pydata([(0, -DEPTH / 2, 0), (R, -DEPTH / 2, 0), (0, -DEPTH / 2, H), (0, DEPTH / 2, 0), (R, DEPTH / 2, 0), (0, DEPTH / 2, H)], [],
                                                  [(0, 1, 2), (3, 5, 4), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)])
    me.update(); ob = bpy.data.objects.new('tri', me); bpy.context.collection.objects.link(ob); ob.data.materials.append(wood)
    y = -DEPTH / 2 - 0.012
    for i in range(1, R): rod(grid, (i, y, 0), (i, y, H * (1 - i / R)), 0.022)
    for j in range(1, H): rod(grid, (0, y, j), (R * (1 - j / H), y, j), 0.022)
    for p, q in (((0, y, 0), (R, y, 0)), ((0, y, 0), (0, y, H)), ((0, y, H), (R, y, 0))): rod(grid, p, q, 0.035)
    c = (R / 2 + n[0] * PT / 2, 0, H / 2 + n[2] * PT / 2)
    box(plank, c, (L + 0.3, DEPTH + 0.1, PT), rot=(0, th, 0), bev=0.02)
    m = len(bx); gap = L / m
    for i, kind in enumerate(bx):
        a, t, d = SIZE[i]; s = gap * (i + 0.5); base = (u[0] * s + n[0] * PT, 0, H + u[2] * s + n[2] * PT)
        P = lambda h: (base[0] + n[0] * h, base[1], base[2] + n[2] * h)
        if kind == 'W':
            box(carton, P(t / 2), (a, d, t), rot=(0, th, 0), bev=0.02); box(tape, P(t + 0.002), (a + 0.004, 0.09, 0.01), rot=(0, th, 0))
        else:
            box(sole, P(0.04), (a, d, 0.08), rot=(0, th, 0), bev=0.015); box(grey, P(0.08 + (t - 0.08) / 2), (a, d, t - 0.08), rot=(0, th, 0), bev=0.03)
        if after:
            go = slides(H, R, kind)
            box(mint if go else coral, (base[0] + n[0] * 0.01 - 0.0, -DEPTH / 2 - 0.06, base[2] + n[2] * 0.01), (a * 0.9, 0.06, 0.06), rot=(0, th, 0))
            if go:
                top = P(t + 0.35); p0 = (top[0] - u[0] * 0.35, -0.2, top[2] - u[2] * 0.35); p1 = (top[0] + u[0] * 0.25, -0.2, top[2] + u[2] * 0.25)
                rod(mint, p0, p1, 0.05)
                bpy.ops.mesh.primitive_cone_add(vertices=20, radius1=0.13, depth=0.26, location=(p1[0] + u[0] * 0.13, -0.2, p1[2] + u[2] * 0.13))
                o = bpy.context.object; o.data.materials.append(mint)
                from mathutils import Vector
                o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(Vector(u))
    b3d.stack_camera((3.0, 0, 2.6), 7.6, az=12.0, el=12.0)


only = sys.argv[1:]
for key in 'ABCD':
    for kind in 'pa':
        nm = kind + key
        if only and nm not in only: continue
        b3d.reset((820, 680), 48); b3d.lights(8)
        t0 = time.time(); scene(key, kind == 'a')
        b3d.render(f'{OUT}/{nm}.png'); print(nm, round(time.time() - t0, 1), flush=True)
