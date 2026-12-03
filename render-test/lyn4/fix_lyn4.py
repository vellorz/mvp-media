# lyn4 (owner chose 'fix both shots first', Dec 3 21:29Z) on lyn3.blend:
# S16: the post-cut keys (f1001) and S18's post-cut keys (f1166) were CONSTANT (keyframe_insert after a hardcut key inherits it),
#      so both shots froze for 2 s. Make them Bezier so the tilt-up (S16) and the rise over the hill (S18) actually play.
# S16: relight storm->night moved from 990-1020 to 962-998 so the sky reads night on 'that December night'; dive ends a bit higher; post-cut eye 1.6 m.
# S18: pull-back higher (no roof grazing); hill bunting line thickened (2 cm read as no line at that distance; rule 380 anchored line).
import bpy, sys
sc = bpy.context.scene; WY = 400
def setkey(o, f, v):
    o.location = v; o.keyframe_insert('location', frame=f)
def interp(o, frames, mode):
    for fc in o.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            if int(round(kp.co[0])) in frames: kp.interpolation = mode
c16, t16, c18, t18 = (bpy.data.objects[n] for n in ('cam_S16', 'tgt_S16', 'cam_S18', 'tgt_S18'))
setkey(c16, 1000, (16.5, WY + 0.0, 0.5)); setkey(c16, 1001, (13.0, WY - 0.2, 1.6)); setkey(c16, 1068, (13.4, WY - 0.2, 1.4))
setkey(c18, 1150, (9.5, WY - 2.0, 19.5)); setkey(c18, 1165, (12.0, WY - 17.0, 28.0))
for o in (c16, t16): interp(o, {1000}, 'CONSTANT'); interp(o, {1001, 1068}, 'BEZIER')
for o in (c18, t18): interp(o, {1165}, 'CONSTANT'); interp(o, {1166, 1225}, 'BEZIER')
MAP = {990: 962, 1020: 998}; n = 0
def shift(idb):
    global n
    ad = getattr(idb, 'animation_data', None)
    if not (ad and ad.action): return
    for fc in ad.action.fcurves:
        for kp in fc.keyframe_points:
            f = int(round(kp.co[0]))
            if f in MAP:
                d = MAP[f] - kp.co[0]; kp.co[0] += d; kp.handle_left[0] += d; kp.handle_right[0] += d; n += 1
        fc.update()
for w in bpy.data.worlds: shift(w); shift(w.node_tree)
for l in bpy.data.lights: shift(l)
for o in bpy.data.objects:
    if o.type == 'LIGHT': shift(o)
print('RELIGHT keys moved', n)
ln = bpy.data.objects['F_bnline']; m = ln.modifiers.new('thick', 'SOLIDIFY'); m.thickness = 0.03; m.offset = 1.0
for f in (1001, 1034, 1067):
    sc.frame_set(f); print('S16', f, tuple(round(v, 2) for v in c16.matrix_world.translation), tuple(round(v, 2) for v in t16.matrix_world.translation))
for f in (1150, 1160, 1165, 1166, 1195, 1224):
    sc.frame_set(f); print('S18', f, tuple(round(v, 2) for v in c18.matrix_world.translation), tuple(round(v, 2) for v in t18.matrix_world.translation))
bpy.ops.wm.save_as_mainfile(filepath=sys.argv[-1]); print('FIX4_OK')
