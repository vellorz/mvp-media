# nojoins (Dec 15, owner v8 review + agent audit #8): Rick uses ONE transition type per video (mostly hard cuts / 6-11 f eased dissolves),
# never full-frame object wipes. Hides every scene-build join overlay object J<n><x>[_k] (crate panels, lined paper slides) for render.
#   blender -b X.blend -P nojoins.py -- OUT.blend     NOJOINS=0 off
import bpy, re, os, sys
OUT = sys.argv[sys.argv.index('--') + 1]; n = 0
if os.environ.get('NOJOINS', '1') != '0':
    for o in bpy.data.objects:
        if re.match(r'^J\d+[a-z]?(_\d+)?$', o.name) or (o.parent and re.match(r'^J\d+[a-z]?(_\d+)?$', o.parent.name)):
            ad = o.animation_data
            if ad and ad.action:
                for fc in [fc for fc in ad.action.fcurves if fc.data_path in ('hide_render', 'hide_viewport')]: ad.action.fcurves.remove(fc)
            o.hide_render = True; n += 1
print('NOJOINS_OK hidden', n); bpy.ops.wm.save_as_mainfile(filepath=OUT)
