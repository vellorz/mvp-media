# csoff (Dec 11, owner v6 notes: "his shadow is just a weird rectangle", "weird haze under his feet"): the old CS_<inst>_shadow
# contact-shadow planes (1.43 x 0.47 m, linear-gradient emission over transparency, parented to every character root) render as a
# dark rectangle trailing each character and a dotted haze at the feet. The _SHW twins already cast the real lamp shadow (Rick: one
# cast shadow from the key, no extra blob). Hide every CS_* plane and every *_shadow blob card for good (hide_render keys removed).
#   blender -b X.blend -P csoff.py -- OUT.blend     env CSOFF=0 off
import bpy, sys, os, re
OUT = sys.argv[sys.argv.index('--') + 1]
n = 0
if os.environ.get('CSOFF', '1') != '0':
    for o in bpy.data.objects:
        if o.type == 'MESH' and (o.name.startswith('CS_') or re.match(r'S\d\d_.+_shadow$', o.name)):
            ad = o.animation_data
            if ad and ad.action:
                for fc in [f for f in ad.action.fcurves if f.data_path in ('hide_render', 'hide_viewport')]: ad.action.fcurves.remove(fc)
            o.hide_render = True; o.visible_camera = False; n += 1
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('CSOFF_OK', n, OUT)
