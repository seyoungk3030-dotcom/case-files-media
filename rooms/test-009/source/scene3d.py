"""Sprites for test-009. Usage: python3 -I scene3d.py <name ...>"""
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


def label(m, txt, loc, size, rot=(math.pi / 2, 0, 0)):
    bpy.ops.object.text_add(location=loc); t = bpy.context.object
    t.data.body = txt; t.data.size = size; t.data.align_x = 'CENTER'; t.data.align_y = 'CENTER'; t.data.extrude = 0.03; t.rotation_euler = rot; t.data.materials.append(m)



def stars():
    start((1000, 760))
    ground = M('ground', (0.15, 0.2, 0.3), 0.7, coat=0); star = M('star', (1, 0.95, 0.8), 0.3, coat=0, emit=(1.0, 0.9, 0.6)); air = M('air', (0.55, 0.7, 0.95), 0.2, alpha=0.25)
    tree = M('tree', (0.12, 0.25, 0.2), 0.6, coat=0)
    sph(ground, 3.0, (0, 0, -2.6), (1.4, 0.6, 1.0))
    for x in (-2.2, 2.0): bpy.ops.mesh.primitive_cone_add(radius1=0.35, depth=1.1, location=(x, -0.2, 0.75), vertices=12); obj(tree)
    import random; r = random.Random(11)
    for i in range(26):
        s = r.uniform(0.03, 0.08); sph(star, s, (r.uniform(-2.8, 2.8), 0.6, r.uniform(1.2, 3.2)), seg=12)
    for z in (1.0, 1.35):
        bpy.ops.mesh.primitive_torus_add(major_radius=2.4, minor_radius=0.025, location=(0, 0.2, z - 1.6), rotation=(math.pi / 2, 0, 0)); o = obj(air); o.scale = (1.4, 1, 1)
    b3d.stack_camera((0, 0, 1.7), 5.4, az=0, el=4); b3d.render(f'{OUT}/stars.png')


def banana():
    start((900, 900))
    stem = M('stem', (0.35, 0.55, 0.25), 0.5, coat=0); leaf = M('leaf', (0.25, 0.6, 0.3), 0.5, coat=0); fruit = M('fruit', (0.98, 0.82, 0.2), 0.4); soil = M('soil', (0.45, 0.32, 0.22), 0.8, coat=0)
    box(soil, (3.0, 2.0, 0.25), (0, 0, 0.12), bev=0.08)
    cyl(stem, 0.22, 2.4, (0, 0, 1.4))
    for i in range(5):
        a = i * 2 * math.pi / 5
        o = sph(leaf, 0.5, (0.8 * math.cos(a), 0.8 * math.sin(a), 2.8), (2.0, 0.6, 0.08)); o.rotation_euler = (0, math.radians(-25), a)
    for j in range(3):
        for k in range(4):
            a = k * math.pi / 2 + j * 0.4
            o = sph(fruit, 0.08, (0.32 * math.cos(a), 0.32 * math.sin(a) - 0.0, 1.9 - j * 0.22), (1, 1, 3.2)); o.rotation_euler = (math.radians(-25) * math.sin(a), math.radians(25) * math.cos(a), 0)
    b3d.stack_camera((0, 0, 1.6), 4.8, az=-10, el=12); b3d.render(f'{OUT}/banana.png')


def blood():
    start((900, 860))
    skin = M('skin', (0.93, 0.75, 0.62), 0.5, coat=0); vein = M('vein', (0.35, 0.45, 0.75), 0.4, coat=0); red = M('red', (0.75, 0.05, 0.08), 0.15)
    glass = M('glass', (0.85, 0.93, 1.0), 0.05, alpha=0.2); cap = M('cap', (0.5, 0.2, 0.7), 0.4)
    o = cyl(skin, 0.55, 3.6, (0, 0.3, 0.6), (0, math.pi / 2, 0))
    for dz, dy in ((0.12, -0.25), (-0.1, -0.24)):
        cyl(vein, 0.05, 3.2, (0, dy, 0.6 + dz), (0, math.pi / 2, 0.06 * (1 if dz > 0 else -1)))
    cyl(glass, 0.22, 1.6, (1.0, -0.6, 1.9)); cyl(red, 0.2, 1.1, (1.0, -0.6, 1.65)); cyl(cap, 0.24, 0.25, (1.0, -0.6, 2.8))
    b3d.stack_camera((0, 0, 1.2), 4.4, az=0, el=14); b3d.render(f'{OUT}/blood.png')


def goldfish():
    start((900, 880))
    glass = M('glass', (0.85, 0.93, 1.0), 0.05, alpha=0.08); water = M('water', (0.4, 0.7, 1.0), 0.1, alpha=0.12); fish = M('fish', (0.95, 0.25, 0.0), 0.3, emit=(0.5, 0.1, 0.0))
    eye = M('eye', (0.05, 0.05, 0.05), 0.2); table = M('table', (0.55, 0.38, 0.25), 0.5); pebble = M('pebble', (0.6, 0.6, 0.65), 0.6, coat=0)
    box(table, (3.4, 2.4, 0.2), (0, 0, 0.1), bev=0.05)
    sph(glass, 1.15, (0, 0, 1.3)); sph(water, 1.08, (0, 0, 1.22), (1, 1, 0.85))
    import random; r = random.Random(6)
    for i in range(20): sph(pebble, 0.1, (r.uniform(-0.6, 0.6), r.uniform(-0.5, 0.5), 0.35), seg=10)
    sph(fish, 0.3, (0, -0.1, 1.3), (1.4, 0.7, 0.9))
    bpy.ops.mesh.primitive_cone_add(radius1=0.3, depth=0.4, location=(-0.55, -0.1, 1.3), rotation=(0, math.pi / 2, 0), vertices=24); o = obj(fish); o.scale = (1, 0.3, 1)
    sph(eye, 0.05, (0.3, -0.28, 1.38), seg=12)
    b3d.stack_camera((0, 0, 1.3), 4.2, az=0, el=8); b3d.render(f'{OUT}/goldfish.png')


def penguin():
    start((900, 880))
    black = M('black', (0.08, 0.09, 0.12), 0.4); white = M('white', (0.97, 0.97, 0.97), 0.4, coat=0); beak = M('beak', (0.98, 0.6, 0.15), 0.4)
    ice = M('ice', (0.85, 0.93, 1.0), 0.3, coat=0); eye = M('eye', (0.02, 0.02, 0.02), 0.2)
    box(ice, (3.2, 2.2, 0.3), (0, 0, 0.15), bev=0.1)
    sph(black, 0.6, (0, 0, 1.1), (1, 0.9, 1.35)); sph(white, 0.5, (0, -0.2, 1.0), (1, 0.8, 1.3))
    sph(black, 0.4, (0, 0, 2.05)); sph(white, 0.12, (-0.15, -0.3, 2.12), seg=16); sph(white, 0.12, (0.15, -0.3, 2.12), seg=16)
    sph(eye, 0.05, (-0.15, -0.4, 2.13), seg=12); sph(eye, 0.05, (0.15, -0.4, 2.13), seg=12)
    bpy.ops.mesh.primitive_cone_add(radius1=0.1, depth=0.3, location=(0, -0.48, 1.98), rotation=(math.pi / 2, 0, 0), vertices=16); obj(beak)
    for s in (-1, 1):
        o = sph(black, 0.18, (s * 0.62, 0, 1.1), (0.4, 0.6, 1.6)); o.rotation_euler = (0, math.radians(15 * s), 0)
        sph(beak, 0.16, (s * 0.25, -0.15, 0.36), (1, 1.6, 0.35))
    b3d.stack_camera((0, 0, 1.2), 4.0, az=-15, el=8); b3d.render(f'{OUT}/penguin.png')


ALL = {'stars': stars, 'banana': banana, 'blood': blood, 'goldfish': goldfish, 'penguin': penguin}
for k in sys.argv[1:]: ALL[k]()
print('ok')
