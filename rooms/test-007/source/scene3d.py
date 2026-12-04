"""Sprites for test-007 (everyday-science questions). Usage: python3 -I scene3d.py <name ...>"""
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


def underwater():
    start((1000, 760))
    water = M('w', (0.25, 0.55, 0.9), 0.1, alpha=0.5); wave = M('wave', (0.9, 0.95, 1.0), 0.3, emit=(0.5, 0.6, 0.8)); bell = M('bell', (0.95, 0.75, 0.2), 0.2, metal=0.8)
    skin = M('skin', (0.98, 0.76, 0.6), 0.5); suit = M('suit', P['coral'], 0.4)
    box(water, (5.0, 1.6, 2.6), (0, 0, 1.3), bev=0.05)
    bpy.ops.mesh.primitive_cone_add(radius1=0.3, radius2=0.12, depth=0.45, location=(-1.8, 0, 1.3)); obj(bell)
    for k in range(4): bpy.ops.mesh.primitive_torus_add(major_radius=0.35 + 0.35 * k, minor_radius=0.025, location=(-1.8, -0.1, 1.3), rotation=(math.pi / 2, 0, 0)); obj(wave)
    sph(suit, 0.3, (1.6, 0, 1.2), (1.6, 0.8, 0.7)); sph(skin, 0.2, (2.2, 0, 1.3))
    b3d.stack_camera((0, 0, 1.3), 5.4, az=0, el=5); b3d.render(f'{OUT}/underwater.png')


def scale():
    start((1000, 760))
    steel = M('steel', (0.75, 0.77, 0.82), 0.3, metal=0.7); iron = M('iron', (0.25, 0.26, 0.3), 0.4, metal=0.6); bag = M('bag', (0.95, 0.93, 0.88), 0.7, coat=0)
    feather = M('feather', (0.98, 0.98, 1.0), 0.6, coat=0); ink = M('ink', (0.1, 0.1, 0.12), 0.5); tag = M('tag', (0.98, 0.98, 0.98), 0.5)
    table = M('table', (0.6, 0.42, 0.28), 0.5); box(table, (4.2, 1.6, 0.15), (0, 0, 0.92), bev=0.04)
    for x in (-1.5, 1.5): cyl(steel, 0.6, 0.05, (x, 0, 1.02))
    box(iron, (0.6, 0.5, 0.5), (-1.5, 0, 1.28), bev=0.05); label(tag, '1kg', (-1.5, -0.26, 1.28), 0.22)
    sph(bag, 0.5, (1.5, 0, 1.45), (1.1, 1.0, 0.9)); label(ink, '1kg', (1.5, -0.47, 1.4), 0.22)
    for k in range(4): sph(feather, 0.18, (1.2 + 0.2 * k, -0.1, 1.95 + 0.05 * (k % 2)), (0.4, 0.15, 1.2), 16).rotation_euler = (0, 0.4 * k - 0.6, 0)
    b3d.stack_camera((0, 0, 1.4), 4.8, az=0, el=14); b3d.render(f'{OUT}/scale.png')


def soap():
    start((1000, 760))
    dish = M('dish', (0.95, 0.95, 0.97), 0.3); oil = M('oil', (1.0, 0.75, 0.15), 0.05, alpha=0.8, emit=(0.5, 0.35, 0.05)); bar = M('soap', (0.55, 0.85, 0.75), 0.3)
    foam = M('foam', (1, 1, 1), 0.5, coat=0, alpha=0.85)
    cyl(dish, 1.2, 0.12, (-0.6, 0, 0.06), v=64)
    for i in range(7): a = 2.39 * i; r = 0.2 + 0.11 * i; sph(oil, 0.14, (-0.6 + r * math.cos(a), r * math.sin(a), 0.14), (1.3, 1.1, 0.25), 24)
    box(bar, (0.9, 0.55, 0.3), (1.3, 0, 0.17), bev=0.12)
    for i in range(10): sph(foam, 0.08 + 0.03 * (i % 3), (0.95 + 0.08 * i, -0.1 + 0.06 * (i % 3), 0.38), seg=16)
    b3d.stack_camera((0.2, 0, 0.2), 3.8, az=0, el=38); b3d.render(f'{OUT}/soap.png')


def sea():
    start((1000, 760))
    land = M('land', (0.4, 0.62, 0.32), 0.7, coat=0); rock = M('rock', (0.5, 0.48, 0.45), 0.8, coat=0); river = M('river', (0.45, 0.72, 1.0), 0.1, emit=(0.15, 0.3, 0.5))
    ocean = M('ocean', (0.15, 0.4, 0.8), 0.1, emit=(0.05, 0.15, 0.35)); salt = M('salt', (1, 1, 1), 0.4, coat=0)
    box(land, (3.0, 2.4, 0.3), (-1.2, 0, 0.15), bev=0.05); box(ocean, (2.6, 2.4, 0.2), (1.6, 0, 0.1), bev=0.05)
    for x, y in ((-2.2, 0.7), (-1.7, -0.8), (-2.4, -0.2)): bpy.ops.mesh.primitive_cone_add(radius1=0.45, depth=0.9, location=(x, y, 0.7), vertices=6); obj(rock, False)
    pts = [(-2.6 + 0.15 * i, 0.4 * math.sin(i * 0.5), 0.31) for i in range(18)]
    for a, b in zip(pts, pts[1:]): box(river, (0.22, 0.32, 0.02), ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 0.31), (0, 0, math.atan2(b[1] - a[1], b[0] - a[0])), 0.01)
    for i in range(16): box(salt, (0.06, 0.06, 0.06), (-2.0 + 0.2 * i, 0.4 * math.sin(i * 0.75) + 0.08, 0.4), (i, i, 0), 0.01)
    b3d.stack_camera((0, 0, 0.3), 5.2, az=0, el=40); b3d.render(f'{OUT}/sea.png')


def lightning():
    start((900, 860))
    tower = M('tower', (0.7, 0.72, 0.78), 0.3, metal=0.6); bolt = M('bolt', (1.0, 0.95, 0.5), 0.2, emit=(1.0, 0.9, 0.4)); cloud = M('cloud', (0.35, 0.38, 0.48), 0.7, coat=0)
    ground = M('ground', (0.3, 0.5, 0.3), 0.7, coat=0)
    box(ground, (3.0, 1.6, 0.1), (0, 0, -0.05), bev=0.03)
    for k in range(5): cyl(tower, 0.25 - 0.04 * k, 0.6, (0, 0, 0.3 + 0.6 * k), v=8)
    cyl(tower, 0.02, 0.5, (0, 0, 3.25))
    for x in (-0.9, -0.3, 0.3, 0.9): sph(cloud, 0.55, (x, 0.3, 4.6), (1.2, 0.8, 0.6), 24)
    for off in (-0.25, 0.25):
        pts = [(off * 4, 0, 4.2), (off * 2.5 + 0.2, 0, 3.95), (off * 2 - 0.1, 0, 3.75), (0, 0, 3.5)]
        for a, b in zip(pts, pts[1:]):
            dx, dz = b[0] - a[0], b[2] - a[2]; L = math.hypot(dx, dz)
            cyl(bolt, 0.035, L, ((a[0] + b[0]) / 2, 0, (a[2] + b[2]) / 2), (0, math.atan2(dx, dz), 0), 12)
    b3d.stack_camera((0, 0, 2.3), 6.0, az=0, el=4); b3d.render(f'{OUT}/lightning.png')


ALL = {'underwater': underwater, 'scale': scale, 'soap': soap, 'sea': sea, 'lightning': lightning}
for k in sys.argv[1:]: ALL[k]()
print('ok')
