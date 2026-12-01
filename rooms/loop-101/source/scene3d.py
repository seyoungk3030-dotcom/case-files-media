"""LOOP 101 sprite: a desk fan running in an empty closed room (blades blurred), a small thermometer beside it."""
import math, os, sys
import bpy
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '../../../kit')); import b3d
OUT = os.path.join(HERE, '..', '.build-3d'); os.makedirs(OUT, exist_ok=True)
b3d.reset((900, 1000), 48); b3d.lights(4)
white = b3d.mat('white', (0.92, 0.93, 0.95), 0.3); mint = b3d.mat('mint', b3d.PAL['mint'], 0.25); dark = b3d.mat('dark', b3d.PAL['dark'], 0.4)
red = b3d.mat('red', b3d.PAL['coral'], 0.25); glass = b3d.mat('glass', (0.9, 0.95, 1.0), 0.05)
def put(m):
    o = bpy.context.object; o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth = True
    return o
bpy.ops.mesh.primitive_cylinder_add(radius=0.9, depth=0.18, location=(0, 0, 0.09), vertices=64); put(white)
bpy.ops.mesh.primitive_cylinder_add(radius=0.09, depth=2.2, location=(0, 0, 1.2)); put(white)
bpy.ops.mesh.primitive_cylinder_add(radius=0.28, depth=0.5, location=(0, 0.25, 2.4), rotation=(math.radians(90), 0, 0)); put(white)
bpy.ops.mesh.primitive_torus_add(major_radius=1.15, minor_radius=0.05, location=(0, -0.05, 2.4), rotation=(math.radians(90), 0, 0)); put(mint)
for k in range(12):
    a = k * math.pi / 6
    bpy.ops.mesh.primitive_cylinder_add(radius=0.015, depth=2.3, location=(0, -0.08, 2.4), rotation=(math.radians(90), a, 0)); put(mint)
for k in range(3):
    a = k * 2 * math.pi / 3
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(0.5 * math.cos(a), -0.02, 2.4 + 0.5 * math.sin(a))); o = put(mint)
    o.scale = (0.5, 0.04, 0.2); o.rotation_euler = (0, -a, 0)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.16, location=(0, -0.1, 2.4)); put(dark)
# thermometer
bpy.ops.mesh.primitive_cylinder_add(radius=0.09, depth=1.5, location=(1.7, 0, 0.95)); put(glass)
bpy.ops.mesh.primitive_cylinder_add(radius=0.045, depth=0.9, location=(1.7, -0.02, 0.7)); put(red)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.16, location=(1.7, 0, 0.18)); put(red)
b3d.camera((0.4, 0, 1.4), 10, 1.8, 50); b3d.render(f'{OUT}/fan.png'); print('ok')
