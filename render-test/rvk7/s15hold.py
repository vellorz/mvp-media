# s15hold (lead, v4 Dec 16; gap thread 21:21Z "2-frame light flicker at 30 s"): S15 (893-1015) lighting changed MID-SHOT
# (fill/bounce dim at 902, bulbs on 903, tree key ramp 902-910 -> dark dip 902-907 then bright). Rick: one lighting state per shot.
# Moves those keys before the shot start (885/886) so S15 opens in its final night state. Key timing only; run after sets' light passes.
# blender -b X.blend -P s15hold.py [-- OUT.blend]
import bpy, sys
sc = bpy.context.scene; F0 = sc.frame_current
MOVE = {902: 885, 903: 885, 910: 886}
def fix(idb, label):
    ad = idb.animation_data
    if not (ad and ad.action): return
    for fc in ad.action.fcurves:
        for k in fc.keyframe_points:
            f = int(round(k.co[0]))
            if f in MOVE:
                d = MOVE[f] - k.co[0]; k.co[0] += d; k.handle_left[0] += d; k.handle_right[0] += d
        fc.update()
        print('S15HOLD', label, fc.data_path, [(int(k.co[0]), round(k.co[1], 1)) for k in fc.keyframe_points])
for n in ('N_treekey', 'N_treekey.001', 'N_bounce', 'N_fill'):
    if n in bpy.data.lights: fix(bpy.data.lights[n], n)
for m in ('bulb120', 'bulb255', 'star'):
    mm = bpy.data.materials.get(m)
    if mm and mm.node_tree: fix(mm.node_tree, m)
sc.frame_set(F0)
a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
if a: bpy.ops.wm.save_as_mainfile(filepath=a[0], compress=True); print('S15HOLD_SAVED', a[0])
