"""python3.11 -I test_sets.py : every part of closer.py is built once, and a look from above finds ground everywhere up to the houses. -> SETSTEST OK"""
import os, sys, traceback
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, closer
from mathutils import Vector
bad = 0
for k in ('bend', 'square', 'steps', 'gate'):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    try:
        closer.street_end((2, 5, 0), 30, 7, k, seed=5); closer.veil((0, 20, 0)); s = bpy.context.scene; bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); m = bpy.data.objects['street_end'].matrix_world
        for x in (-3, 0, 3):
            for y in (0, 2, 5, 9): assert s.ray_cast(dg, m @ Vector((x, y, 40)), Vector((0, 0, -1)))[0], (k, x, y)
        print('ok', k, len(s.objects))
    except Exception: bad += 1; traceback.print_exc()
print('SETSTEST ' + ('OK' if not bad else f'FAIL {bad}')); sys.stdout.flush(); os._exit(bool(bad))
