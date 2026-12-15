# Restore the location of objects matching PREFIX (default N_candles) from a reference blend (e.g. the v8 night before sets propclear).
#   blender -b X.blend -P proprevert.py -- REF.blend [PREFIX]   (saves X in place; prints PROPREVERT name old -> new)
import bpy, sys
a = sys.argv[sys.argv.index('--') + 1:]; REF = a[0]; PRE = a[1] if len(a) > 1 else 'N_candles'
names = [o.name for o in bpy.data.objects if o.name.startswith(PRE)]
with bpy.data.libraries.load(REF, link=False) as (src, dst):
    dst.objects = [n for n in src.objects if n in names]
ref = {o.name.rsplit('.', 1)[0] if o.name not in names else o.name: o for o in dst.objects if o}
n = 0
for nm in names:
    o = bpy.data.objects[nm]
    r = next((x for x in dst.objects if x and (x.name == nm + '.001' or x.name.rsplit('.', 1)[0] == nm)), None)
    if r is None: continue
    if (o.location - r.location).length > 1e-4 and not (o.animation_data and o.animation_data.action and any(fc.data_path == 'location' for fc in o.animation_data.action.fcurves)):
        print('PROPREVERT', nm, tuple(round(v, 3) for v in o.location), '->', tuple(round(v, 3) for v in r.location)); o.location = r.location.copy(); n += 1
for x in list(dst.objects):
    if x: bpy.data.objects.remove(x)
print('PROPREVERT_OK', n); bpy.ops.wm.save_mainfile()
