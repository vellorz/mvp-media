"""j2_spoon.py: the monk's spoon goes from his belt into his near hand on "I can bake" and stays there (run after the last arm pass).
The mitten is nearer the camera than the handle, so the grip shows.   bpyrun.py -- X.blend j2_spoon.py"""
import bpy, math
O = bpy.data.objects; sc = bpy.context.scene; s = O['S06_monk_spoon']; h = O['S06_monk_h3-1']
fc = [next(c for c in h.animation_data.action.fcurves if c.data_path == 'location' and c.array_index == i) for i in range(3)]
A, B = 560, 748; bl, br = (.053, -.034, -.073), .32   # tucked in the belt (fixed numbers, so the step can run twice)
sz = s.scale.z
ROT = [(560, br), (567, .10), (570, .16), (602, .12), (607, -.10), (618, .35), (640, -.55), (694, -.70), (712, -.50), (733, -.55), (739, 1.0), (744, 1.0), (746, -.75), (748, .25)]   # radians, + = bowl to screen right
def ease(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)
def env(f, p):
    if f <= p[0][0]: return p[0][1]
    for a, b in zip(p, p[1:]):
        if f <= b[0]: return a[1] + (b[1] - a[1]) * ease((f - a[0]) / (b[0] - a[0]))
    return p[-1][1]
for f in range(467, B + 1):
    if f < A: loc, r = bl, br
    else:
        r = env(f, ROT); H = [c.evaluate(f) for c in fc]; g = (.10 + (-.055 - .10) * ease((f - 561) / 6)) * sz    # grip slides from the neck to the handle while it is drawn
        loc = (H[0] - math.sin(r) * g, -.047, H[2] - math.cos(r) * g)
        if f < A + 2: u = (f - A + 1) / 3; loc = tuple(bl[i] + (loc[i] - bl[i]) * u for i in range(3))
    s.location = loc; s.rotation_euler = (0, r, 0); s.keyframe_insert('location', frame=f); s.keyframe_insert('rotation_euler', frame=f)
for c in s.animation_data.action.fcurves:
    for k in c.keyframe_points: k.interpolation = 'LINEAR'
print('SPOON_OK'); bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath)
