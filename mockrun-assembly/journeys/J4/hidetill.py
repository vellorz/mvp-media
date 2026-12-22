# hidetill.py (J4): bpyrun.py -- X.blend hidetill.py OUT.blend OLD:NEW:NAME,NAME ...
# Moves the visibility key offstage.py put on frame OLD to frame NEW. Needed when a cut becomes a camera move: people hidden at the cut would vanish on screen.
import bpy, sys
a = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
sc = bpy.context.scene
for q in a[1:]:
    old, new, names = q.split(':'); old, new = int(old), int(new); n = 0
    for ob in sc.objects:
        if not any(ob.name.startswith(x + '_') for x in names.split(',')) or not (ob.animation_data and ob.animation_data.action): continue
        for c in ob.animation_data.action.fcurves:
            if c.data_path != 'hide_render': continue
            v = [p.co.y for p in c.keyframe_points if round(p.co.x) == old]
            if not v: continue
            for p in sorted([p for p in c.keyframe_points if old <= round(p.co.x) <= new], key=lambda p: -p.co.x): c.keyframe_points.remove(p)
            c.keyframe_points.insert(new, v[0]).interpolation = 'CONSTANT'; c.update(); n += 1
    print('HIDETILL', names, old, '->', new, 'curves', n)
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=a[0], compress=True); print('HIDETILL_OK')
