"""LOOP 005 sprite: two identical steel pots of water on two gas-ring burners with blue flames, the left pot with its
lid on, the right pot open."""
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
steel = b3d.mat("steel", (0.75, 0.77, 0.8), rough=0.3, metal=1.0, coat=0.0); dark = b3d.mat("dark", (0.12, 0.12, 0.14), rough=0.5)
water = b3d.mat("water", (0.25, 0.55, 0.95), rough=0.05, coat=0.6); knob = b3d.mat("knob", (0.1, 0.1, 0.1), rough=0.3)
flame = b3d.mat("flame", (0.2, 0.45, 1.0)); fl = flame.node_tree.nodes["Principled BSDF"]
fl.inputs["Emission Color"].default_value = (0.25, 0.5, 1.0, 1); fl.inputs["Emission Strength"].default_value = 4.0
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, -0.1)); t = bpy.context.object; t.scale = (4.6, 2.2, 0.2); t.data.materials.append(dark)
for x, lid in ((-1.1, True), (1.1, False)):
    for k in range(14):
        a = 2 * math.pi * k / 14
        bpy.ops.mesh.primitive_cone_add(vertices=12, radius1=0.06, depth=0.18, location=(x + 0.55 * math.cos(a), 0.55 * math.sin(a), 0.09))
        bpy.context.object.data.materials.append(flame)
    p = cyl(steel, 0.85, 1.0, (x, 0, 0.7))
    cyl(steel, 0.07, 0.6, (x - 1.15, 0, 1.0), (0, math.pi / 2, 0)) if x < 0 else cyl(steel, 0.07, 0.6, (x + 1.15, 0, 1.0), (0, math.pi / 2, 0))
    if lid:
        cyl(steel, 0.9, 0.06, (x, 0, 1.23)); cyl(knob, 0.12, 0.14, (x, 0, 1.33))
    else:
        cyl(water, 0.8, 0.03, (x, 0, 1.2))
b3d.stack_camera((0, 0, 0.6), 4.8, az=0.0, el=36.0)
b3d.render(f"{OUT}/pots.png"); print("ok")
