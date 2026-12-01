"""LOOP 003 sprite: a glass jar filled to the top with white rice, one wooden chopstick pushed deep into it, a hand
pinching the chopstick top, the jar resting on the table."""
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

gl = glass("jar", alpha=0.12); rice = b3d.mat("rice", (0.9, 0.85, 0.7), rough=0.8, coat=0.0)
chop = b3d.mat("chop", (0.75, 0.5, 0.28), rough=0.5)
cyl(gl, 0.75, 1.8, (0, 0, 0.9)); cyl(rice, 0.7, 1.6, (0, 0, 0.82))
import random; random.seed(3)
for i in range(160):
    a = random.uniform(0, 2 * math.pi); r = 0.7 * math.sqrt(random.random())
    ball(rice, 0.045, (r * math.cos(a), r * math.sin(a), 1.62 + random.uniform(0, 0.03)), (1.6, 0.8, 0.7)).rotation_euler = (0, 0, a)
for i in range(260):                                                # grains pressed against the front of the glass
    a = random.uniform(-math.pi * 0.95, -math.pi * 0.05); z = random.uniform(0.1, 1.6)
    g = ball(rice, 0.045, (0.71 * math.cos(a), 0.71 * math.sin(a), z), (1.6, 0.8, 0.7)); g.rotation_euler = (0, random.uniform(-1, 1), a + math.pi / 2)
bpy.ops.mesh.primitive_torus_add(major_radius=0.76, minor_radius=0.05, location=(0, 0, 1.8)); bpy.context.object.data.materials.append(gl)
o = cyl(chop, 0.05, 3.0, (0, 0, 1.6)); o.scale = (1, 1, 1)
ball(skin, 0.28, (0, 0, 3.15), (1.1, 0.9, 0.9)); cyl(sleeve, 0.3, 0.9, (0.45, 0, 3.6), (0, 0.7, 0))
box(wood, (0, 0, -0.05), (3.2, 1.6, 0.1))
b3d.stack_camera((0, 0, 1.9), 4.9, az=0.0, el=10.0)
b3d.render(f"{OUT}/rice.png"); print("ok")
