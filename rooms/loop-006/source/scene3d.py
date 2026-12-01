"""LOOP 006 sprite: a glass filled with water exactly to the brim, a hand-sized stack of 100-won coins beside it and
one coin held just above the water, about to be slipped in."""
import math, os, sys
import bpy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../../kit"))
import b3d
OUT = os.path.join(HERE, "..", ".build-3d"); os.makedirs(OUT, exist_ok=True)
def cyl(m, r, d, loc, rot=(0, 0, 0), v=48):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d, location=loc, rotation=rot, vertices=v); o = bpy.context.object
    o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def glass(name, col, alpha):
    m = b3d.mat(name, col, rough=0.05, coat=0.5); m.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = alpha
    try: m.blend_method = "BLEND"
    except Exception: pass
    return m
b3d.reset((1000, 800), 48); b3d.lights(4)
gl = glass("glass", (0.85, 0.93, 1.0), 0.2); water = glass("water", (0.2, 0.5, 0.95), 0.7)
coin = b3d.mat("coin", (0.78, 0.78, 0.8), rough=0.3, metal=1.0, coat=0.0); wood = b3d.mat("wood", (0.6, 0.42, 0.27), rough=0.6, coat=0.1)
cyl(gl, 0.7, 1.7, (0, 0, 0.85)); cyl(water, 0.66, 1.64, (0, 0, 0.84))
bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(0, 0, 1.7), segments=48, ring_count=24); d = bpy.context.object
d.scale = (0.68, 0.68, 0.03); d.data.materials.append(water); bpy.ops.object.shade_smooth()   # brim-full flat surface
for i in range(8): cyl(coin, 0.2, 0.04, (1.25, 0.1, 0.02 + 0.045 * i))
cyl(coin, 0.2, 0.05, (0.2, -0.1, 2.0), (math.pi / 2, 0.15, 1.1))
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, -0.05)); t = bpy.context.object; t.scale = (3.6, 1.8, 0.1); t.data.materials.append(wood)
b3d.stack_camera((0.3, 0, 1.0), 3.6, az=0.0, el=14.0)
b3d.render(f"{OUT}/coins.png"); print("ok")
