"""Sprites for loop-015..017 (everyday-science questions). Usage: python3 -I scene3d.py <name ...>"""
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
    b3d.reset(res, 48); b3d.lights(4)

def sph(m, r, loc, sc=(1, 1, 1), seg=48):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=seg, ring_count=seg // 2); o = obj(m); o.scale = sc; return o


def glass_cup(x=0, r=0.75, h=2.0, fill=0.75, wcol=(0.4, 0.7, 1.0)):
    g = M('glass', (0.85, 0.93, 1.0), 0.05, alpha=0.18); w = M('water' + str(x), wcol, 0.1, alpha=0.5)
    cyl(g, r, h, (x, 0, h / 2), v=64); cyl(w, r * 0.94, h * fill, (x, 0, h * fill / 2 + 0.02), v=64)
    return g, w


def sweat():
    start((800, 900))
    g, w = glass_cup(0, 0.75, 2.1, 0.75, (0.55, 0.8, 1.0)); ice = M('ice', (0.88, 0.96, 1.0), 0.05, alpha=0.55, emit=(0.2, 0.3, 0.4))
    drop = M('drop', (0.75, 0.9, 1.0), 0.02, alpha=0.55); table = M('table', (0.55, 0.38, 0.25), 0.5)
    box(table, (3.4, 2.4, 0.12), (0, 0, -0.06), bev=0.03)
    for i, (x, y, z, r) in enumerate(((-0.2, 0.1, 1.35, 0.5), (0.25, -0.15, 1.45, 0.3), (0.0, 0.2, 1.05, 0.9))):
        box(ice, (0.42, 0.42, 0.42), (x, y, z), (0.3 * i, r, 0.5 * i), 0.07)
    import random; rnd = random.Random(7)
    for i in range(70):                       # beads of water on the outside of the glass
        a = rnd.uniform(-math.pi, math.pi); z = rnd.uniform(0.15, 1.55)
        sph(drop, 0.045 + 0.02 * (i % 3), (0.77 * math.cos(a), 0.77 * math.sin(a), z), (0.6, 0.6, 1.0), 12)
    for x, y in ((0.55, -0.6), (-0.4, -0.75)): sph(drop, 0.12, (x, y, 0.01), (1.6, 1.2, 0.12), 16)
    b3d.stack_camera((0, 0, 1.0), 3.6, az=0, el=12); b3d.render(f'{OUT}/sweat.png')


def keyspark():
    start((1000, 800))
    door = M('door', (0.55, 0.36, 0.24), 0.5); knob = M('knob', (0.85, 0.75, 0.45), 0.15, metal=0.9); skin = M('skin', (0.98, 0.76, 0.6), 0.5)
    key = M('key', (0.8, 0.82, 0.86), 0.2, metal=0.8); spark = M('spark', (0.5, 0.8, 1.0), 0.2, emit=(0.6, 0.85, 1.0)); sleeve = M('sleeve', (0.25, 0.35, 0.6), 0.6)
    box(door, (0.2, 3.0, 4.0), (0.9, 0, 2.0), bev=0.03)
    cyl(knob, 0.08, 0.35, (0.62, -0.8, 1.9), (0, math.pi / 2, 0)); sph(knob, 0.24, (0.42, -0.8, 1.9), (0.7, 1, 1))
    cyl(sleeve, 0.32, 1.8, (-1.9, -0.8, 1.75), (0, math.radians(95), 0))
    sph(skin, 0.38, (-0.85, -0.8, 1.8), (1.2, 0.8, 0.75))
    for k in range(3): sph(skin, 0.09, (-0.55, -0.62 + 0.1 * k, 1.68), (1.6, 1, 1))
    cyl(key, 0.03, 0.55, (-0.3, -0.8, 1.9), (0, math.pi / 2, 0)); bpy.ops.mesh.primitive_torus_add(major_radius=0.13, minor_radius=0.03, location=(-0.62, -0.95, 1.9), rotation=(math.pi / 2, 0, 0)); obj(key)
    for d in (0.22, 0.34): box(key, (0.05, 0.03, 0.1), (-0.3 + d - 0.1, -0.8, 1.83), bev=0.01)
    pts = [(-0.02, -0.8, 1.9), (0.05, -0.85, 1.96), (0.1, -0.76, 1.86), (0.17, -0.82, 1.92)]
    for a, b in zip(pts, pts[1:]):
        dx, dy, dz = (b[i] - a[i] for i in range(3)); L = math.sqrt(dx * dx + dy * dy + dz * dz)
        cyl(spark, 0.018, L, tuple((a[i] + b[i]) / 2 for i in range(3)), (0, math.acos(dz / L), math.atan2(dy, dx)), 12)
    for i in range(6):
        a = math.pi * i / 3; sph(spark, 0.025, (0.1 + 0.12 * math.cos(a), -0.8 + 0.12 * math.sin(a) * 0.3, 1.9 + 0.12 * math.sin(a)), seg=8)
    b3d.stack_camera((-0.4, -0.8, 1.9), 3.4, az=-20, el=10); b3d.render(f'{OUT}/keyspark.png')


def potato():
    start((1000, 760))
    board = M('board', (0.75, 0.55, 0.33), 0.5); pot = M('potato', (0.42, 0.27, 0.13), 0.75, coat=0); green = M('green', (0.3, 0.55, 0.1), 0.6, coat=0)
    sprout = M('sprout', (0.85, 0.78, 0.6), 0.6, coat=0); flesh = M('flesh', (0.98, 0.92, 0.68), 0.6, coat=0); dot = M('eye', (0.4, 0.28, 0.18), 0.7, coat=0)
    box(board, (3.8, 2.2, 0.18), (0, 0, 0.09), bev=0.05)
    sph(pot, 0.62, (-1.1, 0.25, 0.65), (1.35, 1.0, 0.8)); sph(pot, 0.5, (1.25, 0.45, 0.58), (1.3, 1.0, 0.8))
    sph(pot, 0.6, (0.1, -0.25, 0.68), (1.35, 1.0, 0.82))
    sph(green, 0.42, (0.42, -0.42, 0.72), (1.1, 0.95, 0.85))          # green patch on one side
    for i, (x, y, z, rz) in enumerate(((0.55, -0.45, 1.05, 0.3), (0.0, -0.05, 1.15, -0.2), (0.75, -0.05, 0.95, 0.9))):
        cyl(sprout, 0.035, 0.38, (x, y, z + 0.12), (math.radians(25), 0, rz), 12); sph(sprout, 0.05, (x, y - 0.08, z + 0.3), seg=12)
    for x, y, z in ((-1.4, 0.0, 0.95), (-0.8, 0.5, 0.95), (1.45, 0.2, 0.85)): sph(dot, 0.04, (x, y, z), seg=8)
    cyl(flesh, 0.42, 0.08, (1.2, -0.55, 0.23), v=48); cyl(green, 0.42, 0.02, (1.2, -0.55, 0.28), v=48); cyl(flesh, 0.33, 0.03, (1.2, -0.55, 0.29), v=48)
    b3d.stack_camera((0, 0, 0.6), 4.2, az=0, el=30); b3d.render(f'{OUT}/potato.png')


ALL = {'sweat': sweat, 'keyspark': keyspark, 'potato': potato}
for k in sys.argv[1:]: ALL[k]()
print('ok')
