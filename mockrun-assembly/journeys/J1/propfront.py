"""propfront.py (J1): bpyrun.py -- IN.blend propfront.py OUT.blend
The spoon comes out of the belt (S02 f165-173) and goes back in (S05 f402-413). Spoon, belt loop and mitten must lie in front of the sleeve there.
Moving them straight forward shifts them in the picture (the camera looks down), so the spoon slid off the fist. Here they move ALONG THE LINE TO THE CAMERA and
shrink by the same share: the picture stays the same, only the order changes. Weight 1 = on that line (at the belt), 0 = the plain forward shift of act_monk.py (held)."""
import bpy, sys
from mathutils import Vector
OUT = sys.argv[-1]; sc = bpy.context.scene; O = bpy.data.objects; C = 'S01_monk'
lean, sp, loop, hand, hr = O[C + '_lean'], O['spoon_act'], O['spoon_loop_act'], O[C + '_h3-1_hand'], O[C + '_hr3-1']
IN, HOLD, BACK, LAST = 165, 174, 401, 413; HELD = range(172, 404)
F = list(range(IN, HOLD)) + list(range(BACK + 1, LAST + 1)); Y_SPOON, Y_LOOP, Y_HAND = -.148, -.164, -.176
w = lambda f: min(1., max(0., (HOLD - f) / 4.)) if f <= HOLD else min(1., max(0., (f - BACK) / 4.))
HZ = hand.location.z; todo = []
for f in F:
    sc.frame_set(f); L = lean.matrix_world.inverted(); cam = L @ sc.camera.matrix_world.translation; k = w(f)
    def ahead(p, y):
        s = (cam.y - y) / (cam.y - p.y); q = cam + (p - cam) * s; return Vector((p.x, y, p.z)).lerp(q, k), 1 + (s - 1) * k
    p = sp.location.copy(); p.y = -.068 if f in HELD else -.03; q, s = ahead(p, Y_SPOON); todo.append((sp, f, q, sp['base_scale'] * s if 'base_scale' in sp else 1.2 * s))
    p = loop.location.copy(); p.y = -.052
    if f not in HELD: q, s = ahead(p, Y_LOOP); todo.append((loop, f, q, s))
    if f >= 166:
        M = L @ hr.matrix_world; p = M @ Vector((0, .0005, HZ)); q, s = ahead(p, Y_HAND); todo.append((hand, f, M.inverted() @ q, s))
def key(o, path, f, v):
    ad = o.animation_data or o.animation_data_create(); ad.action = ad.action or bpy.data.actions.new(o.name + '_act')
    for i in range(3):
        fc = ad.action.fcurves.find(path, index=i)
        if not fc:
            fc = ad.action.fcurves.new(path, index=i); base = getattr(o, path)[i]
            for a in (IN - 1, HOLD, BACK, LAST + 1): fc.keyframe_points.insert(a, base).interpolation = 'LINEAR'
        fc.keyframe_points.insert(f, v[i], options={'REPLACE'}).interpolation = 'LINEAR'
for o, f, q, s in todo: key(o, 'location', f, q); key(o, 'scale', f, (s, s, s))
# loop: back at the belt as soon as the spoon is out, forward again only with the spoon in it
for o in (sp, loop, hand):
    for fc in o.animation_data.action.fcurves:
        fc.update()
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('PROPFRONT_OK', len(todo), 'keys')
