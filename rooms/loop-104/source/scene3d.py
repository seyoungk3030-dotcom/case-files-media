"""LOOP 104 sprite: a wall socket panel with a phone charger plugged in and its cable lying loose with no phone attached."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '../../../kit'))
import bpy, b3d
from loopprops import *
OUT = os.path.join(HERE, '..', '.build-3d'); os.makedirs(OUT, exist_ok=True)
b3d.reset((900, 1000), 48); b3d.lights(4)
wall = b3d.mat('wall', (0.93, 0.93, 0.9), 0.4); white = b3d.mat('white', (0.97, 0.97, 0.97), 0.25); cable = b3d.mat('cable', (0.95, 0.95, 0.95), 0.35)
led = emit('led', (0.3, 1.0, 0.5), 4)
box(wall, (2.0, 0.2, 2.0), (0, 0.1, 2.6), bev=0.15)
cyl(b3d.mat('ring', (0.85, 0.86, 0.88), 0.3), 0.7, 0.12, (0, -0.05, 2.6), (math.radians(90), 0, 0), 64)
box(white, (0.75, 0.7, 0.75), (0, -0.45, 2.6), bev=0.1)
ball(led, 0.05, (0.22, -0.81, 2.85))
pts = [(0, -0.8, 2.3), (0.1, -0.9, 1.6), (0.4, -0.9, 0.9), (0.9, -0.7, 0.4), (1.2, -0.6, 0.15)]
curve = bpy.data.curves.new('c', 'CURVE'); curve.dimensions = '3D'; curve.bevel_depth = 0.05; curve.bevel_resolution = 4
sp = curve.splines.new('BEZIER'); sp.bezier_points.add(len(pts) - 1)
for p, co in zip(sp.bezier_points, pts): p.co = co; p.handle_left_type = p.handle_right_type = 'AUTO'
o = bpy.data.objects.new('cable', curve); bpy.context.collection.objects.link(o); o.data.materials.append(cable)
box(white, (0.14, 0.4, 0.1), (1.35, -0.55, 0.12), rot=(0, 0, math.radians(30)), bev=0.03)
b3d.camera((0.4, 0, 1.5), 10, 2.2, 50); b3d.render(f'{OUT}/charger.png'); print('ok')
