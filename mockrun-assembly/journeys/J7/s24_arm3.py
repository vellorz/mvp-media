"""s24_arm3.py IN OUT: baker2's far arm bows up over the tray's back rim (it ran behind the rim, so the hand looked like a loose dot). Hand and shoulder stay; only the elbow rises, f1847 on."""
import bpy, sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
IN, OUT = sys.argv[1:3]; bpy.ops.wm.open_mainfile(filepath=IN); sc = bpy.context.scene
import armset as A
from mathutils import Vector
A.O = bpy.data.objects; H = {}; S = {}; T = A.O['S24_tray']; e = A.e
for f in range(1832, 1877):
    sc.frame_set(f); H[f] = A.O['S24_baker2_h3-1'].matrix_world.translation.copy(); S[f] = A.O['S24_baker2_ap-1'].matrix_world.translation.copy()
    if 1841 <= f <= 1853:     # second hand: on the end next to the first while the shelf still carries the tray, then it runs along the back rim, in sight, to the far end
        u = e((f - 1843) / 9); L = Vector((.21, .1, .02)).lerp(Vector((-.2, .13, .02)), u) + Vector((0, .035, .02)) * math.sin(math.pi * u); H[f] = T.matrix_world @ L
for f in range(1832, 1843):   # it reaches out from behind his chest
    H[f] = S[f].lerp(H[f], .12 + .88 * e((f - 1832) / 10)) + Vector((0, 0, .05 * math.sin(math.pi * e((f - 1832) / 10))))
for o in list(A.O):
    if o.name.replace('_SHW', '') in ('S24_baker2_n3-1', 'S24_baker2_h3-1_hand', 'S24_baker2_n3cap-1') and o.animation_data and o.animation_data.action:
        for c in o.animation_data.action.fcurves:
            if c.data_path in ('hide_render', 'hide_viewport'):
                for k in c.keyframe_points:
                    if 1832 <= k.co.x <= 1853: k.co.y = 0
                for ff, v in ((1831, 1), (1832, 0)): c.keyframe_points.insert(ff, v).interpolation = 'CONSTANT'
A.bend('S24_baker2', '-1', lambda f: (H[f], (H[f] * .55 + S[f] * .45) + Vector((0, -.02, .10 + .07 * e((f - 1842) / 5)))), A.W(1832, 0, 1876, 0))
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('ARM3_OK'); os._exit(0)
