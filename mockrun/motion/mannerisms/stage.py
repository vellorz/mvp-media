"""stage.py: look at moves without a full scene. Holds camera + characters still at frame HOLD and clears the acting keys around it, then
saves STAGE.blend; run narract on it and render. bpyrun.py -- SRC.blend stage.py STAGE.blend HOLD F0 F1 CHAR[,CHAR]"""
import bpy, sys
a = sys.argv[sys.argv.index('--') + 1:]; OUT, H, F0, F1, CH = a[0], int(a[1]), int(a[2]), int(a[3]), a[4].split(',')
O = bpy.data.objects; sc = bpy.context.scene; n = 0
sc.frame_set(H); cam = sc.camera
def freeze(idb):
    global n
    ad = idb.animation_data
    if not ad or not ad.action: return
    for fc in ad.action.fcurves:
        v = fc.evaluate(H)
        for k in [k for k in fc.keyframe_points if F0 <= k.co.x <= F1][::-1]: fc.keyframe_points.remove(k, fast=True)
        for f in (F0, F1): kp = fc.keyframe_points.insert(f, v, options={'FAST'}); kp.interpolation = 'CONSTANT'
        fc.update(); n += 1
objs = [cam] + [o for c in CH for o in [O[c]] + list(O[c].children_recursive) + [x for x in O if x.name.startswith(c + '_')]]
for o in dict.fromkeys(objs):
    freeze(o)
    if o.data and getattr(o.data, 'animation_data', None): freeze(o.data)
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('STAGE_OK', n, 'curves held at', H)
