"""LOOP 004 sprite: a white mug of hot black coffee with a few steam wisps, a small milk jug beside it, and a round
timer showing 5 minutes."""
import math, os, sys
import bpy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import b3d
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
def glass(name, col=(0.85, 0.93, 1.0), alpha=0.25):
    m = b3d.mat(name, col, rough=0.05, coat=0.5); p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Alpha"].default_value = alpha
    try: m.blend_method = "BLEND"
    except Exception: pass
    return m
def cyl(m, r, d, loc, rot=(0, 0, 0), v=48):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d, location=loc, rotation=rot, vertices=v); o = bpy.context.object
    o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def ball(m, r, loc, sc=(1, 1, 1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=48, ring_count=24); o = bpy.context.object; o.scale = sc
    o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def box(m, loc, sc):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.scale = sc; o.data.materials.append(m); b3d.bevel(o, 0.03); return o
b3d.reset((1000, 800), 48); b3d.lights(4)
wood = b3d.mat("wood", (0.6, 0.42, 0.27), rough=0.6, coat=0.1)
skin = b3d.mat("skin", (0.98, 0.76, 0.6), rough=0.5, coat=0.2)
sleeve = b3d.mat("sleeve", (0.25, 0.45, 0.85), rough=0.5, coat=0.2)
coral = b3d.mat("coral", (0.95, 0.2, 0.16), rough=0.4, coat=0.3)

cer = b3d.mat("cer", (0.2, 0.62, 0.58), rough=0.3); cof = b3d.mat("cof", (0.18, 0.09, 0.04), rough=0.15, coat=0.6)
milk = b3d.mat("milk", (0.82, 0.82, 0.8), rough=0.4); steam = glass("steam", (0.9, 0.9, 0.92), 0.3)
cyl(cer, 0.6, 1.2, (-0.6, 0, 0.6)); cyl(cof, 0.55, 0.03, (-0.6, 0, 1.2))
bpy.ops.mesh.primitive_torus_add(major_radius=0.3, minor_radius=0.07, location=(-1.25, 0, 0.6), rotation=(math.pi / 2, 0, 0))
bpy.context.object.data.materials.append(cer)
for i, x in enumerate((-0.8, -0.55, -0.3)):                       # wavy steam wisps
    cd = bpy.data.curves.new(f"st{i}", "CURVE"); cd.dimensions = "3D"; cd.bevel_depth = 0.035; sp = cd.splines.new("POLY"); sp.points.add(19)
    for k, pt in enumerate(sp.points): pt.co = (x + 0.09 * math.sin(k * 0.6 + i * 2), 0, 1.3 + 0.045 * k, 1)
    o = bpy.data.objects.new(f"st{i}", cd); bpy.context.collection.objects.link(o); cd.materials.append(steam)
cyl(milk, 0.32, 0.8, (0.6, 0.1, 0.4)); cyl(milk, 0.2, 0.25, (0.6, 0.1, 0.92))
bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=0.12, depth=0.25, location=(0.86, 0.1, 0.85), rotation=(0, math.pi / 2, 0))
bpy.context.object.data.materials.append(milk)
face = b3d.mat("face", (1, 0.83, 0.3), rough=0.4); dark = b3d.mat("dk", (0.1, 0.1, 0.12), rough=0.4)
cyl(face, 0.4, 0.12, (1.55, -0.1, 0.42), (math.pi / 2, 0, 0)); 
o = box(dark, (1.55, -0.18, 0.55), (0.04, 0.02, 0.26))
o2 = box(coral, (1.67, -0.19, 0.5), (0.03, 0.02, 0.2)); o2.rotation_euler = (0, -1.0, 0)
b3d.floor()
b3d.stack_camera((0.4, 0, 0.8), 3.8, az=0.0, el=28.0)
b3d.render(f"{OUT}/coffee.png"); print("ok")
