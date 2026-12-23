"""armout_s14.py IN.blend OUT.blend (S14, render thread Dec 23 05:10Z): the boy's far arm popped into view on f1100 as a bent stick.
Now it starts behind his body f1100 and opens in one bend into the untouched pose of f1106. Only S12_boy b31, b3b1, h31 on f1100-1105 change."""
import bpy, sys
from mathutils import Vector
A = sys.argv[sys.argv.index('--') + 1:]; O = bpy.data.objects; sc = bpy.context.scene; C = 'S12_boy_'; K = ('b31', 'b3b1', 'h31'); cam = O['cam_S12']; F0, F1 = 1100, 1106
START = {'b31': (.004, -.050, -.060), 'b3b1': (.000, -.105, -.110), 'h31': (-.030, -.150, -.150)}      # right, up, towards the camera, seen from the shoulder: hidden behind the body
OVER = {1104: Vector((0, .012, .02)), 1105: Vector((.002, .030, .035))}      # the hand comes over the tray's edge, not through the board
sm = lambda t: t * t * (3 - 2 * t); S = lambda: O[C + 'ap1'].matrix_world.translation.copy(); M = lambda: cam.matrix_world.to_3x3()
sc.frame_set(F1); END = {k: M().transposed() @ (O[C + k].matrix_world.translation - S()) for k in K}; keys = {}
for f in range(F0, F1):
    sc.frame_set(f); t = sm((f - F0 + .5) / (F1 - F0 + .5))
    for k in K: o = O[C + k]; keys[k, f] = (o.parent.matrix_world @ o.matrix_parent_inverse).inverted() @ (S() + M() @ Vector(START[k]).lerp(END[k], t) + M() @ OVER.get(f, Vector()) * {'b31': .1, 'b3b1': .5, 'h31': 1}[k])
for (k, f), p in keys.items():
    for i in range(3): q = O[C + k].animation_data.action.fcurves.find('location', index=i).keyframe_points.insert(f, p[i]); q.interpolation = 'LINEAR'
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=A[0]); print('ARMOUT_OK')
