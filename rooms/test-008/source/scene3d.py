"""Sprites for test-008 (everyday-science questions). Usage: python3 -I scene3d.py <name ...>"""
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


def cola():
    start((1000, 760))
    glass = M('pet', (0.35, 0.18, 0.1), 0.05, alpha=0.85); cap = M('cap', (0.9, 0.15, 0.12), 0.3); label = M('label', (0.9, 0.15, 0.12), 0.4)
    ice = M('ice', (0.75, 0.9, 1.0), 0.1, alpha=0.7, emit=(0.15, 0.25, 0.35)); sun = M('sun', (1.0, 0.8, 0.3), 0.3, emit=(1.0, 0.75, 0.25)); table = M('table', (0.6, 0.42, 0.28), 0.5)
    box(table, (4.0, 1.6, 0.12), (0, 0, -0.06), bev=0.03)
    for x in (-1.0, 1.0):
        cyl(glass, 0.38, 1.4, (x, 0, 0.7)); bpy.ops.mesh.primitive_cone_add(radius1=0.38, radius2=0.13, depth=0.4, location=(x, 0, 1.6)); obj(glass)
        cyl(cap, 0.15, 0.15, (x, 0, 1.87)); cyl(label, 0.39, 0.4, (x, 0, 0.75))
    for k in range(5): box(ice, (0.3, 0.3, 0.3), (-1.6 + 0.3 * (k % 3), -0.45 + 0.15 * (k // 3), 0.15 + 0.12 * (k // 3)), (k, k, 0), 0.05)
    sph(sun, 0.3, (1.8, 0.2, 1.9))
    b3d.stack_camera((0, 0, 0.9), 4.4, az=0, el=8); b3d.render(f'{OUT}/cola.png')


def spacecandle():
    start((900, 860))
    wax = M('wax', (0.98, 0.92, 0.8), 0.5, coat=0); wick = M('wick', (0.1, 0.1, 0.1), 0.6); star = M('star', (0.9, 0.95, 1.0), 0.3, emit=(0.9, 0.95, 1.0))
    q = M('q', (0.95, 0.95, 0.98), 0.4); hull = M('hull', (0.7, 0.72, 0.78), 0.3, metal=0.6)
    box(hull, (2.6, 1.0, 0.15), (0, 0, 0.07), bev=0.05)
    cyl(wax, 0.25, 1.2, (0, 0, 0.75)); cyl(wick, 0.02, 0.2, (0, 0, 1.45))
    label(q, '?', (0, 0, 1.95), 0.7)
    import random; r = random.Random(4)
    for i in range(18): bpy.ops.mesh.primitive_ico_sphere_add(radius=0.04 + 0.03 * r.random(), subdivisions=1, location=(r.uniform(-1.6, 1.6), 0.6, r.uniform(0.4, 2.8))); obj(star, False)
    b3d.stack_camera((0, 0, 1.3), 4.0, az=0, el=3); b3d.render(f'{OUT}/spacecandle.png')


def tooth():
    start((1000, 760))
    enamel = M('enamel', (0.98, 0.97, 0.93), 0.25, coat=0.8); bone = M('bone', (0.92, 0.86, 0.72), 0.6, coat=0); nail = M('nail', (0.98, 0.78, 0.72), 0.3)
    sph(enamel, 0.45, (-1.4, 0, 1.0), (1, 0.9, 0.8))
    for s in (-1, 1): bpy.ops.mesh.primitive_cone_add(radius1=0.18, radius2=0.04, depth=0.8, location=(-1.4 + 0.18 * s, 0, 0.45), rotation=(math.pi, 0, 0.15 * s)); obj(enamel)
    cyl(bone, 0.13, 1.6, (0.2, 0, 0.8), (0, math.radians(80), 0)); sph(bone, 0.26, (-0.55, 0, 0.67), (1, 1, 0.9)); sph(bone, 0.26, (0.95, 0, 0.93), (1, 1, 0.9))
    sph(nail, 0.35, (1.8, 0, 0.7), (1, 0.15, 1.2))
    b3d.stack_camera((0.1, 0, 0.8), 4.4, az=0, el=8); b3d.render(f'{OUT}/tooth.png')


def mirror():
    start((900, 860))
    frame = M('frame', (0.5, 0.35, 0.22), 0.5); glass = M('mirror', (0.85, 0.88, 0.9), 0.02, metal=1.0); q = M('q', (0.95, 0.95, 0.98), 0.4)
    box(frame, (1.8, 0.15, 2.4), (0, 0.05, 1.3), bev=0.05); box(glass, (1.55, 0.05, 2.15), (0, -0.03, 1.3), bev=0.01)
    label(q, '?', (0, -0.1, 1.3), 0.9)
    b3d.stack_camera((0, 0, 1.3), 3.8, az=-25, el=5); b3d.render(f'{OUT}/mirror.png')


def catcake():
    start((1000, 760))
    fur = M('fur', (0.95, 0.6, 0.3), 0.7, coat=0); white = M('fw', (0.98, 0.96, 0.92), 0.7, coat=0); dark = M('eye', (0.08, 0.08, 0.1), 0.3); pink = M('nose', (0.95, 0.5, 0.55), 0.4)
    cake = M('cake', (0.95, 0.82, 0.6), 0.6, coat=0); cream = M('cream', (1, 0.97, 0.95), 0.5, coat=0); berry = M('berry', (0.9, 0.12, 0.15), 0.3)
    sph(fur, 0.7, (-0.9, 0, 0.7), (1.1, 1, 0.95))
    for s in (-1, 1):
        bpy.ops.mesh.primitive_cone_add(radius1=0.22, depth=0.45, location=(-0.9 + 0.42 * s, 0.05, 1.45), rotation=(0, 0.35 * s, 0), vertices=3); obj(fur, False)
        sph(dark, 0.08, (-0.9 + 0.25 * s, -0.62, 0.85), seg=16)
    sph(white, 0.25, (-0.9, -0.58, 0.55), (1.2, 0.6, 0.8)); sph(pink, 0.06, (-0.9, -0.74, 0.66), seg=12)
    cyl(cake, 0.55, 0.6, (1.0, 0, 0.3)); cyl(cream, 0.57, 0.12, (1.0, 0, 0.65)); sph(berry, 0.12, (1.0, 0, 0.82))
    b3d.stack_camera((0, 0, 0.8), 4.0, az=0, el=12); b3d.render(f'{OUT}/catcake.png')


ALL = {'cola': cola, 'spacecandle': spacecandle, 'tooth': tooth, 'mirror': mirror, 'catcake': catcake}
for k in sys.argv[1:]: ALL[k]()
print('ok')
