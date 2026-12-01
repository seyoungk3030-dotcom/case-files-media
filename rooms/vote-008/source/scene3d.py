"""VOTE 008 sprite: one dry spaghetti strand bent into an arc between two hands (rounded fists pinching each end),
small coral arrows showing the ends pushed together; a few straight strands lie on the table below."""
import math, os, sys
import bpy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../kit'))
import b3d
OUT = os.path.join(HERE, '..', '.build-3d'); os.makedirs(OUT, exist_ok=True)

b3d.reset((1000, 800), 48); b3d.lights(4)
pasta = b3d.mat('pasta', (0.98, 0.78, 0.35), rough=0.45, coat=0.3); skin = b3d.mat('skin', (0.98, 0.76, 0.6), rough=0.5, coat=0.2)
sleeve = b3d.mat('sleeve', (0.25, 0.45, 0.85), rough=0.5, coat=0.2); coral = b3d.mat('coral', (0.95, 0.2, 0.16), rough=0.4, coat=0.3)
wood = b3d.mat('wood', (0.6, 0.42, 0.27), rough=0.6, coat=0.1)
# bent strand: arc of a circle through both ends
pts = []; R0, A = 2.0, 0.85
for i in range(41):
    a = -A + 2 * A * i / 40; pts.append((R0 * math.sin(a), 0, R0 * math.cos(a) - R0 * math.cos(A) + 1.0))
cd = bpy.data.curves.new('s', 'CURVE'); cd.dimensions = '3D'; cd.bevel_depth = 0.035; cd.bevel_resolution = 4
sp = cd.splines.new('POLY'); sp.points.add(len(pts) - 1)
for p, c in zip(sp.points, pts): p.co = (*c, 1)
o = bpy.data.objects.new('s', cd); bpy.context.collection.objects.link(o); cd.materials.append(pasta)
for sgn in (-1, 1):
    x, z = pts[0 if sgn < 0 else -1][0], pts[0][2]
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.3, location=(x + sgn * 0.12, 0, z)); f = bpy.context.object; f.scale = (1.0, 0.9, 0.8)
    f.data.materials.append(skin); bpy.ops.object.shade_smooth()
    bpy.ops.mesh.primitive_cylinder_add(radius=0.24, depth=0.9, location=(x + sgn * 0.62, 0, z - 0.12), rotation=(0, math.pi / 2 + sgn * 0.25, 0))
    bpy.context.object.data.materials.append(sleeve); bpy.ops.object.shade_smooth()
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=0.12, depth=0.28, location=(x - sgn * 0.12, -0.2, z - 0.45), rotation=(0, -sgn * math.pi / 2, 0))
    bpy.context.object.data.materials.append(coral)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.04, depth=0.35, location=(x + sgn * 0.12, -0.2, z - 0.45), rotation=(0, math.pi / 2, 0))
    bpy.context.object.data.materials.append(coral)
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0.3, -0.05)); t = bpy.context.object; t.scale = (4.2, 1.6, 0.1); t.data.materials.append(wood)
for i in range(5):
    bpy.ops.mesh.primitive_cylinder_add(radius=0.03, depth=3.0, location=(-0.1 + 0.03 * i, 0.5 + 0.07 * i, 0.03), rotation=(0, math.pi / 2, 0.05 * i))
    bpy.context.object.data.materials.append(pasta)
b3d.stack_camera((0, 0, 0.75), 4.4, az=0.0, el=12.0)
b3d.render(f'{OUT}/spaghetti.png'); print('ok')
