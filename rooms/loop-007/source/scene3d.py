"""LOOP 007 sprite: a thick rubber band stretched quickly between two fists, coral arrows pulling outward, with a
small question-mark thermometer icon in the middle (is it warmer or colder?)."""
import math, os, sys
import bpy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import b3d
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
def cyl(m, r, d, loc, rot=(0, 0, 0), v=48):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d, location=loc, rotation=rot, vertices=v); o = bpy.context.object
    o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
b3d.reset((1000, 800), 48); b3d.lights(4)
band = b3d.mat("band", (0.95, 0.55, 0.1), rough=0.5, coat=0.1); skin = b3d.mat("skin", (0.62, 0.38, 0.27), rough=0.55, coat=0.1)
sleeve = b3d.mat("sleeve", (0.25, 0.45, 0.85), rough=0.5, coat=0.2); coral = b3d.mat("coral", (0.95, 0.2, 0.16), rough=0.4, coat=0.3)
glassm = b3d.mat("th", (0.9, 0.9, 0.95), rough=0.1); red = b3d.mat("red", (0.9, 0.1, 0.1), rough=0.3)
for z in (0.12, -0.12): cyl(band, 0.05, 2.6, (0, 0, 1.0 + z), (0, math.pi / 2, 0))     # two strands of the stretched loop
for s in (-1, 1):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.38, location=(s * 1.4, 0, 1.0)); f = bpy.context.object; f.scale = (0.9, 0.85, 1.0)
    f.data.materials.append(skin); bpy.ops.object.shade_smooth()
    cyl(sleeve, 0.3, 1.0, (s * 2.1, 0.1, 0.8), (0, math.pi / 2 + s * 0.35, 0))
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=0.15, depth=0.3, location=(s * 1.55, -0.3, 1.75), rotation=(0, s * math.pi / 2, 0))
    bpy.context.object.data.materials.append(coral)
    cyl(coral, 0.05, 0.5, (s * 1.15, -0.3, 1.75), (0, math.pi / 2, 0))
cyl(glassm, 0.07, 0.8, (0, -0.2, 1.75)); bpy.ops.mesh.primitive_uv_sphere_add(radius=0.13, location=(0, -0.2, 1.33)); bpy.context.object.data.materials.append(red)
cyl(red, 0.035, 0.4, (0, -0.25, 1.55))
b3d.stack_camera((0, 0, 1.2), 4.6, az=0.0, el=6.0)
b3d.render(f"{OUT}/band.png"); print("ok")
