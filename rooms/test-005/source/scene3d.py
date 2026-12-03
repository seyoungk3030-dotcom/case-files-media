"""Sprites for test-005 (everyday-science questions). Usage: python3 -I scene3d.py <name ...>"""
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


def sky():
    start((1000, 760))
    hill = M('hill', (0.35, 0.7, 0.35), 0.7, coat=0); sun = M('sun', (1.0, 0.85, 0.3), 0.3, emit=(1.0, 0.8, 0.3))
    blue = M('ray', (0.55, 0.8, 1.0), 0.3, emit=(0.5, 0.75, 1.0)); red = M('rayr', (1.0, 0.4, 0.3), 0.3, emit=(0.9, 0.3, 0.2)); cloud = M('cloud', (0.97, 0.98, 1.0), 0.6, coat=0)
    skyb = M('skyb', (0.3, 0.55, 0.95), 0.6, coat=0, emit=(0.15, 0.3, 0.6))
    box(skyb, (6.0, 0.1, 4.4), (0, 1.6, 2.0), bev=0.3)
    sph(hill, 3.0, (0, 0, -2.2), (1.6, 1.0, 0.9))
    sph(sun, 0.6, (2.4, 1.0, 3.2))
    for i in range(14):        # scattered blue dots everywhere, red goes straight
        a = 2.39 * i; sph(blue, 0.09, (-2.6 + 0.35 * i, 0.5, 1.6 + 1.6 * abs(math.sin(a))), seg=12)
    for k in range(3): sph(red, 0.06, (1.9 - 0.5 * k, 0.8, 2.9 - 0.45 * k), seg=12)
    for x, z in ((-1.8, 3.4), (-0.6, 3.6)):
        for d in (-0.35, 0, 0.35): sph(cloud, 0.35, (x + d, 0.6, z + (0.1 if d == 0 else 0)), (1.2, 0.8, 0.8), 24)
    b3d.stack_camera((0, 0, 1.9), 6.2, az=0, el=2); b3d.render(f'{OUT}/sky.png')


def blanket():
    start((1000, 760))
    ice = M('ice', (0.55, 0.8, 1.0), 0.15, alpha=0.85); wool = M('wool', (0.95, 0.45, 0.35), 0.8, coat=0)
    tray = M('tray', (0.85, 0.86, 0.9), 0.3, metal=0.4); drop = M('drop', (0.5, 0.8, 1.0), 0.05, alpha=0.6)
    for x in (-1.2, 1.2): box(tray, (1.8, 1.4, 0.1), (x, 0, 0.05), bev=0.03)
    box(ice, (0.9, 0.9, 0.9), (-1.2, 0, 0.55), bev=0.12)
    o = sph(wool, 0.9, (1.2, 0, 0.62), (1.0, 0.9, 0.62))       # blanket draped over the right cube
    box(wool, (1.7, 1.3, 0.12), (1.2, 0, 0.16), bev=0.05)
    for k in range(3): sph(drop, 0.1, (-1.6 + 0.4 * k, -0.6, 0.11), (1.6, 1.2, 0.2), 16)
    b3d.stack_camera((0, 0, 0.5), 4.4, az=0, el=18); b3d.render(f'{OUT}/blanket.png')


def planewin():
    start((800, 900))
    wall = M('wall', (0.55, 0.56, 0.6), 0.5, coat=0); frame = M('frame', (0.75, 0.76, 0.78), 0.4); glass = M('glass', (0.55, 0.75, 1.0), 0.05, alpha=0.5, emit=(0.3, 0.5, 0.8))
    hole = M('hole', (0.05, 0.05, 0.08), 0.5); cl = M('cloud', (1, 1, 1), 0.6, coat=0); ring = M('ring', P['coral'], 0.3, emit=(0.9, 0.3, 0.2))
    box(wall, (3.0, 0.2, 3.6), (0, 0.2, 1.8), bev=0.05)
    sph(frame, 1.0, (0, 0, 1.8), (0.85, 0.12, 1.25)); sph(glass, 0.82, (0, -0.1, 1.8), (0.8, 0.04, 1.15))
    for x, z in ((-0.3, 2.2), (0.2, 1.4)): sph(cl, 0.22, (x, -0.13, z), (1.5, 0.1, 0.8), 16)
    cyl(hole, 0.045, 0.05, (0, -0.15, 1.05), (math.pi / 2, 0, 0), 24)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.16, minor_radius=0.02, location=(0, -0.17, 1.05), rotation=(math.pi / 2, 0, 0)); obj(ring)
    b3d.stack_camera((0, 0, 1.7), 3.6, az=0, el=0); b3d.render(f'{OUT}/planewin.png')


def nearstar():
    start((1000, 760))
    sun = M('sun', (1.0, 0.75, 0.2), 0.3, emit=(1.0, 0.7, 0.2)); star = M('star', (0.85, 0.9, 1.0), 0.3, emit=(0.9, 0.95, 1.0))
    earth = M('earth', (0.25, 0.55, 0.95), 0.4); land = M('land', (0.35, 0.75, 0.35), 0.6, coat=0)
    sph(sun, 1.1, (-2.2, 0, 1.6)); sph(earth, 0.45, (0.4, 0, 1.4)); sph(land, 0.2, (0.3, -0.33, 1.55), (1.2, 0.5, 0.8), 16)
    for i, (x, z, r) in enumerate(((2.0, 2.6, 0.12), (2.7, 1.2, 0.1), (1.6, 0.4, 0.08), (3.1, 2.2, 0.14), (2.4, 0.8, 0.07))):
        bpy.ops.mesh.primitive_ico_sphere_add(radius=r, subdivisions=1, location=(x, 0, z)); obj(star, False)
    b3d.stack_camera((0.3, 0, 1.5), 6.0, az=0, el=0); b3d.render(f'{OUT}/nearstar.png')


def boil():
    start((800, 900))
    bub = M('bub', (0.95, 0.98, 1.0), 0.1, alpha=0.6, emit=(0.4, 0.5, 0.6))
    flame = M('flame', (0.3, 0.55, 1.0), 0.3, emit=(0.3, 0.55, 1.0)); stove = M('stove', (0.2, 0.2, 0.24), 0.5)
    cyl(stove, 1.0, 0.25, (0, 0, 0.12))
    for i in range(12):
        a = 2 * math.pi * i / 12; bpy.ops.mesh.primitive_cone_add(radius1=0.07, depth=0.25, location=(0.5 * math.cos(a), 0.5 * math.sin(a), 0.35)); obj(flame)
    g = M('glass', (0.85, 0.93, 1.0), 0.05, alpha=0.18); w = M('water', (0.45, 0.7, 1.0), 0.1, alpha=0.4)
    cyl(g, 0.85, 1.9, (0, 0, 1.45), v=64); cyl(w, 0.8, 1.4, (0, 0, 1.22), v=64)
    import random; rnd = random.Random(3)
    for i in range(34):
        z = rnd.uniform(0.6, 1.9); sph(bub, 0.04 + 0.07 * (z - 0.5), (rnd.uniform(-0.6, 0.6), rnd.uniform(-0.5, 0.3), z), seg=16)
    b3d.stack_camera((0, 0, 1.2), 3.8, az=0, el=12); b3d.render(f'{OUT}/boil.png')


ALL = {'sky': sky, 'blanket': blanket, 'planewin': planewin, 'nearstar': nearstar, 'boil': boil}
for k in sys.argv[1:]: ALL[k]()
print('ok')
