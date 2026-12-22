# offstage.py (J4): a character who stands outside the frame but whose hand still pokes in at the edge is hidden for that whole shot.
# bpyrun.py -- X.blend offstage.py OUT.blend NAME:F0:F1 ...   (F1 exclusive; cards, hands, legs and shadow twins all go, keyed CONSTANT)
import bpy, sys
a = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
sc = bpy.context.scene
def curves(ob):
    ad = ob.animation_data
    return [c for c in ad.action.fcurves if c.data_path == 'hide_render'] if ad and ad.action else []
for q in a[1:]:
    n, f0, f1 = q.split(':'); f0, f1 = int(f0), int(f1); k = d = 0
    for ob in [o for o in sc.objects if o.name.startswith(n + '_') and o.type != 'EMPTY']:
        if ob.animation_data and any(x.data_path == 'hide_render' for x in ob.animation_data.drivers): d += 1; continue
        fc = curves(ob); val = (lambda f: bool(round(fc[0].evaluate(f)))) if fc else (lambda f, v=ob.hide_render: v)
        before, after = val(f0 - 1), val(f1)
        if fc:
            for kp in sorted([p for p in fc[0].keyframe_points if f0 - 1 <= p.co.x <= f1], key=lambda p: -p.co.x): fc[0].keyframe_points.remove(kp)
        for f, v in ((f0 - 1, before), (f0, True), (f1, after)): ob.hide_render = v; ob.keyframe_insert('hide_render', frame=f)
        for c in curves(ob):
            for p in c.keyframe_points: p.interpolation = 'CONSTANT'
        k += 1
    print('OFFSTAGE', n, f0, f1, 'objects', k, 'driven', d)
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=a[0]); print('OFFSTAGE_OK')
