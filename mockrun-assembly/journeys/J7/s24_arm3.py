"""s24_arm3.py IN OUT: baker2's far arm bows up over the tray's back rim (it ran behind the rim, so the hand looked like a loose dot). Hand and shoulder stay; only the elbow rises, f1847 on."""
import bpy, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
IN, OUT = sys.argv[1:3]; bpy.ops.wm.open_mainfile(filepath=IN); sc = bpy.context.scene
import armset as A
from mathutils import Vector
A.O = bpy.data.objects; H = {}; S = {}
for f in range(1846, 1877):
    sc.frame_set(f); H[f] = A.O['S24_baker2_h3-1'].matrix_world.translation.copy(); S[f] = A.O['S24_baker2_ap-1'].matrix_world.translation.copy()
A.bend('S24_baker2', '-1', lambda f: (H[f], (H[f] * .55 + S[f] * .45) + Vector((0, -.02, .17))), A.W(1846, 6, 1876, 0))
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('ARM3_OK'); os._exit(0)
