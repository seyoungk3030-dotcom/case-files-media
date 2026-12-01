"""Sprites for 일상 물리 테스트 2탄 (faucet stream, 100-won coin + magnet, peeled vs unpeeled tangerine, office chair spin, microwave ice vs water). Usage: python3 -I scene3d.py <name|all>"""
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


def faucet():
    start((900, 980))
    steel = M('steel', (0.85, 0.87, 0.9), 0.2, metal=0.6); water = M('water', (0.45, 0.75, 1.0), 0.05, alpha=0.75, emit=(0.15, 0.35, 0.6))
    sink = M('sink', (0.92, 0.93, 0.95), 0.3)
    cyl(steel, 0.18, 2.6, (-0.9, 0, 3.0), (0, 0, 0)); cyl(steel, 0.16, 1.2, (-0.35, 0, 4.2), (0, math.radians(90), 0))
    cyl(steel, 0.17, 0.25, (0.2, 0, 4.1))
    cyl(water, 0.11, 0.7, (0.2, 0, 3.62))   # only the first part of the stream: the question asks what happens lower down
    box(sink, (2.6, 1.6, 0.5), (-0.2, 0, 1.55), bev=0.12); cyl(steel, 0.12, 0.05, (0.2, 0, 1.82))
    b3d.stack_camera((-0.2, 0, 2.9), 4.2, az=0, el=12); b3d.render(f'{OUT}/faucet.png')


def coin():
    start((900, 760))
    cu = M('cupronickel', (0.82, 0.82, 0.8), 0.25, metal=0.85); red = M('red', (0.9, 0.15, 0.12), 0.35); blu = M('blue', (0.15, 0.35, 0.9), 0.35)
    tab = M('tab', (0.55, 0.36, 0.22), 0.6)
    cyl(cu, 0.62, 0.1, (0.9, 0, 0.15)); box(tab, (4.2, 2.2, 0.1), (0, 0.3, 0.0), bev=0.02)
    # horseshoe magnet hovering above-left of the coin
    for i in range(13):
        a = math.pi * i / 12; x, z = -0.9 + 0.55 * math.cos(a), 1.6 + 0.55 * math.sin(a)
        bpy.ops.mesh.primitive_cube_add(size=1, location=(x, 0, z), rotation=(0, -a, 0)); o = obj(red if i < 7 else blu, False); o.scale = (0.32, 0.38, 0.17)
    box(red, (0.32, 0.38, 0.7), (-0.35, 0, 1.25)); box(blu, (0.32, 0.38, 0.7), (-1.45, 0, 1.25))
    b3d.stack_camera((0, 0, 0.9), 4.0, az=0, el=22); b3d.render(f'{OUT}/coin.png')


def orange():
    start((900, 820))
    glass = M('glass', (0.8, 0.9, 1.0), 0.05, alpha=0.25, coat=1.0); water = M('w', (0.4, 0.7, 1.0), 0.1, alpha=0.4)
    peel = M('peel', (0.95, 0.3, 0.02), 0.45); flesh = M('flesh', (1.0, 0.68, 0.3), 0.6, coat=0.1)
    for x, m in ((-1.15, peel), (1.15, flesh)):
        cyl(glass, 0.95, 2.4, (x, 0, 1.2), v=64); cyl(water, 0.9, 1.9, (x, 0, 1.0), v=64)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.5, location=(x, 0, 3.15), segments=48, ring_count=24); o = obj(m); o.scale = (1, 1, 0.82)
    for i in range(8):     # segment lines on the peeled one
        a = math.pi * i / 8
        bpy.ops.mesh.primitive_torus_add(major_radius=0.48, minor_radius=0.012, location=(1.15, 0, 3.15), rotation=(math.pi / 2, 0, a)); obj(peel)
    b3d.stack_camera((0, 0, 1.9), 4.6, az=0, el=10); b3d.render(f'{OUT}/orange.png')


def chair():
    start((900, 980))
    blk = M('black', (0.12, 0.13, 0.16), 0.5); seat = M('seat', (0.2, 0.45, 0.85), 0.5); skin = M('skin', (0.98, 0.76, 0.6), 0.5)
    shirt = M('shirt', (0.95, 0.6, 0.2), 0.5); arr = M('arr', P['coral'], 0.3)
    for i in range(5):
        a = 2 * math.pi * i / 5; cyl(blk, 0.06, 1.1, (0.55 * math.cos(a), 0.55 * math.sin(a), 0.25), (0, math.radians(90), a))
    cyl(blk, 0.08, 1.2, (0, 0, 0.85)); cyl(seat, 0.75, 0.2, (0, 0, 1.5), v=64); box(seat, (1.2, 0.18, 1.1), (0, 0.65, 2.2), bev=0.08)
    cyl(shirt, 0.42, 1.3, (0, 0, 2.3)); bpy.ops.mesh.primitive_uv_sphere_add(radius=0.33, location=(0, 0, 3.25)); obj(skin)
    for s in (-1, 1):
        cyl(shirt, 0.11, 1.4, (s * 1.05, 0, 2.75), (0, math.radians(90), 0)); bpy.ops.mesh.primitive_uv_sphere_add(radius=0.14, location=(s * 1.8, 0, 2.75)); obj(skin)
        arrow(arr, (s * 1.7, -0.3, 2.35), (s * 0.75, -0.3, 2.35), 0.05)
    for i in range(20):   # spin ring around the base
        a = math.radians(20 + 14 * i); bpy.ops.mesh.primitive_uv_sphere_add(radius=0.05, location=(1.0 * math.cos(a), 1.0 * math.sin(a) * 0.3, 1.2)); obj(arr)
    b3d.stack_camera((0, 0, 1.9), 4.8, az=0, el=12); b3d.render(f'{OUT}/chair.png')


def microwave():
    start((900, 760))
    body = M('body', (0.88, 0.89, 0.92), 0.35); dark = M('door', (0.05, 0.06, 0.08), 0.1, coat=1.0)
    glass = M('bowl', (0.8, 0.9, 1.0), 0.05, alpha=0.3); ice = M('ice', (0.8, 0.92, 1.0), 0.05, alpha=0.7, emit=(0.2, 0.3, 0.45)); water = M('water', (0.35, 0.65, 1.0), 0.1, alpha=0.6)
    box(body, (3.4, 2.0, 1.9), (0, 0.4, 1.0), bev=0.12); box(dark, (2.2, 0.05, 1.4), (-0.4, -0.62, 1.0), bev=0.05)
    box(dark, (0.6, 0.05, 1.4), (1.2, -0.62, 1.0), bev=0.05)
    for x, m in ((-0.95, ice), (0.15, water)):
        cyl(glass, 0.42, 0.55, (x, -0.95, 0.3), v=48)
        if m is ice:
            for dx, dy, dz in ((-0.12, 0, 0.35), (0.14, 0.05, 0.38), (0, -0.1, 0.6)): box(ice, (0.24, 0.24, 0.24), (x + dx, -0.95 + dy, dz), (0.2, 0.3, 0.1), bev=0.04)
        else: cyl(water, 0.38, 0.4, (x, -0.95, 0.25), v=48)
    b3d.stack_camera((-0.2, -0.3, 0.9), 4.2, az=0, el=14); b3d.render(f'{OUT}/microwave.png')


if __name__ == '__main__':
    names = ['faucet', 'coin', 'orange', 'chair', 'microwave'] if sys.argv[-1] in ('all', __file__) else [sys.argv[-1]]
    for n in names: globals()[n]()
    print('ok')
