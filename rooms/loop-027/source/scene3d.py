"""Sprites for loop-027..030 (winter / year-end everyday science). Usage: python3 -I scene3d.py <name ...>"""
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


def windshield():
    start((1000, 780))
    dash = M('dash', (0.16, 0.16, 0.18), 0.6, coat=0); fog = M('fog', (0.9, 0.93, 0.97), 0.7, alpha=0.75, coat=0)
    clear = M('clear', (0.55, 0.7, 0.85), 0.1, alpha=0.35); wheel = M('wheel', (0.1, 0.1, 0.11), 0.5); vent = M('vent', (0.3, 0.3, 0.33), 0.4)
    snow = M('snow', (0.95, 0.97, 1.0), 0.6, coat=0)
    box(dash, (4.4, 1.2, 0.5), (0, 0.4, 0.25), bev=0.15)
    for x in (-1.2, -0.4, 0.4, 1.2): box(vent, (0.5, 0.08, 0.14), (x, -0.22, 0.42), bev=0.03)
    box(fog, (4.4, 0.06, 1.9), (0, 1.1, 1.45), (math.radians(-28), 0, 0), bev=0.04)
    import random; r = random.Random(3)
    for i in range(40): sph(clear, r.uniform(0.04, 0.09), (r.uniform(-2.0, 2.0), 0.88 + r.uniform(-0.02, 0.02), r.uniform(0.7, 2.2)), (1, 0.3, 1.3), seg=12)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.62, minor_radius=0.07, location=(-1.1, -0.35, 0.9), rotation=(math.radians(70), 0, 0)); obj(wheel)
    box(snow, (4.6, 0.3, 0.12), (0, 1.55, 2.32), (math.radians(-28), 0, 0), bev=0.05)
    b3d.stack_camera((0, 0.3, 1.1), 5.2, az=0, el=6); b3d.render(f'{OUT}/windshield.png')


def pole():
    start((900, 860))
    metal = M('metal', (0.6, 0.62, 0.66), 0.25, metal=0.9); frost = M('frost', (0.92, 0.96, 1.0), 0.5, alpha=0.7, coat=0); snow = M('snow', (0.95, 0.97, 1.0), 0.6, coat=0)
    tongue = M('tongue', (0.92, 0.45, 0.5), 0.35); flake = M('flake', (1, 1, 1), 0.4, coat=0, emit=(0.4, 0.45, 0.55)); warn = M('warn', (0.95, 0.75, 0.2), 0.4)
    box(snow, (3.6, 2.2, 0.3), (0, 0, 0.15), bev=0.1)
    cyl(metal, 0.16, 3.0, (0, 0.2, 1.8)); cyl(frost, 0.175, 1.2, (0, 0.2, 1.6))
    cyl(metal, 0.12, 2.6, (0, 0.2, 3.2), (0, math.pi / 2, 0))
    sph(tongue, 0.22, (-0.32, -0.05, 1.7), (1.3, 0.45, 0.8))
    import random; r = random.Random(9)
    for i in range(30): sph(flake, 0.035, (r.uniform(-1.6, 1.6), r.uniform(-0.6, 0.2), r.uniform(0.4, 3.0)), seg=8)
    b3d.stack_camera((0, 0, 1.7), 4.6, az=-20, el=6); b3d.render(f'{OUT}/pole.png')


def saltice():
    start((1000, 760))
    road = M('road', (0.35, 0.36, 0.4), 0.8, coat=0); ice = M('ice', (0.75, 0.88, 1.0), 0.05, alpha=0.55); salt = M('salt', (0.98, 0.98, 0.98), 0.4, coat=0)
    bag = M('bag', (0.25, 0.45, 0.8), 0.5); scoop = M('scoop', (0.95, 0.75, 0.2), 0.4); water = M('water', (0.5, 0.7, 0.95), 0.05, alpha=0.4)
    box(road, (5.0, 2.6, 0.2), (0, 0, 0.1), bev=0.05)
    box(ice, (3.6, 1.8, 0.08), (-0.2, 0, 0.24), bev=0.03)
    import random; r = random.Random(4)
    for i in range(70):
        x, y = r.uniform(-1.2, 0.6), r.uniform(-0.6, 0.6); sph(salt, 0.035, (x, y, 0.3), seg=8)
    sph(water, 0.6, (-0.3, 0, 0.28), (1.4, 0.9, 0.04), seg=24)
    box(bag, (0.9, 0.6, 1.2), (2.0, 0.3, 0.8), bev=0.12); box(salt, (0.7, 0.62, 0.3), (2.0, 0.3, 0.9), bev=0.05)
    b3d.stack_camera((0.2, 0, 0.4), 5.0, az=0, el=34); b3d.render(f'{OUT}/saltice.png')


def tapcan():
    start((900, 880))
    can = M('can', (0.85, 0.15, 0.18), 0.25, metal=0.6); top = M('top', (0.8, 0.82, 0.85), 0.2, metal=0.9); skin = M('skin', (0.85, 0.55, 0.42), 0.5, coat=0)
    table = M('table', (0.55, 0.38, 0.25), 0.5); fizz = M('fizz', (1, 1, 1), 0.3, coat=0, emit=(0.5, 0.5, 0.5)); gold = M('gold', (0.95, 0.8, 0.3), 0.3, emit=(0.6, 0.45, 0.1))
    box(table, (3.4, 2.4, 0.2), (0, 0, 0.1), bev=0.05)
    cyl(can, 0.5, 1.8, (0, 0, 1.1), v=64); cyl(top, 0.47, 0.08, (0, 0, 2.03), v=64); box(top, (0.3, 0.12, 0.03), (0.12, 0, 2.08), bev=0.02)
    box(gold, (0.9, 0.02, 0.18), (0, -0.5, 1.2), bev=0.01)
    for dx in (-0.55, -0.7):
        bpy.ops.mesh.primitive_torus_add(major_radius=abs(dx) * 0.5, minor_radius=0.02, location=(-0.2, 0, 2.2), rotation=(0, 0, 0)); obj(fizz)
    import random; r = random.Random(2)
    for i in range(18):
        a = r.uniform(0, 6.28); sph(gold, 0.04, (1.2 * math.cos(a) * r.uniform(0.6, 1), -0.2, 1.2 + 1.0 * math.sin(a) * r.uniform(0.6, 1)), seg=8)
    b3d.stack_camera((0, 0, 1.3), 4.4, az=0, el=8); b3d.render(f'{OUT}/tapcan.png')


ALL = {'windshield': windshield, 'pole': pole, 'saltice': saltice, 'tapcan': tapcan}
for k in sys.argv[1:]: ALL[k]()
print('ok')
