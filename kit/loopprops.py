"""Small shared helpers for loop sprites (thin wrappers over b3d)."""
import math
import bpy
import b3d


def put(m, smooth=True):
    o = bpy.context.object; o.data.materials.append(m)
    if smooth:
        for p in o.data.polygons: p.use_smooth = True
    return o


def box(m, size, loc, rot=(0, 0, 0), bev=0.04):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = put(m, False); o.scale = size
    if bev: b3d.bevel(o, bev, 3)
    return o


def cyl(m, r, d, loc, rot=(0, 0, 0), v=48):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d, location=loc, rotation=rot, vertices=v); return put(m)


def ball(m, r, loc, scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=48, ring_count=24); o = put(m); o.scale = scale; return o


def emit(name, col, strength=2.0):
    m = b3d.mat(name, col, 0.3); p = m.node_tree.nodes['Principled BSDF']
    p.inputs['Emission Color'].default_value = (*col, 1); p.inputs['Emission Strength'].default_value = strength; return m
