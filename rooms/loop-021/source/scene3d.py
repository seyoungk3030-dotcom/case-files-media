"""Sprites for loop-021..023 (everyday-science questions). Usage: python3 -I scene3d.py <name ...>"""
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


def pipe():
    start((900, 860))
    wall = M('wall', (0.55, 0.58, 0.65), 0.6, coat=0); tap = M('tap', (0.8, 0.82, 0.86), 0.2, metal=0.8); water = M('w', (0.55, 0.8, 1.0), 0.05, alpha=0.55, emit=(0.2, 0.35, 0.5))
    snow = M('snow', (0.9, 0.96, 1.0), 0.5, coat=0, emit=(0.3, 0.4, 0.5)); basin = M('basin', (0.92, 0.93, 0.95), 0.3); frost = M('frost', (0.92, 0.97, 1.0), 0.6, coat=0)
    box(wall, (3.0, 0.2, 3.4), (0, 0.6, 1.7), bev=0.05)
    cyl(tap, 0.12, 1.0, (0, 0.3, 2.3), (math.pi / 2, 0, 0)); cyl(tap, 0.11, 0.2, (0, -0.15, 2.2)); cyl(tap, 0.2, 0.08, (0, 0.05, 2.55), v=6)
    cyl(water, 0.025, 1.45, (0, -0.15, 1.4), v=16)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.7, location=(0, -0.15, 0.7), segments=48, ring_count=24); o = obj(basin); o.scale = (1.2, 0.9, 0.5)
    for i in range(6):
        a = math.pi * i / 3
        for c in ((-1.0, 2.9), (1.05, 1.3)): box(snow, (0.45, 0.04, 0.04), (c[0], 0.45, c[1]), (0, a, 0), 0.01)
    for i in range(10): sph(frost, 0.05, (-1.3 + 0.28 * i, 0.47, 3.3), seg=8)
    b3d.stack_camera((0, 0, 1.6), 4.2, az=0, el=8); b3d.render(f'{OUT}/pipe.png')


def petbottle():
    start((900, 860))
    wall = M('fz', (0.88, 0.92, 0.97), 0.3); ice = M('ice', (0.7, 0.88, 1.0), 0.1, alpha=0.75, emit=(0.15, 0.25, 0.35)); cap = M('cap', (0.2, 0.5, 0.95), 0.3)
    frost = M('frost', (0.95, 0.98, 1.0), 0.5, coat=0, emit=(0.3, 0.4, 0.5)); label = M('label', P['coral'], 0.4)
    box(wall, (2.8, 2.0, 0.15), (0, 0, 0.07)); box(wall, (2.8, 0.15, 2.8), (0, 1.0, 1.4)); box(wall, (0.15, 2.0, 2.8), (-1.4, 0, 1.4)); box(wall, (0.15, 2.0, 2.8), (1.4, 0, 1.4))
    o = sph(ice, 0.55, (0, 0, 1.0), (1, 1, 1.6)); cyl(ice, 0.2, 0.35, (0, 0, 1.95)); cyl(cap, 0.22, 0.15, (0, 0, 2.18))
    cyl(label, 0.56, 0.35, (0, 0, 1.05), v=64)
    for i in range(12): sph(frost, 0.06, (-1.2 + 0.22 * i, 0.85, 2.7), seg=8)
    b3d.stack_camera((0, 0, 1.3), 3.8, az=0, el=12); b3d.render(f'{OUT}/petbottle.png')


def tangerine():
    start((1000, 760))
    peel = M('peel', (1.0, 0.5, 0.05), 0.45); leaf = M('leaf', (0.2, 0.55, 0.2), 0.5); skin = M('skin', (1.0, 0.78, 0.42), 0.55, coat=0)
    box_ = M('box', (0.75, 0.58, 0.38), 0.6, coat=0)
    box(box_, (2.0, 1.4, 0.5), (-0.9, 0.2, 0.25), bev=0.04)
    for i, (x, y) in enumerate(((-1.4, -0.1), (-0.9, 0.0), (-0.4, -0.1), (-1.2, 0.45), (-0.7, 0.5), (-0.3, 0.4), (-0.9, 0.25))):
        z = 0.7 if i < 6 else 0.95; sph(peel, 0.3, (x, y, z), (1, 1, 0.85)); sph(leaf, 0.06, (x, y, z + 0.27), (1.4, 0.7, 0.3), 12)
    sph(skin, 0.55, (1.2, -0.1, 0.35), (1.2, 1.0, 0.3))
    for k in range(4): cyl(skin, 0.1, 0.65, (1.3 + 0.0, -0.45 + 0.19 * k, 0.35), (0, math.pi / 2, 0), 16).location.x = 1.85
    cyl(skin, 0.11, 0.55, (0.75, -0.6, 0.35), (0, math.pi / 2, math.radians(-40)), 16)
    sph(peel, 0.3, (2.4, -0.6, 0.3), (1, 1, 0.85))
    b3d.stack_camera((0.5, 0, 0.5), 4.4, az=0, el=40); b3d.render(f'{OUT}/tangerine.png')


ALL = {'pipe': pipe, 'petbottle': petbottle, 'tangerine': tangerine}
for k in sys.argv[1:]: ALL[k]()
print('ok')
