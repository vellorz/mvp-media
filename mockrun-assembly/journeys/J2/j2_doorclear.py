"""j2_doorclear.py: the shop man waits BACK m further inside while the leaf swings past him, then closes the gap before his step
(contactcheck caught his arm in the opening leaf, f544-545). In place; run after armpose / shouldergap --fix.   env BACK .36"""
import bpy, os
B = float(os.environ.get('BACK', '.36')); r = bpy.data.objects['S06_shopman']; sc = bpy.context.scene
wl = [o for o in bpy.data.objects if o.name.startswith('S06_shopman_wleg') and o.type == 'MESH']
def walking(f): sc.frame_set(f); return any(not o.hide_render for o in wl)
w0 = next((f for f in range(540, 583) if walking(f)), 552)
a, b = min(546, w0 - 3), w0
fc = next(c for c in r.animation_data.action.fcurves if c.data_path == 'location' and c.array_index == 1)
v = {f: fc.evaluate(f) for f in range(525, b + 1)}
for f, y in v.items():
    u = min(1, max(0, (f - a) / max(1, b - a))); fc.keyframe_points.insert(f, y + B * (1 - u * u * (3 - 2 * u)), options={'FAST'}).interpolation = 'LINEAR'
fc.update(); print('DOORCLEAR ok back %.2f until f%d, closed at f%d, walk legs from f%d' % (B, a, b, w0))
bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath)
