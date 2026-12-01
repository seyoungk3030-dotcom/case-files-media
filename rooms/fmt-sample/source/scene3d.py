"""Sprites for the two new-format samples (10 s loop + 5-question test). Usage: python3 -I scene3d.py <name|all>"""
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


def paper():
    start((900, 820))
    wood = M('wood', (0.55, 0.33, 0.16), 0.5); pap = M('paper', (0.95, 0.95, 0.92), 0.6, coat=0); blue = M('air', (0.25, 0.65, 1.0), 0.2, alpha=0.85)
    clip = M('clip', P['coral'], 0.3)
    cyl(wood, 0.07, 3.4, (0, 0, 3.0), (0, math.radians(90), 0))
    for x in (-0.42, 0.42):
        bpy.ops.mesh.primitive_plane_add(size=1, location=(x, 0, 1.75), rotation=(0, math.radians(90), 0)); o = obj(pap, False); o.scale = (2.5, 1.6, 1)
        box(clip, (0.12, 0.28, 0.2), (x, 0, 3.0))
    arrow(blue, (0, -0.2, -0.9), (0, -0.2, 1.1), 0.08)
    b3d.stack_camera((0, 0, 1.3), 5.2, az=-18, el=10); b3d.render(f'{OUT}/paper.png')


def spoon():
    start((900, 900))
    steel = M('steel', (0.88, 0.9, 0.94), 0.18, metal=0.45, coat=0.8)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(0, 0, 2.2), segments=64, ring_count=32); o = obj(steel); o.scale = (0.7, 0.3, 0.95)
    box(steel, (0.16, 0.08, 2.0), (0, 0.12, 0.6), bev=0.07)
    bpy.ops.object.select_all(action='SELECT')
    for o in bpy.context.selected_objects:
        if o.type == 'MESH': o.rotation_euler[2] += math.radians(35)
    b3d.camera((0, 0, 1.7), 9, 1.9, 50); b3d.render(f'{OUT}/spoon.png')


def balloon():
    start((900, 900))
    steel = M('tap', (0.78, 0.8, 0.85), 0.25, metal=0.3); water = M('water', (0.45, 0.75, 1.0), 0.05, alpha=0.6)
    red = M('balloon', P['coral'], 0.15, coat=1.0)
    cyl(steel, 0.16, 1.6, (-0.8, 0, 3.6), (0, math.radians(90), 0)); cyl(steel, 0.16, 0.5, (0, 0, 3.4))
    cyl(steel, 0.2, 0.9, (-1.6, 0, 3.6))
    cyl(water, 0.05, 2.9, (0, 0, 1.75))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.75, location=(1.35, 0, 1.9), segments=64, ring_count=32); o = obj(red); o.scale = (0.9, 0.9, 1.12)
    bpy.ops.mesh.primitive_cone_add(radius1=0.12, radius2=0.03, depth=0.25, location=(1.35, 0, 0.95), rotation=(math.radians(180), 0, 0)); obj(red)
    b3d.camera((0, 0, 2.1), 11, 2.4, 50); b3d.render(f'{OUT}/balloon.png')


def train():
    start((1000, 800))
    body = M('car', P['mint'], 0.25); dark = M('dark', P['dark'], 0.4); win = M('win', (0.7, 0.85, 1.0), 0.05, alpha=0.5)
    ball = M('ball', P['amber'], 0.2); arr = M('arr', (1, 0.85, 0.3), 0.2)
    box(body, (4.2, 1.5, 1.6), (0, 0, 1.2), bev=0.12); box(dark, (4.3, 1.55, 0.18), (0, 0, 2.05), bev=0.06)
    for x in (-1.4, -0.45, 0.5, 1.45): box(win, (0.7, 1.56, 0.6), (x, 0, 1.45), bev=0.05)
    for x in (-1.4, 1.4):
        for y in (-0.7, 0.7): cyl(dark, 0.32, 0.18, (x, y, 0.35), (math.radians(90), 0, 0))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.28, location=(0, 0, 3.2)); obj(ball)
    arrow(arr, (2.6, 0, 0.9), (3.9, 0, 0.9), 0.07)
    b3d.camera((0.3, 0, 1.6), 13, 2.6, 50); b3d.render(f'{OUT}/train.png')


def chairs():
    start((1000, 800))
    steel = M('steel', (0.5, 0.54, 0.6), 0.2, metal=0.8); wood = M('wood', (0.62, 0.38, 0.18), 0.45)
    for x, m in ((-1.5, steel), (1.5, wood)):
        box(m, (1.4, 1.3, 0.12), (x, 0, 1.3), bev=0.03); box(m, (1.4, 0.12, 1.3), (x, 0.6, 2.0), bev=0.03)
        for dx in (-0.6, 0.6):
            for dy in (-0.55, 0.55): box(m, (0.1, 0.1, 1.25), (x + dx, dy, 0.63), bev=0.02)
    b3d.camera((0, 0, 1.3), 13, 3.4, 50); b3d.render(f'{OUT}/chairs.png')


def straw():
    start((800, 900))
    glass = M('glass', (0.85, 0.93, 1.0), 0.05, alpha=0.18); water = M('water', (0.35, 0.65, 1.0), 0.1, alpha=0.55)
    st = M('straw', P['coral'], 0.3); skin = M('skin', (0.85, 0.5, 0.4), 0.55, coat=0.0)
    bpy.ops.mesh.primitive_cone_add(radius1=0.7, radius2=0.85, depth=2.2, location=(0, 0, 1.1), vertices=64); obj(glass)
    bpy.ops.mesh.primitive_cone_add(radius1=0.66, radius2=0.78, depth=1.5, location=(0, 0, 0.8), vertices=64); obj(water)
    cyl(st, 0.07, 3.2, (0.25, 0, 2.2), (0, math.radians(8), 0))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.22, location=(0.47, 0, 3.85)); o = obj(skin); o.scale = (1.2, 1, 0.75)
    b3d.camera((0, 0, 1.9), 10, 2.6, 50); b3d.render(f'{OUT}/straw.png')


ALL = dict(paper=paper, spoon=spoon, balloon=balloon, train=train, chairs=chairs, straw=straw)
for k in (ALL if sys.argv[1] == 'all' else sys.argv[1:]): ALL[k]()
print('ok')
