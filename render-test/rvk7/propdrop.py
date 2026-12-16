# propdrop (lead, Dec 16; QA full v1): a held prop/book card covered the holder's mouth (S10 printer sheet, S12 dad journal,
# S17 kids' books). Rick holds reading matter at chest height, face fully visible. PD "CH[+CH..]:PROP[+PROP]|-:a-b:R" drops the props and
# both hands (h3 1.0, b3b .8, b3 .45) of each CH along camera-up by R head-radii (HW/2) over a-b, eased EASE f at both ends.
#   blender -b X.blend -P propdrop.py -- OUT.blend
import bpy, os, sys
from mathutils import Vector, Matrix
O = bpy.data.objects; sc = bpy.context.scene; OUT = sys.argv[sys.argv.index('--') + 1]; EASE = int(os.environ.get('EASE', 3))
def key_world(o, f, wp):
    sc.frame_set(f); pm = o.parent.matrix_world @ o.matrix_parent_inverse if o.parent else Matrix(); loc = pm.inverted() @ wp
    if not o.animation_data: o.animation_data_create()
    if not o.animation_data.action: o.animation_data.action = bpy.data.actions.new(o.name + '_act')
    for i in range(3):
        fc = o.animation_data.action.fcurves.find('location', index=i) or o.animation_data.action.fcurves.new('location', index=i)
        for m in list(fc.modifiers): fc.modifiers.remove(m)
        fc.keyframe_points.insert(f, loc[i], options={'FAST'}).interpolation = 'LINEAR'
for spec in [s for s in os.environ['PD'].split(',') if s]:
    chs, props, span, rr = spec.split(':'); a, b = (int(v) for v in span.split('-')); rr = float(rr)
    S = chs.split('_')[0]; cam = O['cam_' + S]
    for c in chs.split('+'):
        ds = [x for x in O if x.name.startswith(c + '_d_') and x.type == 'MESH' and not x.name.endswith('_SHW')]
        HW = ds[0].dimensions.x * 810 / 1024
        objs = [(O[c + n + sd], k) for sd in ('1', '-1') for n, k in (('_h3', 1.0), ('_b3b', .8), ('_b3', .45)) if O.get(c + n + sd)]
        if c == chs.split('+')[0] and props != '-': objs += [(O[p], 1.0) for p in props.split('+')]
        fr = list(range(a - EASE, b + EASE + 1)); wp = {}
        for f in fr:
            sc.frame_set(f); cu = cam.matrix_world.to_3x3() @ Vector((0, 1, 0))
            k = 1.0 if a <= f <= b else (1 - (a - f) / (EASE + 1) if f < a else 1 - (f - b) / (EASE + 1))
            for o, kk in objs: wp[(o.name, f)] = o.matrix_world.translation - cu * (rr * HW / 2 * k * kk)
        for f in fr:
            for o, kk in objs: key_world(o, f, wp[(o.name, f)])
        for o, kk in objs:
            for fc in o.animation_data.action.fcurves: fc.update()
        print('PROPDROP', c, a, b, '%.2f R' % rr, [o.name for o, _ in objs])
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('PROPDROP_OK', OUT)
