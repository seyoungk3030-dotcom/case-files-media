"""LOOP 002 sprite: a raw egg held upright end-to-end inside a cupped hand (fingers wrapped around), coral arrows on top
and bottom showing the squeeze along the long axis."""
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

shell = b3d.mat("shell", (0.78, 0.74, 0.66), rough=0.5, coat=0.2)
skin2 = b3d.mat("skin2", (0.62, 0.36, 0.24), rough=0.55, coat=0.1)
ball(shell, 0.62, (0, 0, 1.0), (0.78, 0.78, 1.0))                   # brown egg, upright
ball(skin2, 0.55, (0, 0, 0.2), (1.3, 1.0, 0.42))                    # palm pad pressing the bottom end
ball(skin2, 0.5, (0, 0, 1.78), (1.25, 1.0, 0.4))                      # finger pad pressing the top end
cyl(sleeve, 0.42, 1.2, (0, 0.2, -0.55))
for z, s_ in ((2.3, 1), (-0.3, -1)):                              # arrows pointing into the egg along its axis
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=0.17, depth=0.3, location=(-1.05, -0.3, z - s_ * 0.35), rotation=(math.pi if s_ > 0 else 0, 0, 0))
    bpy.context.object.data.materials.append(coral)
    cyl(coral, 0.06, 0.45, (-1.05, -0.3, z))
b3d.stack_camera((-0.3, 0, 1.0), 4.3, az=0.0, el=8.0)
b3d.render(f"{OUT}/egg.png"); print("ok")
