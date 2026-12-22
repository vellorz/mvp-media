# lastframe.py (J4): someone who is still walking at a cut must not show the standing legs on the last frame F. All leg cards copy their visibility
# from F-1; F+1 is hidden.  bpyrun.py -- X.blend lastframe.py OUT.blend F NAMEPREFIX
import bpy, sys
a = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
F = int(a[1]); n = 0
for o in bpy.context.scene.objects:
    if not o.name.startswith(a[2]) or 'leg' not in o.name or not o.animation_data or not o.animation_data.action: continue
    for c in o.animation_data.action.fcurves:
        if c.data_path != 'hide_render': continue
        v0, v1 = round(c.evaluate(F - 1)), round(c.evaluate(F)); 
        if v0 == v1: continue
        for f, v in ((F, v0), (F + 1, 1)): p = c.keyframe_points.insert(f, v, options={'REPLACE'}); p.interpolation = 'CONSTANT'
        c.update(); n += 1; assert round(c.evaluate(F)) == v0 and round(c.evaluate(F + 1)) == 1, o.name
# the walk curves end at F-1, so the rest of the body holds F-1 too (one still frame at the cut instead of legs trailing behind)
h = 0
acts = {ad.action for o in bpy.data.objects if o.name.startswith(a[2]) for ad in (o.animation_data, getattr(o.data, 'animation_data', None)) if ad and ad.action}
for act in acts:
    for c in act.fcurves:
        if c.data_path == 'hide_render' or len(c.keyframe_points) < 2: continue
        v = c.evaluate(F - 1)
        if abs(v - c.evaluate(F)) > 1e-6:
            q = c.keyframe_points.insert(F - 1, v, options={'REPLACE'}); q.interpolation = 'CONSTANT'
            p = c.keyframe_points.insert(F, v, options={'REPLACE'}); c.update(); h += 1
print('LASTFRAME', F, 'visibility curves', n, 'held curves', h); bpy.context.scene.frame_set(bpy.context.scene.frame_start); bpy.ops.wm.save_as_mainfile(filepath=a[0])
