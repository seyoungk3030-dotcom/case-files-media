"""Sprites for loop-018..020 (everyday-science questions). Usage: python3 -I scene3d.py <name ...>"""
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


def thaw():
    start((1000, 760))
    meat = M('meat', (0.75, 0.2, 0.2), 0.5); fat = M('fat', (0.98, 0.9, 0.85), 0.5); frost = M('frost', (0.92, 0.97, 1.0), 0.6, coat=0)
    plate = M('plate', (0.95, 0.95, 0.95), 0.3); bowl = M('bowl', (0.45, 0.6, 0.75), 0.3); water = M('w', (0.45, 0.72, 1.0), 0.05, alpha=0.5)
    bag = M('bag', (0.9, 0.95, 1.0), 0.05, alpha=0.3); zip_ = M('zip', P['coral'], 0.3)
    cyl(plate, 1.0, 0.08, (-1.3, 0, 0.04), v=64)
    sph(meat, 0.6, (-1.3, 0, 0.25), (1.2, 0.85, 0.3)); sph(fat, 0.15, (-1.85, 0.1, 0.25), (0.6, 1.8, 0.8))
    for i in range(14): sph(frost, 0.05, (-1.8 + 0.08 * i, -0.4 + 0.06 * (i % 5), 0.42), seg=8)
    bpy.ops.mesh.primitive_cylinder_add(radius=1.05, depth=0.8, location=(1.2, 0, 0.4), vertices=64); o = obj(bowl)
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='DESELECT'); bpy.ops.object.mode_set(mode='OBJECT')
    for p in o.data.polygons: p.select = p.center.z > 0.39
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.delete(type='FACE'); bpy.ops.object.mode_set(mode='OBJECT')
    o.modifiers.new('s', 'SOLIDIFY').thickness = 0.05
    sph(meat, 0.55, (1.2, 0, 0.62), (1.1, 0.8, 0.25)); sph(bag, 0.7, (1.2, 0, 0.64), (1.1, 0.85, 0.32)); box(zip_, (0.08, 1.2, 0.08), (1.95, 0, 0.5), bev=0.02)
    cyl(water, 1.0, 0.62, (1.2, 0, 0.34), v=64)
    b3d.stack_camera((0, 0, 0.3), 5.0, az=0, el=35); b3d.render(f'{OUT}/thaw.png')


def knives():
    start((1000, 760))
    board = M('board', (0.75, 0.55, 0.33), 0.5); steel = M('steel', (0.85, 0.87, 0.9), 0.15, metal=0.9); dull = M('dull', (0.55, 0.55, 0.55), 0.7, metal=0.4)
    handle = M('handle', (0.35, 0.2, 0.12), 0.5); tom = M('tomato', (0.9, 0.15, 0.1), 0.25, coat=0.8); leaf = M('leaf', (0.2, 0.6, 0.2), 0.5)
    box(board, (3.8, 2.2, 0.18), (0, 0, 0.09), bev=0.05)
    sph(tom, 0.45, (0, 0.3, 0.6), (1, 1, 0.85)); sph(leaf, 0.12, (0, 0.3, 1.0), (1.4, 1.4, 0.3), 12)
    for y, m in ((-0.45, steel), (-0.8, dull)):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(-0.3, y, 0.22)); o = obj(m, False); o.scale = (1.6, 0.28, 0.03)
        bpy.ops.mesh.primitive_cube_add(size=1, location=(-1.1, y - 0.0, 0.22), rotation=(0, 0, math.radians(45))); o = obj(m, False); o.scale = (0.2, 0.2, 0.03)
        box(handle, (0.8, 0.18, 0.14), (0.95, y, 0.25), bev=0.05)
    for k in range(5): box(board, (0.06, 0.06, 0.05), (-1.1 + 0.3 * k, -0.95, 0.22), bev=0.01)   # nicks on the dull blade edge
    b3d.stack_camera((0, -0.2, 0.3), 3.8, az=0, el=45); b3d.render(f'{OUT}/knives.png')


def remote():
    start((1000, 760))
    body = M('remote', (0.12, 0.12, 0.14), 0.5); btn = M('btn', (0.6, 0.62, 0.66), 0.4); red = M('red', P['coral'], 0.3)
    led = M('led', (0.6, 0.2, 0.9), 0.2, emit=(0.45, 0.12, 0.7)); phone = M('phone', (0.1, 0.1, 0.12), 0.3); screen = M('screen', (0.08, 0.1, 0.16), 0.2)
    box(body, (0.55, 2.0, 0.18), (-1.3, 0, 0.2), (0, 0, math.radians(-70)), bev=0.08)
    for k in range(6):
        x, y = -1.3 + 0.32 * (k // 2) * math.sin(math.radians(70)) - 0.1, 0.32 * (k // 2) * math.cos(math.radians(70)) - 0.1 + 0.2 * (k % 2)
        cyl(btn, 0.07, 0.05, (x - 0.2, y, 0.31), v=16)
    cyl(red, 0.1, 0.05, (-1.75, -0.2, 0.31), v=16)
    cyl(led, 0.05, 0.08, (-0.38, 0.33, 0.2), (0, math.pi / 2, math.radians(20)), v=16)
    box(phone, (0.9, 0.1, 1.8), (1.2, 0.3, 1.0), (0, 0, math.radians(-15)), bev=0.08)
    box(screen, (0.8, 0.02, 1.65), (1.18, 0.24, 1.0), (0, 0, math.radians(-15)), bev=0.04)
    cyl(btn, 0.12, 0.03, (1.32, 0.33, 1.75), (math.pi / 2, 0, math.radians(-15)), v=24)   # camera lens on the phone's back
    b3d.stack_camera((0, 0, 0.6), 4.2, az=-10, el=20); b3d.render(f'{OUT}/remote.png')


ALL = {'thaw': thaw, 'knives': knives, 'remote': remote}
for k in sys.argv[1:]: ALL[k]()
print('ok')
