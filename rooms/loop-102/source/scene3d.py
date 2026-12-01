"""LOOP 102 sprite: a hot pot on a stove ring with two towels beside it: a wet one (dark blue, dripping) and a dry one."""
import math, os, sys
import bpy
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '../../../kit')); import b3d
OUT = os.path.join(HERE, '..', '.build-3d'); os.makedirs(OUT, exist_ok=True)
b3d.reset((1100, 800), 48); b3d.lights(5)
steel = b3d.mat('steel', (0.8, 0.82, 0.86), 0.2, metal=0.6); dark = b3d.mat('dark', b3d.PAL['dark'], 0.5); fire = b3d.mat('fire', (1.0, 0.35, 0.05), 0.3)
wet = b3d.mat('wet', (0.08, 0.22, 0.55), 0.08, coat=1.0); dry = b3d.mat('dry', (0.95, 0.82, 0.6), 0.9, coat=0.0); drop = b3d.mat('drop', (0.5, 0.8, 1.0), 0.02)
p = fire.node_tree.nodes['Principled BSDF']; p.inputs['Emission Color'].default_value = (1, 0.4, 0.05, 1); p.inputs['Emission Strength'].default_value = 3
def put(m):
    o = bpy.context.object; o.data.materials.append(m)
    for q in o.data.polygons: q.use_smooth = True
    return o
bpy.ops.mesh.primitive_cylinder_add(radius=1.3, depth=0.2, location=(0, 0, 0.1), vertices=64); put(dark)
bpy.ops.mesh.primitive_torus_add(major_radius=0.8, minor_radius=0.06, location=(0, 0, 0.24)); put(fire)
bpy.ops.mesh.primitive_cylinder_add(radius=1.05, depth=1.1, location=(0, 0, 0.85), vertices=64); put(steel)
for x in (-1.25, 1.25):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, 0, 1.2)); o = put(steel); o.scale = (0.4, 0.14, 0.1); b3d.bevel(o, 0.04, 3)
for x, m in ((-2.6, wet), (2.6, dry)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, 0, 0.3)); o = put(m); o.scale = (1.3, 0.9, 0.5); b3d.bevel(o, 0.22, 5)
for dx, dz in ((-0.4, -0.15), (0.2, -0.3), (0.5, -0.1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.07, location=(-2.6 + dx, -0.48, 0.3 + dz)); o = put(drop); o.scale = (1, 1, 1.4)
b3d.camera((0, 0, 0.6), 13, 3.6, 50); b3d.render(f'{OUT}/towels.png'); print('ok')
