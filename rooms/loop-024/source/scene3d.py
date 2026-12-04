"""Sprites for loop-024..026 (everyday-science questions). Usage: python3 -I scene3d.py <name ...>"""
import math, os, sys
import bpy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../kit'))
import b3d
OUT = os.path.join(HERE, '..', '.build-3d'); os.makedirs(OUT, exist_ok=True)
P = b3d.PAL


def M(name, col, rough=0.3, metal=0.0, alpha=None, coat=0.6, emit=None):
    m = b3d.mat(name, col, rough=rough, metal=metal, coat=coat); p = m.node_tree.nodes['Principled BSDF']
    if alpha is not None: p.inputs['Alpha'].default_value = alpha
    if emit: p.inputs['Emission Color'].default_value = (*emit, 1); p.inputs['Emission Strength'].default_value = 1.5
    return m


def obj(m, smooth=True):
    o = bpy.context.object; o.data.materials.append(m)
    if smooth:
        for p in o.data.polygons: p.use_smooth = True
    return o


def cyl(m, r, d, loc, rot=(0, 0, 0), v=48):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d, location=loc, rotation=rot, vertices=v); return obj(m)


def box(m, size, loc, rot=(0, 0, 0), bev=0.04):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = obj(m, False); o.scale = size; b3d.bevel(o, bev, 3); return o


def arrow(m, start, end, r=0.07):
    sx, sy, sz = start; ex, ey, ez = end; dx, dy, dz = ex - sx, ey - sy, ez - sz; L = math.sqrt(dx * dx + dy * dy + dz * dz)
    rot = (0, math.acos(dz / L), math.atan2(dy, dx))
    body = L - 0.35
    cyl(m, r, body, (sx + dx * body / 2 / L, sy + dy * body / 2 / L, sz + dz * body / 2 / L), rot)
    bpy.ops.mesh.primitive_cone_add(radius1=r * 2.6, radius2=0, depth=0.4, location=(ex - dx * 0.2 / L, ey - dy * 0.2 / L, ez - dz * 0.2 / L), rotation=rot, vertices=32); obj(m)


def start(res=(900, 900)):
    b3d.reset(res, 48); b3d.lights(8)

def sph(m, r, loc, sc=(1, 1, 1), seg=48):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=seg, ring_count=seg // 2); o = obj(m); o.scale = sc; return o


def glass_cup(x=0, r=0.75, h=2.0, fill=0.75, wcol=(0.4, 0.7, 1.0)):
    g = M('glass', (0.85, 0.93, 1.0), 0.05, alpha=0.18); w = M('water' + str(x), wcol, 0.1, alpha=0.5)
    cyl(g, r, h, (x, 0, h / 2), v=64); cyl(w, r * 0.94, h * fill, (x, 0, h * fill / 2 + 0.02), v=64)
    return g, w


def snowday():
    start((1000, 760))
    snow = M('snow', (0.95, 0.97, 1.0), 0.6, coat=0); house = M('house', (0.75, 0.45, 0.35), 0.6, coat=0); roof = M('roof', (0.3, 0.35, 0.5), 0.5)
    win = M('win', (1.0, 0.85, 0.4), 0.3, emit=(1.0, 0.75, 0.3)); flake = M('flake', (1, 1, 1), 0.4, coat=0, emit=(0.4, 0.45, 0.55)); tree = M('tree', (0.2, 0.45, 0.3), 0.6, coat=0)
    box(snow, (5.0, 2.4, 0.2), (0, 0, 0.1), bev=0.08)
    for x in (-1.6, 0.0, 1.6):
        box(house, (1.0, 0.9, 0.9), (x, 0.3, 0.65), bev=0.03)
        bpy.ops.mesh.primitive_cone_add(radius1=0.8, depth=0.6, location=(x, 0.3, 1.4), vertices=4, rotation=(0, 0, math.pi / 4)); obj(roof, False)
        bpy.ops.mesh.primitive_cone_add(radius1=0.82, depth=0.2, location=(x, 0.3, 1.62), vertices=4, rotation=(0, 0, math.pi / 4)); obj(snow, False)
        box(win, (0.3, 0.05, 0.3), (x, -0.16, 0.7), bev=0.02)
    for x in (-2.3, 2.3): bpy.ops.mesh.primitive_cone_add(radius1=0.4, depth=1.2, location=(x, -0.3, 0.8), vertices=12); obj(tree)
    import random; r = random.Random(5)
    for i in range(60): sph(flake, 0.04, (r.uniform(-2.6, 2.6), r.uniform(-1.0, 0.0), r.uniform(0.4, 2.6)), seg=8)
    b3d.stack_camera((0, 0, 1.2), 5.6, az=0, el=8); b3d.render(f'{OUT}/snowday.png')


def coldphone():
    start((900, 860))
    snow = M('snow', (0.95, 0.97, 1.0), 0.6, coat=0); phone = M('phone', (0.12, 0.12, 0.14), 0.3); screen = M('screen', (0.08, 0.1, 0.16), 0.2)
    red = M('red', (0.95, 0.25, 0.2), 0.3, emit=(0.9, 0.2, 0.15)); frame = M('bat', (0.85, 0.87, 0.9), 0.3); flake = M('flake', (1, 1, 1), 0.4, coat=0, emit=(0.4, 0.45, 0.55))
    sph(snow, 1.6, (0, 0.3, -0.9), (1.6, 1.0, 0.7))
    box(phone, (1.0, 0.12, 1.9), (0, 0, 1.1), (math.radians(-12), 0, 0), bev=0.1); box(screen, (0.88, 0.02, 1.75), (0, -0.08, 1.1), (math.radians(-12), 0, 0), bev=0.05)
    box(frame, (0.5, 0.03, 0.22), (0, -0.12, 1.2), (math.radians(-12), 0, 0), bev=0.02); box(screen, (0.44, 0.03, 0.16), (0, -0.13, 1.2), (math.radians(-12), 0, 0), bev=0.01)
    box(red, (0.08, 0.03, 0.14), (-0.17, -0.15, 1.2), (math.radians(-12), 0, 0), bev=0.01); box(frame, (0.05, 0.03, 0.1), (0.28, -0.12, 1.2), (math.radians(-12), 0, 0), bev=0.01)
    import random; r = random.Random(9)
    for i in range(30): sph(flake, 0.04, (r.uniform(-1.4, 1.4), r.uniform(-0.6, 0.2), r.uniform(0.3, 2.4)), seg=8)
    b3d.stack_camera((0, 0, 1.1), 3.8, az=0, el=6); b3d.render(f'{OUT}/coldphone.png')


def eggs():
    start((1000, 760))
    carton = M('carton', (0.78, 0.72, 0.62), 0.8, coat=0); brown = M('brown', (0.72, 0.45, 0.28), 0.6, coat=0); white = M('white', (0.97, 0.96, 0.93), 0.5, coat=0)
    box(carton, (3.4, 1.4, 0.3), (0, 0, 0.15), bev=0.05)
    for i in range(6):
        for j in range(2):
            x, y = -1.35 + 0.54 * i, -0.3 + 0.6 * j
            cyl(carton, 0.24, 0.1, (x, y, 0.33))
            sph(brown if (i + j) % 2 == 0 else white, 0.24, (x, y, 0.62), (1, 1, 1.3))
    b3d.stack_camera((0, 0, 0.4), 4.2, az=0, el=38); b3d.render(f'{OUT}/eggs.png')


ALL = {'snowday': snowday, 'coldphone': coldphone, 'eggs': eggs}
for k in sys.argv[1:]: ALL[k]()
print('ok')
