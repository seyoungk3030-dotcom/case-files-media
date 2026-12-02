"""Sprites for loop-008..014 and test-003/004 (everyday-science questions). Usage: python3 -I scene3d.py <name ...>"""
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


def bag():
    start((900, 820))
    film = M('film', (0.85, 0.92, 1.0), 0.05, alpha=0.28); water = M('w', (0.35, 0.65, 1.0), 0.1, alpha=0.45)
    pen = M('pen', (1.0, 0.78, 0.15), 0.4); tip = M('tip', (0.95, 0.8, 0.6), 0.5); lead = M('lead', (0.1, 0.1, 0.1), 0.5); zip_ = M('zip', P['coral'], 0.3)
    o = sph(film, 1.3, (0, 0, 2.0), (1.0, 0.55, 1.15)); sph(water, 1.22, (0, 0, 1.85), (0.95, 0.5, 1.0))
    box(zip_, (2.2, 0.12, 0.12), (0, 0, 3.45), bev=0.04)
    for z, rz in ((1.7, 0.15), (2.3, -0.1), (1.2, 0.05)):
        cyl(pen, 0.09, 2.6, (0, 0, z), (math.radians(90), 0, rz), v=6)
        bpy.ops.mesh.primitive_cone_add(radius1=0.09, radius2=0.0, depth=0.3, location=(-math.sin(rz) * 1.45, -math.cos(rz) * 1.45, z), rotation=(math.radians(90), 0, rz), vertices=6); obj(tip)
    b3d.stack_camera((0, 0, 2.0), 4.4, az=55, el=12); b3d.render(f'{OUT}/bag.png')


def mountain():
    start((1000, 800))
    rock = M('rock', (0.22, 0.3, 0.42), 0.8, coat=0); snow = M('snow', (0.97, 0.98, 1.0), 0.5, coat=0)
    pot = M('pot', (0.85, 0.86, 0.9), 0.25, metal=0.6); noodle = M('noodle', (0.98, 0.8, 0.4), 0.5); soup = M('soup', (0.85, 0.35, 0.15), 0.2)
    flame = M('flame', (0.3, 0.55, 1.0), 0.3, emit=(0.3, 0.55, 1.0)); stove = M('stove', (0.2, 0.2, 0.24), 0.5)
    bpy.ops.mesh.primitive_cone_add(radius1=3.2, radius2=0.0, depth=4.2, location=(0, 4, 2.1), vertices=7); obj(rock, False)
    bpy.ops.mesh.primitive_cone_add(radius1=1.05, radius2=0.0, depth=1.4, location=(0, 4, 3.5), vertices=7); obj(snow, False)
    cyl(stove, 0.6, 0.35, (0, -1.2, 0.18))
    for i in range(10):
        a = 2 * math.pi * i / 10; bpy.ops.mesh.primitive_cone_add(radius1=0.07, depth=0.25, location=(0.35 * math.cos(a), -1.2 + 0.35 * math.sin(a), 0.45)); obj(flame)
    cyl(pot, 0.85, 0.75, (0, -1.2, 0.95), v=64); cyl(soup, 0.8, 0.05, (0, -1.2, 1.3), v=64)
    for i in range(8): bpy.ops.mesh.primitive_torus_add(major_radius=0.15 + 0.06 * (i % 3), minor_radius=0.03, location=(-0.4 + 0.12 * i, -1.2 + 0.1 * (i % 2), 1.34)); obj(noodle)
    b3d.stack_camera((0, 1.0, 1.9), 7.2, az=0, el=18); b3d.render(f'{OUT}/mountain.png')


def freezer():
    start((900, 900))
    wall = M('wall', (0.92, 0.94, 0.97), 0.3); dark = M('in', (0.72, 0.82, 0.92), 0.3); frost = M('frost', (0.85, 0.95, 1.0), 0.4, emit=(0.3, 0.45, 0.6))
    red = M('balloon', P['coral'], 0.15, coat=1.0)
    box(wall, (2.6, 2.0, 0.15), (0, 0, 0.1)); box(wall, (2.6, 2.0, 0.15), (0, 0, 2.9)); box(wall, (0.15, 2.0, 2.9), (-1.25, 0, 1.5)); box(wall, (0.15, 2.0, 2.9), (1.25, 0, 1.5))
    box(dark, (2.5, 0.1, 2.8), (0, 0.95, 1.5))
    for i in range(6): box(frost, (0.35, 0.3, 0.06), (-0.9 + 0.36 * i, 0.4, 2.8), bev=0.02)
    sph(red, 0.85, (0, 0, 1.25), (1, 1, 1.12)); bpy.ops.mesh.primitive_cone_add(radius1=0.1, radius2=0.03, depth=0.2, location=(0, 0, 0.25), rotation=(math.pi, 0, 0)); obj(red)
    b3d.stack_camera((0, 0, 1.5), 3.6, az=0, el=8); b3d.render(f'{OUT}/freezer.png')


def banana():
    start((1000, 760))
    bowl = M('bowl', (0.95, 0.93, 0.88), 0.4); yel = M('banana', (1.0, 0.85, 0.15), 0.4); tip = M('btip', (0.3, 0.22, 0.1), 0.6)
    green = M('gtomato', (0.45, 0.75, 0.2), 0.25); avo = M('avo', (0.2, 0.4, 0.15), 0.6)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1.8, location=(0, 0, 1.3), segments=64, ring_count=32); o = obj(bowl); o.scale = (1, 1, 0.45)
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='DESELECT'); bpy.ops.object.mode_set(mode='OBJECT')
    for v in o.data.vertices:
        if v.co.z > 0: v.select = True
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.delete(type='VERT'); bpy.ops.object.mode_set(mode='OBJECT')
    s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = 0.06
    for i in range(3):     # bananas: bent tubes
        pts = [(-1.0 + 2.0 * t, -0.5 + 0.25 * i, 1.0 + 0.1 * i + 0.5 * (2 * t - 1) ** 2) for t in [j / 16 for j in range(17)]]
        cd = bpy.data.curves.new('b', 'CURVE'); cd.dimensions = '3D'; cd.bevel_depth = 0.17; cd.bevel_resolution = 3
        sp = cd.splines.new('POLY'); sp.points.add(len(pts) - 1)
        for p, c in zip(sp.points, pts): p.co = (*c, 1)
        ob = bpy.data.objects.new('b', cd); bpy.context.collection.objects.link(ob); cd.materials.append(yel)
        sph(tip, 0.1, (pts[0][0], pts[0][1], pts[0][2]))
    for x, y in ((-0.7, 0.55), (0.1, 0.7), (0.85, 0.45)): sph(green, 0.38, (x, y, 1.25))
    sph(avo, 0.38, (0.6, -0.9, 1.2), (1, 1, 1.3))
    b3d.stack_camera((0, 0, 1.2), 4.6, az=0, el=28); b3d.render(f'{OUT}/banana.png')


def pasta():
    start((900, 860))
    pot = M('pot', (0.4, 0.42, 0.48), 0.5, metal=0.2); water = M('w', (0.4, 0.65, 0.95), 0.1, alpha=0.8); oil = M('oil', (1.0, 0.82, 0.2), 0.05, emit=(0.6, 0.45, 0.05))
    noodle = M('pasta', (0.98, 0.85, 0.5), 0.5); bottle = M('bottle', (0.95, 0.75, 0.2), 0.1, alpha=0.6); cap = M('cap', P['coral'], 0.3)
    bpy.ops.mesh.primitive_cylinder_add(radius=1.3, depth=1.4, location=(0, 0, 0.7), vertices=64); obj(pot)
    cyl(water, 1.22, 0.04, (0, 0, 1.42), v=64)
    bpy.ops.mesh.primitive_torus_add(major_radius=1.27, minor_radius=0.05, location=(0, 0, 1.42)); obj(pot)
    for i in range(9):
        a = 2.4 * i; r = 0.25 + 0.09 * i; sph(oil, 0.11 + 0.02 * (i % 3), (r * math.cos(a), r * math.sin(a), 1.48), (1, 1, 0.25))
    for i in range(9): cyl(noodle, 0.025, 2.4, (-0.5 + 0.12 * i, 0, 1.9), (0, math.radians(-25 + 4 * i), 0))
    cyl(bottle, 0.28, 1.2, (1.9, 0.2, 1.6), (0, math.radians(-40), 0)); cyl(cap, 0.12, 0.2, (1.45, 0.2, 2.15), (0, math.radians(-40), 0))
    b3d.stack_camera((0.2, 0, 1.4), 4.6, az=0, el=42); b3d.render(f'{OUT}/pasta.png')


def citrus():
    start((1000, 800))
    peel = M('peel', (1.0, 0.45, 0.05), 0.45); red = M('balloon', (0.35, 0.55, 1.0), 0.15, coat=1.0); juice = M('mist', (1.0, 0.7, 0.2), 0.3, alpha=0.8, emit=(0.6, 0.35, 0.05))
    skin = M('skin', (0.98, 0.76, 0.6), 0.5)
    sph(red, 1.0, (1.2, 0, 1.6), (1, 1, 1.15)); bpy.ops.mesh.primitive_cone_add(radius1=0.12, radius2=0.03, depth=0.25, location=(1.2, 0, 0.42), rotation=(math.pi, 0, 0)); obj(red)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.6, location=(-1.1, 0, 1.7)); o = obj(peel); o.scale = (0.3, 1.0, 0.7)
    for s in (-1, 1): sph(skin, 0.24, (-1.35, 0, 1.7 + s * 0.5), (1.4, 0.9, 0.8))
    for j in range(10):
        d = 0.25 + 0.09 * j; sph(juice, 0.04, (-1.0 + d, 0.06 * ((j % 3) - 1), 1.7 + 0.03 * ((j % 2) - 0.5)))
    b3d.stack_camera((0, 0, 1.6), 4.6, az=0, el=8); b3d.render(f'{OUT}/citrus.png')


def honey():
    start((800, 900))
    glass = M('jar', (0.9, 0.95, 1.0), 0.05, alpha=0.2); hon = M('honey', (1.0, 0.65, 0.1), 0.1, alpha=0.8, emit=(0.5, 0.28, 0.02))
    cry = M('cryst', (0.98, 0.9, 0.7), 0.7, coat=0); lid = M('lid', (0.95, 0.75, 0.2), 0.3, metal=0.5); spoon = M('spoon', (0.6, 0.4, 0.22), 0.5)
    cyl(glass, 0.85, 2.0, (0, 0, 1.0), v=64); cyl(hon, 0.8, 0.9, (0, 0, 1.4), v=64); cyl(cry, 0.8, 0.9, (0, 0, 0.5), v=64)
    for i in range(30):
        a = 2.39 * i; r = 0.8; sph(cry, 0.05 + 0.02 * (i % 3), (r * math.cos(a), r * math.sin(a), 0.1 + 0.03 * i), seg=8)
    cyl(spoon, 0.06, 2.4, (0.2, 0, 2.2), (0, math.radians(12), 0))
    b3d.stack_camera((0.3, 0, 1.2), 3.6, az=0, el=10); b3d.render(f'{OUT}/honey.png')


def icefinger():
    start((1000, 760))
    tray = M('tray', (0.35, 0.65, 0.95), 0.4); ice = M('ice', (0.85, 0.95, 1.0), 0.05, alpha=0.6, emit=(0.25, 0.35, 0.5)); skin = M('skin', (0.98, 0.76, 0.6), 0.5)
    drop = M('drop', (0.5, 0.8, 1.0), 0.05, alpha=0.6); frost = M('frost', (0.92, 0.97, 1.0), 0.6, coat=0)
    box(tray, (3.0, 1.4, 0.3), (0, 0, 0.15), bev=0.05)
    for i in range(4):
        for j in range(2): box(ice, (0.5, 0.45, 0.45), (-1.05 + 0.7 * i, -0.3 + 0.6 * j, 0.5), bev=0.08)
    for i in range(12): sph(frost, 0.03, (-1.3 + 0.22 * i, -0.55 + 0.1 * (i % 4), 0.75), seg=8)
    cyl(skin, 0.17, 1.6, (0.35, -0.3, 1.55), (0, math.radians(10), 0)); sph(skin, 0.17, (0.22, -0.3, 0.78))
    for k in range(4): sph(drop, 0.05, (0.15 + 0.06 * k, -0.42, 0.95 + 0.25 * k), (1, 1, 1.4), seg=12)
    b3d.stack_camera((0, 0, 0.9), 3.8, az=0, el=22); b3d.render(f'{OUT}/icefinger.png')


def shell():
    start((900, 820))
    sh = M('shell', (0.98, 0.82, 0.7), 0.4); pink = M('inner', (0.98, 0.55, 0.55), 0.2); wave = M('wave', (0.35, 0.75, 1.0), 0.3, emit=(0.2, 0.45, 0.7))
    bpy.ops.mesh.primitive_cone_add(radius1=0.9, radius2=0.0, depth=2.2, location=(0, 0, 1.4), rotation=(0, math.radians(70), 0), vertices=48); o = obj(sh)
    sc = o.modifiers.new('tw', 'SIMPLE_DEFORM'); sc.deform_method = 'TWIST'; sc.angle = math.radians(140)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.62, minor_radius=0.12, location=(-1.0, 0, 1.0), rotation=(0, math.radians(70), 0)); obj(pink)
    for i in range(3):
        bpy.ops.mesh.primitive_torus_add(major_radius=0.35 + 0.3 * i, minor_radius=0.035, location=(-1.6 - 0.25 * i, 0, 0.8), rotation=(0, math.radians(70), 0)); obj(wave)
    b3d.stack_camera((-0.6, 0, 1.1), 4.4, az=-15, el=10); b3d.render(f'{OUT}/shell.png')


def cloudy():
    start((900, 820))
    ice = M('ice', (0.85, 0.95, 1.0), 0.05, alpha=0.35); core = M('core', (0.97, 0.98, 1.0), 0.6, coat=0); bub = M('bub', (1, 1, 1), 0.3, coat=0)
    box(ice, (2.0, 2.0, 2.0), (0, 0, 1.2), bev=0.25)
    sph(core, 0.55, (0, 0, 1.2), (1, 1, 1.25))
    for i in range(40):
        a = 2.39 * i; r = 0.4 + 0.012 * i; sph(bub, 0.03, (r * math.cos(a), 0.3 * math.sin(a), 1.2 + 0.6 * math.sin(1.7 * i)), seg=8)
    b3d.stack_camera((0, 0, 1.2), 3.6, az=30, el=20); b3d.render(f'{OUT}/cloudy.png')


def onion():
    start((1000, 760))
    board = M('board', (0.7, 0.5, 0.3), 0.5); on = M('onion', (0.85, 0.6, 0.35), 0.4); ring = M('ring', (0.98, 0.95, 0.85), 0.4)
    steel = M('knife', (0.85, 0.87, 0.9), 0.2, metal=0.7); handle = M('handle', (0.15, 0.15, 0.18), 0.5); snow = M('cold', (0.6, 0.85, 1.0), 0.3, emit=(0.3, 0.5, 0.7))
    box(board, (3.6, 2.0, 0.18), (0, 0, 0.09), bev=0.05)
    sph(on, 0.7, (-0.8, 0, 0.85), (1, 1, 0.95)); bpy.ops.mesh.primitive_cone_add(radius1=0.15, depth=0.4, location=(-0.8, 0, 1.6)); obj(on)
    for i in range(3): bpy.ops.mesh.primitive_torus_add(major_radius=0.55 - 0.15 * i, minor_radius=0.05, location=(0.5, -0.3, 0.22)); obj(ring)
    box(steel, (1.8, 0.04, 0.45), (0.9, 0.55, 0.4), bev=0.02); box(handle, (0.8, 0.12, 0.2), (2.1, 0.55, 0.35), bev=0.04)
    for i in range(6):          # snowflake marks: chilled onion
        a = math.pi * i / 3; box(snow, (0.5, 0.04, 0.04), (-0.8, -0.75, 1.7), (0, 0, 0), 0.01).rotation_euler = (0, a, 0)
    b3d.stack_camera((0.2, 0, 0.8), 4.6, az=0, el=25); b3d.render(f'{OUT}/onion.png')


def soda():
    start((900, 860))
    g, w = glass_cup(-0.6, 0.6, 2.2, 0.8, (0.55, 0.35, 0.2)); bub = M('bub', (1, 1, 1), 0.3, coat=0)
    shaker = M('shaker', (0.95, 0.95, 0.97), 0.3); capm = M('cap', (0.7, 0.72, 0.78), 0.3, metal=0.6); salt = M('salt', (1, 1, 1), 0.5, coat=0)
    for i in range(25): sph(bub, 0.03 + 0.01 * (i % 3), (-0.6 + 0.4 * math.cos(2.4 * i) * (i % 5) / 5, 0.4 * math.sin(2.4 * i) * (i % 5) / 5, 0.2 + 0.065 * i), seg=8)
    cyl(shaker, 0.32, 0.9, (1.0, 0, 2.6), (0, math.radians(-130), 0)); cyl(capm, 0.33, 0.25, (0.6, 0, 2.25), (0, math.radians(-130), 0))
    for i in range(8): sph(salt, 0.03, (0.35 - 0.1 * i, 0.03 * (i % 2), 2.1 - 0.0 * i), seg=6)
    b3d.stack_camera((0.1, 0, 1.5), 4.0, az=0, el=8); b3d.render(f'{OUT}/soda.png')


def moon():
    start((1000, 760))
    bld = M('bld', (0.15, 0.2, 0.32), 0.6); win = M('win', (1.0, 0.85, 0.4), 0.3, emit=(1.0, 0.8, 0.3)); mo = M('moon', (1.0, 0.82, 0.45), 0.5, emit=(0.6, 0.45, 0.2))
    for i, h in enumerate((1.2, 1.8, 0.9, 1.5, 1.1, 2.0, 1.3)):
        x = -3.0 + i * 1.0; box(bld, (0.9, 0.8, h), (x, 0, h / 2), bev=0.02)
        for j in range(int(h / 0.45)): box(win, (0.18, 0.05, 0.15), (x - 0.2 + 0.4 * (j % 2), -0.41, 0.3 + 0.4 * j), bev=0.01)
    sph(mo, 0.75, (1.6, 1.5, 2.05)); sph(mo, 0.75, (-1.8, 1.5, 3.9))
    b3d.stack_camera((0, 0, 2.2), 7.0, az=0, el=2); b3d.render(f'{OUT}/moon.png')


def chips():
    start((900, 860))
    foil = M('foil', (0.85, 0.87, 0.92), 0.15, metal=0.85); band = M('band', P['coral'], 0.3); chip = M('chip', (0.98, 0.8, 0.35), 0.5)
    o = sph(foil, 1.2, (0, 0, 1.6), (0.95, 0.5, 1.3))
    box(foil, (2.0, 0.15, 0.25), (0, 0, 3.15), bev=0.03); box(foil, (2.0, 0.15, 0.25), (0, 0, 0.05), bev=0.03)
    box(band, (2.05, 0.66, 0.55), (0, 0, 1.6), bev=0.08)
    for x, y in ((1.6, 0.4), (1.9, -0.2), (-1.7, 0.3)): sph(chip, 0.28, (x, y, 0.08), (1, 0.85, 0.12))
    b3d.stack_camera((0, 0, 1.6), 4.6, az=20, el=10); b3d.render(f'{OUT}/chips.png')


def mosquito():
    start((1000, 760))
    white = M('white', (0.95, 0.95, 0.95), 0.6, coat=0); black = M('black', (0.08, 0.08, 0.1), 0.6, coat=0); bug = M('bug', (0.25, 0.22, 0.2), 0.4)
    wing = M('wing', (0.85, 0.92, 1.0), 0.1, alpha=0.4); hanger = M('hanger', (0.75, 0.75, 0.8), 0.3, metal=0.6)
    for x, m in ((-1.4, white), (1.4, black)):
        box(m, (1.7, 0.15, 2.0), (x, 0, 1.2), bev=0.1)
        for s in (-1, 1): box(m, (0.6, 0.15, 0.7), (x + s * 1.05, 0, 1.85), (0, s * 0.5, 0), 0.08)
        bpy.ops.mesh.primitive_torus_add(major_radius=0.25, minor_radius=0.03, location=(x, 0, 2.55), rotation=(math.pi / 2, 0, 0)); obj(hanger)
    for x, z in ((-0.1, 2.9), (0.3, 3.2)):
        sph(bug, 0.16, (x, -0.4, z), (2.2, 1, 1)); 
        for s in (-1, 1): sph(wing, 0.3, (x, -0.4 + s * 0.2, z + 0.2), (1.6, 0.4, 0.1), 12)
    b3d.stack_camera((0, 0, 1.8), 5.4, az=0, el=6); b3d.render(f'{OUT}/mosquito.png')


def eggsalt():
    start((900, 860))
    g, w = glass_cup(0, 0.8, 2.3, 0.8); egg = M('egg', (0.95, 0.85, 0.72), 0.5); salt = M('salt', (1, 1, 1), 0.5, coat=0); spoonm = M('spoon', (0.85, 0.87, 0.9), 0.2, metal=0.7)
    sph(egg, 0.38, (0, 0, 1.1), (1, 1, 1.3))
    cyl(spoonm, 0.05, 1.8, (1.5, 0, 2.7), (0, math.radians(-60), 0)); sph(spoonm, 0.25, (0.75, 0, 2.3), (1.2, 0.8, 0.35))
    sph(salt, 0.18, (0.75, 0, 2.38), (1.1, 0.7, 0.4), 12)
    b3d.stack_camera((0.3, 0, 1.4), 4.0, az=0, el=8); b3d.render(f'{OUT}/eggsalt.png')


def dryice():
    start((1000, 760))
    bowl = M('bowl', (0.3, 0.35, 0.45), 0.4); ice = M('ice', (0.95, 0.97, 1.0), 0.4, coat=0); fog = M('fog', (0.92, 0.95, 1.0), 0.6, alpha=0.35, coat=0)
    cyl(bowl, 1.0, 0.7, (0, 0, 0.6), v=64); cyl(bowl, 0.15, 0.3, (0, 0, 0.15))
    for i in range(5): box(ice, (0.3, 0.3, 0.25), (-0.4 + 0.2 * i, 0.1 * (i % 2), 0.95), (0, 0, i), 0.05)
    for i in range(14): sph(fog, 0.35, (-0.6 + 0.1 * i, 0.15 * (i % 3), 1.15), (1.4, 1.0, 0.45), 16)
    b3d.stack_camera((0, 0, 1.0), 4.2, az=0, el=12); b3d.render(f'{OUT}/dryice.png')


ALL = {k: v for k, v in dict(globals()).items() if k in ('bag', 'mountain', 'freezer', 'banana', 'pasta', 'citrus', 'honey', 'icefinger', 'shell', 'cloudy', 'onion', 'soda', 'moon', 'chips', 'mosquito', 'eggsalt', 'dryice')}
for k in sys.argv[1:]: ALL[k]()
print('ok')
