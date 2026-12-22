"""onelegset.py: a standing-leg card is hidden on every frame where the same character's walk legs show (limbcheck "legs x2").
walkjoin starts the walk legs early and can leave the card on for a frame or two.   bpyrun.py -- X.blend onelegset.py"""
import bpy, re
O = bpy.data.objects; sc = bpy.context.scene; plan = {}
cards = [o for o in O if re.search(r'_body_blegs\w*$', o.name) and not o.name.endswith('_SHW')]
for f in range(sc.frame_start, sc.frame_end + 1):
    sc.frame_set(f)
    for o in cards:
        r = o.name.split('_body_blegs')[0]; w = O.get(r + '_wleg+1')
        if w and not w.hide_render and not o.hide_render: plan.setdefault(o.name, []).append(f)
for n, F in plan.items():
    for o in (O[n], O.get(n + '_SHW')):
        if not o: continue
        fc = o.animation_data.action.fcurves.find('hide_render') if o.animation_data and o.animation_data.action else None
        was = {f: (fc.evaluate(f) if fc else float(o.hide_render)) for g in F for f in (g - 1, g + 1) if f not in F}
        for f, v in list(was.items()) + [(f, 1.0) for f in F]: o.hide_render = v > .5; o.keyframe_insert('hide_render', frame=f)
        for c in o.animation_data.action.fcurves:
            if c.data_path == 'hide_render':
                for k in c.keyframe_points: k.interpolation = 'CONSTANT'
    print('ONELEGSET', n, F[0], F[-1], len(F))
print('ONELEGSET_OK', len(plan)); bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath)
