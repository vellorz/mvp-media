# one-off: lift fitted hat cards in an already-built blend by 0.07 D (= hats70 SEAT130, which new builds apply at build time)
import bpy, sys, json
OUT = sys.argv[sys.argv.index('--') + 1]; HM = json.load(open('/root/cc/tex/hatcards/hats_meta.json')); CJ = json.load(open('/root/cc/src/cast.json')); CJ = CJ.get('chars', CJ)
n = 0
for o in bpy.data.objects:
    if not o.name.endswith('_hat70'): continue
    kind = [m.name for m in o.data.materials][0].split('hat70_')[-1].split('.')[0]; hc = CJ[kind]['hatcard']
    if hc == 'porkpie': continue
    HWm = o.dimensions.x / HM[hc]['w_D']; dz = 0.07 * HWm
    o.location.z += dz
    fc = [c for c in o.animation_data.action.fcurves if c.data_path == 'location' and c.array_index == 2] if o.animation_data and o.animation_data.action else []
    for c in fc:
        for k in c.keyframe_points: k.co[1] += dz; k.handle_left[1] += dz; k.handle_right[1] += dz
    n += 1; print('SEAT130', o.name, hc, round(dz, 4))
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('SEAT130_OK', n)
