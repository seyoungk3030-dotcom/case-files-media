"""Sprites for test-006 (everyday-science questions). Usage: python3 -I scene3d.py <name ...>"""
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


def rainbow():
    start((1000, 760))
    ground = M('ground', (0.35, 0.65, 0.35), 0.7, coat=0); sun = M('sun', (1.0, 0.8, 0.3), 0.3, emit=(1.0, 0.75, 0.25))
    body = M('body', (0.3, 0.35, 0.55), 0.5); head_ = M('head', (0.98, 0.76, 0.6), 0.5); q = M('q', (0.95, 0.95, 0.98), 0.4)
    box(ground, (6.0, 2.4, 0.1), (0, 0, -0.05), bev=0.05)
    cyl(body, 0.22, 0.9, (0, 0, 0.45)); sph(head_, 0.2, (0, 0, 1.08))
    sph(sun, 0.4, (-2.4, 0, 2.6))
    for k, x in enumerate((1.8, 0, -1.8)):  # three "?" spots where the rainbow could be: right, overhead, left
        bpy.ops.object.text_add(location=(x if k != 1 else 0.0, 0, 2.6 if k == 1 else 1.4)); t = bpy.context.object
        t.data.body = '?'; t.data.size = 0.7; t.data.align_x = 'CENTER'; t.data.extrude = 0.05; t.rotation_euler = (math.pi / 2, 0, 0); t.data.materials.append(q)
    b3d.stack_camera((0, 0, 1.3), 6.0, az=0, el=3); b3d.render(f'{OUT}/rainbow.png')


def burn():
    start((900, 860))
    tap = M('tap', (0.8, 0.82, 0.86), 0.2, metal=0.8); water = M('w', (0.55, 0.8, 1.0), 0.05, alpha=0.5, emit=(0.2, 0.35, 0.5)); skin = M('skin', (0.98, 0.76, 0.6), 0.5)
    red = M('burnmark', (0.95, 0.35, 0.3), 0.5); sink = M('sink', (0.92, 0.93, 0.95), 0.3)
    box(sink, (2.6, 1.8, 0.2), (0, 0, 0.1), bev=0.08)
    cyl(tap, 0.12, 1.4, (0, 0.6, 0.9)); cyl(tap, 0.1, 0.9, (0, 0.2, 1.55), (math.pi / 2, 0, 0)); cyl(tap, 0.11, 0.15, (0, -0.25, 1.5))
    cyl(water, 0.07, 0.75, (0, -0.25, 1.05), v=24)
    sph(skin, 0.45, (0.1, -0.25, 0.55), (1.5, 0.75, 0.32))
    for k in range(4): cyl(skin, 0.09, 0.6, (-0.55 - 0.0 * k, -0.45 + 0.13 * k, 0.55), (0, math.pi / 2, 0), 16)
    sph(red, 0.15, (0.05, -0.27, 0.68), (1.4, 1, 0.3), 16)
    b3d.stack_camera((0, 0, 0.8), 3.6, az=20, el=22); b3d.render(f'{OUT}/burn.png')


def wall():
    start((1000, 760))
    earth = M('earth', (0.2, 0.45, 0.9), 0.4); land = M('land', (0.55, 0.6, 0.35), 0.7, coat=0); sat = M('sat', (0.85, 0.86, 0.9), 0.3, metal=0.6)
    panel = M('panel', (0.2, 0.35, 0.75), 0.3, metal=0.3)
    sph(earth, 1.6, (0, 1.0, 0.0)); sph(land, 0.9, (0.3, 0.1, 0.95), (1.4, 0.5, 0.6))
    box(sat, (0.35, 0.35, 0.35), (1.6, -0.6, 1.9), bev=0.04)
    for s in (-1, 1): box(panel, (0.7, 0.04, 0.3), (1.6 + s * 0.55, -0.6, 1.9), bev=0.01)
    b3d.stack_camera((0.3, 0, 0.9), 5.0, az=0, el=15); b3d.render(f'{OUT}/wall.png')


def pencil():
    start((1000, 760))
    wood = M('wood', (0.98, 0.78, 0.2), 0.5); tipw = M('tipw', (0.95, 0.82, 0.6), 0.6, coat=0); lead = M('lead', (0.12, 0.12, 0.14), 0.4, metal=0.3)
    gem = M('gem', (0.45, 0.75, 1.0), 0.05, alpha=0.8, emit=(0.15, 0.3, 0.5)); paper = M('paper', (0.3, 0.32, 0.38), 0.6, coat=0)
    box(paper, (3.6, 2.2, 0.05), (0, 0, 0.0), bev=0.02)
    cyl(wood, 0.16, 2.2, (-0.4, 0, 0.2), (0, math.pi / 2, 0), 6)
    bpy.ops.mesh.primitive_cone_add(radius1=0.16, radius2=0.04, depth=0.45, location=(0.93, 0, 0.2), rotation=(0, math.pi / 2, 0), vertices=6); obj(tipw, False)
    bpy.ops.mesh.primitive_cone_add(radius1=0.04, radius2=0.0, depth=0.12, location=(1.21, 0, 0.2), rotation=(0, math.pi / 2, 0), vertices=16); obj(lead)
    for k in range(4): cyl(lead, 0.015, 0.5, (0.9 + 0.12 * k, -0.6, 0.03), (0, math.pi / 2, 0.3), 8)
    bpy.ops.mesh.primitive_cone_add(radius1=0.35, radius2=0.0, depth=0.4, location=(-0.6, -0.65, 0.25), rotation=(math.pi, 0, 0), vertices=8); obj(gem, False)
    bpy.ops.mesh.primitive_cone_add(radius1=0.35, radius2=0.22, depth=0.12, location=(-0.6, -0.65, 0.51), vertices=8); obj(gem, False)
    b3d.stack_camera((0.1, -0.2, 0.2), 3.6, az=0, el=40); b3d.render(f'{OUT}/pencil.png')


def prune():
    start((1000, 760))
    tub = M('tub', (0.95, 0.96, 0.98), 0.3); water = M('w', (0.55, 0.8, 1.0), 0.05, alpha=0.45); skin = M('skin', (0.98, 0.72, 0.58), 0.6, coat=0)
    duck = M('duck', (1.0, 0.85, 0.15), 0.3); beak = M('beak', P['coral'], 0.3)
    box(tub, (3.4, 2.0, 0.6), (0, 0, 0.3), bev=0.15); cyl(water, 1.0, 0.04, (0, 0, 0.62), v=6).scale = (1.55, 0.85, 1)
    for k in range(4):
        x = -0.6 + 0.3 * k; cyl(skin, 0.12, 0.9, (x, -0.1, 1.0)); sph(skin, 0.12, (x, -0.1, 1.45))
        for j in range(5): bpy.ops.mesh.primitive_torus_add(major_radius=0.12, minor_radius=0.012, location=(x, -0.1, 1.15 + 0.06 * j)); obj(skin)
    sph(skin, 0.45, (-0.15, -0.1, 0.55), (1.3, 0.6, 0.6))
    sph(duck, 0.25, (1.0, 0.2, 0.75), (1.2, 1, 0.8)); sph(duck, 0.15, (1.18, 0.2, 1.0)); sph(beak, 0.07, (1.32, 0.2, 0.98), (1.5, 1, 0.6), 12)
    b3d.stack_camera((0.1, 0, 0.9), 3.8, az=0, el=15); b3d.render(f'{OUT}/prune.png')


ALL = {'rainbow': rainbow, 'burn': burn, 'wall': wall, 'pencil': pencil, 'prune': prune}
for k in sys.argv[1:]: ALL[k]()
print('ok')
